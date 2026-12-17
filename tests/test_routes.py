"""Routes from adsbdb (2026-12-17): the library's one client (saw_livetrack.adsbdb, 0.2.47), for every aircraft,
only when the route fits, always credited. No real adsbdb answer is in this file: the call signs and pairings are
invented, only the airports' codes and rounded coordinates are real.
"""
import ast
import unittest

from _load import source
from test_tracker import CENTRE, LIST, REG, obs, tracker

from saw_livetrack import adsbdb as ab
from saw_livetrack import enforcement_list as el

ROUTE = {"origin_icao": "EPWA", "origin_lat": 52.166, "origin_lon": 20.967, "origin_name": "Warsaw Chopin Airport",
         "destination_icao": "ESSA", "destination_lat": 59.652, "destination_lon": 17.919,
         "destination_name": "Stockholm-Arlanda Airport"}
KEYS = {"origin_icao", "destination_icao", "origin_name", "destination_name", "route_source", "arrival_estimated_at"}
MID = dict(lat=56.0, lon=19.5, altitude_m=10000.0, speed_kmh=800.0, emitter_category="A3", type_code="A21N")


class Client:
    """Stands in for the library's client: answers every call sign with ROUTE, and records what was asked."""

    def __init__(self, route=ROUTE):
        self.asked, self._route = [], route

    def route(self, callsign, now=None, any_shape=False):
        self.asked.append((callsign, any_shape))
        return self._route


def one(client, hex_id="4d1234", reg=REG, flags=None, **kw):
    t = tracker.Tracker(CENTRE[0], CENTRE[1], 463.0, reg, client)
    o = obs(hex_id, **{**MID, **kw})
    if flags is not None:
        o.db_flags = flags
    return t.build([o], [], LIST)[hex_id]


class Shown(unittest.TestCase):
    def test_a_route_that_fits(self):
        rec = one(Client(), callsign="TST123")
        self.assertEqual({k: rec[k] for k in KEYS - {"arrival_estimated_at"}}, {
            "origin_icao": "EPWA", "destination_icao": "ESSA", "origin_name": "Warsaw Chopin Airport",
            "destination_name": "Stockholm-Arlanda Airport", "route_source": "adsbdb"})
        self.assertRegex(rec["arrival_estimated_at"], r"^2027-01-15T08:[0-9]{2}:[0-9]{2}[+]00:00$")

    def test_a_route_that_does_not_fit_shows_nothing(self):
        for kw in (dict(lat=48.8, lon=2.3), dict(altitude_m=1500.0)):          # over Paris; low in mid-Baltic
            self.assertFalse(KEYS & set(one(Client(), callsign="TST123", **kw)), kw)

    def test_the_height_is_compared_in_feet(self):
        self.assertIn("route_source", one(Client(), callsign="TST123", altitude_m=3500.0))         # 11,483 ft, over 10,000
        self.assertNotIn("route_source", one(Client(), callsign="TST123", altitude_m=2900.0))      # 9,514 ft

    def test_no_answer_yet_or_no_client(self):
        self.assertFalse(KEYS & set(one(Client(None), callsign="TST123")))
        self.assertFalse(KEYS & set(one(None, callsign="TST123")))

    def test_the_code_and_name_shown_for_palm_beach(self):
        r = {**ROUTE, "destination_icao": "KDJT", "destination_name": "Another Name"}
        rec = one(Client(r), callsign="TST123")
        self.assertEqual((rec["destination_icao"], rec["destination_name"]), ("KPBI", "Palm Beach International Airport"))

    def test_the_type_has_its_name(self):
        rec = one(None, callsign="TST123")
        self.assertEqual((rec["aircraft_type"], rec["aircraft_name"]), ("A21N", "Airbus A321neo"))
        self.assertNotIn("aircraft_name", one(None, callsign="TST123", type_code="ZZZZ"))


class Asked(unittest.TestCase):
    """Listed and government aircraft, ICE Air's call signs and hidden identities: asked on any call sign."""

    def check(self, hex_id, callsign="TST123", **kw):
        c = Client()
        rec = one(c, hex_id, callsign=callsign, **kw)
        self.assertEqual(c.asked, [(callsign, True)])
        self.assertEqual((rec["route_source"], rec["destination_icao"]), ("adsbdb", "ESSA"))
        return rec

    def test_listed_as_enforcement(self):
        for h, status in (("a1b2c3", el.SOURCED), ("abc124", el.DETECTED)):
            self.assertEqual(self.check(h)["enforcement_status"], status)

    def test_a_government_registrant(self):
        self.assertTrue(self.check("a0eeee")["identified_by"])

    def test_ice_airs_call_signs(self):
        for cs in ("TYS12", "VELUX55"):
            self.assertTrue(self.check("a9b8c7", cs)["ice_air_flight"], cs)

    def test_a_hidden_identity(self):
        self.assertTrue(self.check("a9b8c7", flags=4)["identity_hidden"])

    def test_any_other_aircraft_only_on_an_airline_call_sign(self):
        c = Client()
        one(c, callsign="TST123")
        self.assertEqual(c.asked, [("TST123", False)])

    def test_the_real_client_is_asked_for_a_registration_of_ours(self):
        c = ab.AdsbdbRoutes()
        one(c, "a1b2c3", callsign="N123AB")
        self.assertEqual(list(c._queue), ["N123AB"])

    def test_the_real_client_is_not_asked_for_another_registration(self):
        c = ab.AdsbdbRoutes()
        one(c, callsign="N123AB")
        self.assertFalse(c.pending)
        one(c, callsign="TST123")
        self.assertEqual(list(c._queue), ["TST123"])


class Wiring(unittest.TestCase):
    def test_one_shared_client_drained_in_the_background(self):
        co = source("coordinator.py")
        self.assertIn("self.adsbdb = adsbdb.shared(hass.data)", co)
        self.assertIn("Tracker(self.latitude, self.longitude, self.radius_km, registry, self.adsbdb)", co)
        self.assertIn('self.hass.async_create_background_task(self.adsbdb.async_drain(self._session), '
                      '"live_track_salt_adsbdb")', co)
        for name in ("tracker.py", "coordinator.py", "geo_location.py"):
            text = source(name)
            self.assertNotIn("api.adsbdb.com", text, name)              # only through the library
            self.assertNotIn("AdsbdbRoutes(", text, name)               # never a second client
        self.assertIn('"route_lookup"', source("sensor.py"))

    def test_the_credit(self):
        tree = ast.parse(source("geo_location.py"))
        cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "EnforcementAircraft")
        fn = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "attribution")
        fn.decorator_list = []
        ns = {"LOL_ATTRIBUTION": "LOL", "FEED_ATTRIBUTION": "FI", "LIST_ATTRIBUTION": "LIST", "_adsbdb": ab}
        exec(compile(ast.fix_missing_locations(ast.Module([fn], [])), "geo", "exec"), ns)

        class Ent:
            def __init__(self, rec): self.rec = rec
            def _rec(self): return self.rec
        say = lambda **rec: ns["attribution"](Ent(rec))
        self.assertEqual(say(), "FI")
        self.assertEqual(say(route_source="adsbdb"), "FI; " + ab.ATTRIBUTION)
        self.assertEqual(say(feed="adsb.lol", enforcement_status="ice_air_charter", route_source="adsbdb"),
                         "LOL; LIST; " + ab.ATTRIBUTION)
        self.assertIn("David Taylor", ab.ATTRIBUTION)

    def test_every_route_key_reaches_the_entity(self):
        g = source("geo_location.py")
        keys = g.split("_PASSTHROUGH = (")[1].split(")\n\n")[0]
        for k in KEYS | {"aircraft_name"}:
            self.assertIn('"%s"' % k, keys)


if __name__ == "__main__":
    unittest.main()
