"""Coordinator: the focus area and the list's hexes, through the instance's shared adsb.fi poll.

! ONE POLL PER INSTANCE (saw_livetrack.adsb_poll, backlog 297): the list's hexes join the union hex
round once a minute; the focus area is a circle request every SCAN_INTERVAL_S, asked once if another
consumer asks the same circle; one backoff for the house's IP. adsb.fi first, adsb.lol only while adsb.fi is failing
(Lee 2026-11-02 22:11, after adsb.fi hung from 21:29 that night and every aircraft left the map).
! A FAILED CIRCLE NEVER BLANKS THE LIST: the hex round's answer stands on its own, and the last good
circle is served for MAX_TRANSIENT_FAILURES polls before the focus area empties (its status says why).
"""
from __future__ import annotations

import logging
import time
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from saw_livetrack import adsb_poll as ap
from saw_livetrack import adsbdb
from saw_livetrack import enforcement_list as el
from saw_livetrack import faa_registry as fr

from .const import (
    CONF_ADSBLOL_KEY, CONF_LATITUDE, CONF_LONGITUDE, CONF_MAX_AIRCRAFT, CONF_NATIONWIDE, CONF_RADIUS_KM, CONSUMER, DOMAIN,
    DEFAULT_MAX_AIRCRAFT, DEFAULT_NATIONWIDE, DEFAULT_RADIUS_KM, LOL_CIRCLE_EVERY_S, MAX_TRANSIENT_FAILURES, SCAN_INTERVAL_S,
    USER_AGENT,
)
from .tracker import Tracker

_LOGGER = logging.getLogger(__name__)


class EnforcementCoordinator(DataUpdateCoordinator):
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry, poll: ap.Poll,
                 reader: el.EnforcementList, registry: fr.FaaRegistry | None = None) -> None:
        opts = {**entry.data, **entry.options}
        self.latitude = float(opts.get(CONF_LATITUDE, hass.config.latitude))
        self.longitude = float(opts.get(CONF_LONGITUDE, hass.config.longitude))
        self.radius_km = float(opts.get(CONF_RADIUS_KM, DEFAULT_RADIUS_KM))
        self.nationwide = bool(opts.get(CONF_NATIONWIDE, DEFAULT_NATIONWIDE))
        self.max_aircraft = int(opts.get(CONF_MAX_AIRCRAFT, DEFAULT_MAX_AIRCRAFT))
        super().__init__(hass, _LOGGER, name="Live Track SALT",
                         update_interval=timedelta(seconds=SCAN_INTERVAL_S))
        self._session = async_get_clientsession(hass)
        self.poll = poll
        # The user's own adsb.lol API key (backlog 336), given to the shared poll before the first request;
        # poll.release(CONSUMER) drops it when the entry unloads. "" means keyless.
        self.adsblol_key = str(opts.get(CONF_ADSBLOL_KEY) or "").strip()
        poll.set_key(CONSUMER, self.adsblol_key)
        self.reader = reader
        self.registry = registry
        # ! ROUTES FROM adsbdb: the library's ONE client for the instance, so Live Track Aircraft beside this shares the
        # cache and the request limit (adsbdb counts requests per address).
        self.adsbdb = adsbdb.shared(hass.data)
        self.tracker = Tracker(self.latitude, self.longitude, self.radius_km, registry, self.adsbdb)
        self._circle: list[ap.Observation] = []
        self.circle_source = ap.FI
        self._circle_failures = 0
        self._last_count: int | None = None
        # ! CALLSIGN DETECTIONS SURVIVE A RESTART (Lee 2026-10-28: "a detection is watched at once"): the tracker's
        # set, in HA storage under this domain; loaded before the first poll, saved when a new hex is detected.
        self._detections_store = Store(hass, 1, f"{DOMAIN}.detections")
        self._detections_loaded = False

    async def _async_update_data(self) -> dict[str, Any]:
        now = time.time()
        if not self._detections_loaded:
            saved = await self._detections_store.async_load()
            if isinstance(saved, dict):
                self.tracker.detections.update({k: v for k, v in saved.items() if isinstance(v, dict)})
            self._detections_loaded = True
        # The list's watched hexes (sourced, detected and, since backlog 313, ICE Air charter), and the FAA's federal law-enforcement registrants when an
        # installed integration publishes them (enforcement_list.FEDERAL_KEY; Live Track Aircraft does).
        # ! The registrants from the instance's own FAA registry (backlog 300), so this integration keeps the
        # nationwide scope alone; what Live Track Aircraft publishes is kept for its fields.
        federal = {h: {} for h in (self.registry.gov.federal_law_enforcement_hexes() if self.registry else ())}
        federal.update(self.hass.data.get(el.FEDERAL_KEY) or {})
        self.poll.set_hexes(CONSUMER, (self.reader.hexes(*el.WATCHED) | set(federal)
                                       | set(self.tracker.detections))
                            if self.nationwide else None)
        hex_status = await self.poll.hex_round(self._session, now)
        circle_status = "ok"
        try:
            # ! A FOCUS AREA INSIDE ANOTHER INTEGRATION'S CIRCLE COSTS NO REQUEST (saw-livetrack 0.2.14,
            # Lee 2026-10-24 23:58): it is answered from that circle's last answer, whatever feed
            # answered it; the source is kept so the entities credit the feed the data came from.
            self.circle_source, self._circle = await self.poll.circle(
                self._session, self.latitude, self.longitude, self.radius_km, now,
                sources=ap.FI_THEN_LOL, min_expected=ap.short_floor(self._last_count), user_agent=USER_AGENT,
                consumer=CONSUMER, fallback_every_s=LOL_CIRCLE_EVERY_S)
            if self.poll.circle_how.get(CONSUMER) == "covered":
                circle_status = "ok, covered by another integration's circle"
            elif self.circle_source != ap.FI:
                circle_status = f"ok from {self.circle_source}"
            self._circle_failures = 0
            self._last_count = len(self._circle)
        except ap.SourceError as err:
            self._circle_failures += 1
            circle_status = str(err)
            if self._circle_failures > MAX_TRANSIENT_FAILURES:
                self._circle = []
                self._last_count = None
            _LOGGER.debug("Focus area: %s (%s in a row)", err, self._circle_failures)
        listed = self.poll.hex_observations(CONSUMER) if self.nationwide else []
        skip = self.poll.claimed_by_others(CONSUMER)
        aircraft = self.tracker.build(self._circle, listed, self.reader, skip, self.max_aircraft, federal)
        self.poll.claim(CONSUMER, aircraft.keys())
        # Call signs the tracker queued are asked in the BACKGROUND, one at a time, so a slow answer never holds a poll
        # up; the next poll reads them. Whichever integration starts first works the one queue.
        if self.adsbdb.pending:
            self.hass.async_create_background_task(self.adsbdb.async_drain(self._session), "live_track_salt_adsbdb")
        if self.tracker.detections_added:
            self.tracker.detections_added = False
            await self._detections_store.async_save(dict(self.tracker.detections))
        # Which feed each aircraft came from, for its attribution: the focus area's answer may be adsb.lol's, its own
        # or another integration's; the hex round's is adsb.fi's unless adsb.fi was failing (poll.hex_source).
        in_circle = {o.identity for o in self._circle}
        for hex_id, rec in aircraft.items():
            rec["feed"] = self.circle_source if hex_id in in_circle and not rec.get("outside_radius") else self.poll.hex_source
        return {
            "aircraft": aircraft,
            "listed_shown": sum(1 for r in aircraft.values() if r.get("enforcement_status")),
            "outside_radius": sum(1 for r in aircraft.values() if r.get("outside_radius")),
            # hexes another integration draws (Live Track Aircraft inside its circle), left to it
            "claimed_elsewhere": len(skip),
            # federal registrants found in hass.data (0 when no installed integration holds the registry)
            "federal_registrants": len(federal),
            # hexes watched because they broadcast a DHS callsign (TROY...) or ICE Air's (VELUX...) while off the list
            "detected_by_callsign": len(self.tracker.detections),
            # ! those seen flying ICE Air's call sign: proposed for the list (Lee 2026-10-29 22:25), for its review
            "proposed_for_list": sorted("%s %s" % (h.upper(), d.get("callsign", ""))
                                        for h, d in self.tracker.detections.items() if d.get("status") == el.CHARTER),
            "circle_status": circle_status,
            "hex_status": hex_status,
            "source_backoff": self.poll.backoff.status(),
            # "none", "set" or "refused" (wrong or expired: asked without it); never the key (backlog 336)
            "adsblol_key": self.poll.key_status(),
            # adsbdb: idle, ok, the last failure, or a pause with the time it ends
            "route_lookup": self.adsbdb.status,
            "list": self.reader.summary,
            "radius_km": self.radius_km,
            "max_aircraft": self.max_aircraft,
            "nationwide": self.nationwide,
        }
