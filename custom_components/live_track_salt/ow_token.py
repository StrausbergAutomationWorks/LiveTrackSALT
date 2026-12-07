"""Open Waters AIS: the token Live Track SALT's listed vessels connect with (backlog 371, 2026-12-06).

aisstream.io stops on 31 December 2026; the listed vessels move to Open Waters AIS, on SALT's OWN token so its list
(41 MMSIs at saw-livetrack 0.2.21) and Live Track Ships' watch list never share one personal token's 50.

In this order: the user's own token (options), else the free personal token made ONCE for this install and kept in
entry.data, else none (anonymous: at most 10 MMSIs, so the list is refused and the sensor says so). Minting is one
POST https://ais.openwaters.io/v1/keys with an Ed25519 public key made here (saw_livetrack.openwaters.mint_token):
no account, no email, the token never expires (decided 2026-12-06: each integration mints its own, automatically). A
failed mint is not retried for RETRY_AFTER_S.
"""
from __future__ import annotations

import asyncio
import logging
import time

from saw_livetrack import openwaters as _lib

from .const import CONF_OW_MINTED, CONF_OW_SEED, CONF_OW_TOKEN, DOMAIN

_LOGGER = logging.getLogger(__name__)

LOCK_KEY = f"{DOMAIN}_ow_lock"
FAILED_KEY = f"{DOMAIN}_ow_mint_failed"
RETRY_AFTER_S = 600.0


def configured_token(entry) -> str:
    """What the entry already has, minting nothing: its own token, else the made one, else ""."""
    own = str({**entry.data, **entry.options}.get(CONF_OW_TOKEN) or "").strip()
    return own or str(entry.data.get(CONF_OW_MINTED) or "")


async def async_token(hass, entry) -> str:
    """The token to connect with; mints this install's token when there is none yet."""
    token = configured_token(entry)
    if token:
        return token
    async with hass.data.setdefault(LOCK_KEY, asyncio.Lock()):
        if entry.data.get(CONF_OW_MINTED):
            return entry.data[CONF_OW_MINTED]
        failed = hass.data.get(FAILED_KEY)
        if failed is not None and time.monotonic() - failed < RETRY_AFTER_S:
            return ""
        from homeassistant.helpers.aiohttp_client import async_get_clientsession
        try:
            seed = await hass.async_add_executor_job(_lib.new_key_seed)
            token = await _lib.mint_token(async_get_clientsession(hass), seed)
        except (_lib.MintError, ImportError) as exc:
            hass.data[FAILED_KEY] = time.monotonic()
            _LOGGER.warning("Open Waters: no personal token yet (%s); listed vessels wait for one", exc)
            return ""
        hass.data.pop(FAILED_KEY, None)
        hass.config_entries.async_update_entry(entry, data={**entry.data, CONF_OW_MINTED: token, CONF_OW_SEED: seed})
        _LOGGER.info("Open Waters: a free personal token was made for Live Track SALT")
        return token
