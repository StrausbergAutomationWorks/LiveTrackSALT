# Live Track SALT

**English** · [Español](README.es.md) · [All languages](#languages)

**Immigration enforcement for Home Assistant, on one map.** Live Track SALT
puts the aircraft used in immigration enforcement on your Home Assistant map
wherever they fly: the aircraft of ICE, CBP and other federal agencies, the
airliners that fly ICE Air charters, and state and local agencies with a
sourced role in that work. It also draws every aircraft in one area you
choose.

> **Live Track SALT is one module of Live Track**, a family of Home Assistant
> integrations that draw everything that moves, and the weather it moves
> through, on one shared map: aircraft, ships, trains and weather. Install it
> on its own, or beside the other modules
> ([list below](#part-of-live-track-the-other-modules)).

> **Growing, and open to ideas.** Live Track SALT covers listed aircraft
> wherever volunteers' receivers hear them today, and we are adding more data
> sources. Is yours missing?
> [Suggest it](#help-it-grow), or add it yourself: we will help you do it.

**Status: 0.2.1, released.** In the Marketplace's catalog ([install it
below](#install-it-step-by-step)).

Original work by StrausbergAutomationWorks. Not affiliated with, or endorsed
by, adsb.fi, adsb.lol, adsbdb, the Federal Aviation Administration (United
States), ADS-B Radar, Planespotters.net, any government agency, any airline or any aircraft operator.

> ⚠ **Not a warning system.** It shows public data, usually seconds old and
> sometimes a minute or more, and only aircraft that broadcast where
> volunteers' receivers hear them. An aircraft can fly with its transponder
> off or with its identity hidden, and many aircraft used in this work are not
> on the list yet. **An empty map does not mean that there is no enforcement
> activity near you.** An aircraft on the map says nothing about who is aboard
> or why it is flying.

---

## Contents

1. [Everything it does](#everything-it-does)
2. [Where it works](#where-it-works)
3. [Part of Live Track: the other modules](#part-of-live-track-the-other-modules)
4. [Before you start](#before-you-start)
5. [Install it, step by step](#install-it-step-by-step)
6. [Set it up, step by step](#set-it-up-step-by-step)
7. [Free keys that switch on more, step by step](#free-keys-that-switch-on-more-step-by-step)
8. [Put the map on a dashboard](#put-the-map-on-a-dashboard)
9. [Use it in automations](#use-it-in-automations)
10. [Everything on the map, in detail](#everything-on-the-map-in-detail)
11. [All the entities it creates](#all-the-entities-it-creates)
12. [What it sends and downloads](#what-it-sends-and-downloads)
13. [Help it grow](#help-it-grow)
14. [Languages](#languages)
15. [Credits and licences](#credits-and-licences)
16. [Keywords](#keywords)

---

## Everything it does

### On the map, with nothing to set up

You choose one **focus area** when you set it up: a centre on the map and a
radius around it. It starts at your home. The listed aircraft appear wherever
they fly; the focus area adds every other aircraft inside it.

| What | Where | From |
|---|---|---|
| **Listed aircraft**: every aircraft on the public EnforcementAircraft list, labelled with its agency and drawn with flashing red and blue lights | anywhere in the world where receivers hear them | adsb.fi, or adsb.lol when adsb.fi does not answer; the EnforcementAircraft list |
| **ICE Air charters**: airliners that fly ICE Air charters among other work, labelled "ICE Air Charter?" and drawn with a steady glow | anywhere in the world | the same |
| **ICE Air flights**: while an aircraft broadcasts an ICE Air call sign, its label loses the question mark. An aircraft not on the list that flies one is drawn as a charter and watched everywhere from then on | anywhere for listed aircraft; in your focus area for others | adsb.fi |
| **Federal law-enforcement aircraft in the FAA registry**: drawn in blue with lights, so an aircraft registered after the list was built still appears | anywhere in the world (aircraft registered in the United States) | the FAA aircraft registry (United States) |
| **Detections**: an aircraft not on the list that broadcasts a call sign used by DHS (`TROY` and digits) is labelled "Detected, unconfirmed", drawn without lights under a dashed white ring, and watched everywhere from then on | found in your focus area, then anywhere | adsb.fi |
| **Every aircraft in your focus area**: each drawn as its own type and turned to the direction it flies | your focus area | adsb.fi, or adsb.lol |
| **Flight routes**: where the flight comes from and where it is going, with both airports' names and an estimated arrival time | every aircraft Live Track SALT draws, when adsbdb knows the flight and its answer fits where the aircraft is | adsbdb ([more](#flight-routes)) |
| **Photos**: a photo of an aircraft, with the photographer's name, when you point at it | every aircraft Planespotters.net has a photo of | Planespotters.net ([more](#photos)) |

### Switched on by your own free key or account

| Free key or account | What it adds |
|---|---|
| **adsb.lol** key | more requests a day to adsb.lol, the second source, so the map keeps going during a long adsb.fi outage |

It takes a few minutes to get: [step by step below](#free-keys-that-switch-on-more-step-by-step).

---

## Where it works

The lists are about immigration enforcement in the United States: every agency
on them is an agency of the United States. Their aircraft are drawn wherever
they fly, which includes flights to other countries.

| Region | What you get | From | Needs |
|---|---|---|---|
| **The whole world** | listed aircraft, and every aircraft in your focus area, wherever volunteers run receivers: dense over North America and Europe, thinner elsewhere, and little or nothing far out at sea | adsb.fi, adsb.lol | nothing |
| **North America**: United States | federal law-enforcement aircraft from the FAA registry, and owner names for aircraft registered in the United States | the FAA aircraft registry | nothing |

Not on the list? [Tell us](#help-it-grow). Where someone publishes the data
openly, we will look at adding it.

⚠ **Coverage is good where receivers are, and absent where they are not.** An
aircraft appears only when a volunteer's receiver hears it, or when several
receivers together can locate it.

---

## Part of Live Track: the other modules

Live Track is a set of Home Assistant integrations, one per kind of moving
thing, all drawn on the same map card. Each works on its own; together they
make one live picture. They share the map card and a Python library
([saw-livetrack](https://github.com/StrausbergAutomationWorks/LiveTrackCore)),
so installing another one adds no requests to a source another already reads.

| Module | What it puts on the map | Status |
|---|---|---|
| [Live Track Aircraft](https://github.com/StrausbergAutomationWorks/LiveTrackAircraft) | aircraft overhead from ADS-B, with routes and type icons | released |
| [Live Track Ships](https://github.com/StrausbergAutomationWorks/LiveTrackShips) | ships and boats from AIS, near you or anywhere | released |
| [Live Track Commuter Rail](https://github.com/StrausbergAutomationWorks/LiveTrackCommuterRail) | commuter trains in North America, Europe and Australia | released |
| [Live Track Intercity Rail](https://github.com/StrausbergAutomationWorks/LiveTrackIntercityRail) | intercity and long-distance trains in North America, Europe and Australia | released |
| **Live Track SALT** | immigration and federal law-enforcement aircraft, from public lists (this module) | released |
| [Live Track Weather](https://github.com/StrausbergAutomationWorks/LiveTrackWeather) | weather, storms and natural hazards | released |
| [Live Track Internet](https://github.com/StrausbergAutomationWorks/LiveTrackInternet) | internet outages, submarine cables and terrestrial links | released |
| Live Track Stations | departure boards and "time to leave" alerts for every station | planned |
| Live Track Satellites | satellites passing overhead | planned |
| Live Track Freight Trains | freight and work trains where railways publish them | planned |
| Live Track Transit | city buses, trams, ferries and metro | planned |
| Live Track Intercity Buses | intercity and regional coaches | planned |
| Live Track Commuter Buses | commuter buses | planned |
| [LiveTrackMapCard](https://github.com/StrausbergAutomationWorks/LiveTrackMapCard) | the shared map card every module draws on | released, installed with each module |

Everything is free and open source. Nothing is held back for sponsors.

---

## Before you start

* **Home Assistant** 2026.11 or later.
* **The Marketplace** (HACS) in your Home Assistant, to install and update it
  the easy way. Without it you can copy the files by hand.
* **Internet access** for Home Assistant: everything comes from public
  sources.
* Nothing to pay and no account needed for the aircraft. The two free keys
  above are optional.
* Home Assistant installs the Python package it needs (`saw-livetrack`) by
  itself the first time the integration loads.

---

## Install it, step by step

### From the Marketplace (recommended)

1. In Home Assistant, open **Settings → Marketplace** (HACS).
2. Search for **Live Track SALT** and open it.
3. Choose **Download** (or **Install**).
4. **Restart Home Assistant**: **Settings → System → Repairs** offers the
   restart, or use **Settings → System → Restart Home Assistant**.

If the search doesn't find it, add it by its link: choose **Add from link** (or
the three-dot menu → **Custom repositories**), enter
`StrausbergAutomationWorks/LiveTrackSALT`, choose **Integration** if asked for the
type, then carry on from step 3.

The Marketplace then offers each new release as an update.

### By hand

1. Download the source code of the
   [latest release](https://github.com/StrausbergAutomationWorks/LiveTrackSALT/releases/latest).
2. Copy its `custom_components/live_track_salt` folder into the
   `custom_components` folder of your Home Assistant configuration folder
   (create `custom_components` if it is not there).
3. Restart Home Assistant.

To update by hand, replace the folder with the new release's and restart.

---

## Set it up, step by step

The setup dialog is in English.

1. Open **Settings → Devices & services**.
2. Choose **Add integration** (bottom right) and search for **Live Track
   SALT**.
3. **Centre of the focus area**: drag the marker to the middle of the area
   where you want to see every aircraft. It starts at your home. To keep your
   home private, move it ([why](#what-it-sends-and-downloads)).
4. **Radius of the focus area (km)**: how far from the centre every aircraft
   is shown, from 1 to 463 km (0.6 to 288 miles). If unsure, keep 56 km
   (35 miles).
5. **Most aircraft shown in the focus area (listed aircraft are always shown)**: keep 250. It is a safety
   limit for the focus area only.
6. **Show listed aircraft outside the focus area**: keep it on. Off keeps the
   listed aircraft to the focus area too.
7. Leave the two key fields empty for now. Each is explained below.
8. Choose **Submit**.

That is all. Listed aircraft that are flying appear within a minute, and the
aircraft in your focus area within 15 seconds. The entry is titled with the
centre and radius, for example `39.817, -84.050 - 56 km`. There is one entry
only: the list is the same wherever the focus area is, so a second entry is
refused. Federal law-enforcement aircraft from the FAA registry appear after
the registry has downloaded, usually within the first minutes
([What it sends and downloads](#what-it-sends-and-downloads)).

### Change what it shows: the options

Open **Settings → Devices & services → Live Track SALT → Configure** (the
cog). Every option, in plain words:

| Option | What it does | Default |
|---|---|---|
| **Centre of the focus area** | moves the focus area; the entry's title follows | your home |
| **Radius of the focus area (km)** | how far from the centre every aircraft is shown, 1 to 463 km (0.6 to 288 miles) | 56 km (35 miles) |
| **Most aircraft shown in the focus area (listed aircraft are always shown)** | a safety limit, 1 to 1,000; when more aircraft are in the focus area, the nearest are kept. Listed aircraft and federal law-enforcement aircraft are always kept | 250 |
| **Show listed aircraft outside the focus area** | off keeps the listed aircraft to the focus area too | on |
| **adsb.lol API key (optional; your own, sent only to adsb.lol, which is asked while adsb.fi is failing)** | your own key for adsb.lol ([how to get one](#free-keys-that-switch-on-more-step-by-step)) | empty |

Clear a key field to stop using that key.

---

## Free keys that switch on more, step by step

Only adsb.lol's is a key you get yourself. It is free and personal: each
person who installs Live Track SALT gets their own. Paste it into **Settings →
Devices & services → Live Track SALT → Configure**, and choose **Submit**.

### adsb.lol (more requests to the second source, the whole world)

Live Track SALT asks adsb.fi first, and asks adsb.lol only while adsb.fi does
not answer. Without a key, adsb.lol allows 500 requests a day from one
internet address, which an adsb.fi outage can use up in about two hours. A key
raises that limit. You do not need one to start.

1. Open <https://www.adsb.lol/request>.
2. Fill in **email**, **What will you use it for?** and **How are you
   complying with the ODbL 1.0 licensing terms?** (name and company are
   optional), and choose **Send request**.
3. Confirm your email address within 24 hours: adsb.lol deletes a request
   that is not confirmed. adsb.lol says that it reads the ODbL answer before
   it sends a key, and that Outlook, Hotmail and Live addresses often reject
   its mail.
4. If you feed adsb.lol with a receiver of your own, use your feeder key
   instead. Your keys are under **My keys** on adsb.lol
   (<https://www.adsb.lol/mmb>).
5. Paste the key into **adsb.lol API key (optional; your own, sent only to adsb.lol, which is asked while adsb.fi is failing)**.

The key is sent only to adsb.lol. If adsb.lol refuses it (wrong or expired),
Live Track SALT carries on without it, and the sensor's `adsblol_key`
attribute shows `refused` until you change the key. Otherwise it shows `set`,
or `none` with no key. No password and no secret is needed.

---

## Put the map on a dashboard

The map is [LiveTrackMapCard](https://github.com/StrausbergAutomationWorks/LiveTrackMapCard),
the card every Live Track module draws on. **It is installed with Live Track
SALT**: nothing to download, nothing to copy, no resource to add.

1. Open **Settings → Dashboards** and choose **Add dashboard**.
2. Under **Community dashboards**, choose **Live Track**, then **Create**.

That is all. The map opens on your home when an aircraft is near it. **The
button under the zoom buttons brings every aircraft into view**, wherever the
listed ones are flying. Other Live Track modules appear on the same map by
themselves; the second tab has checkboxes for the modules that use them, such
as Live Track Ships. If **Live Track** is not listed, reload the page.

**On a dashboard you already have:** choose the pencil (**Edit dashboard**),
then **Add card**, then **Live Track Map Card**. Or choose **Manual** there and
paste this:

```yaml
type: custom:live-track-map-card
entity_filter:
  include:
    - domain: geo_location
      attributes:
        source: live_track_salt
```

Other Live Track modules go in `entity_filter` the same way: one more
`- domain: geo_location` rule for each source.

**On the map:**

* Each aircraft is drawn as its own type, turned to the direction it flies,
  and moves smoothly between the positions it reports.
* Point at a listed aircraft and its label names its agency (`CBP`, `ICE`). An
  ICE Air charter reads `ICE Air Charter?`, a detection `Detected, unconfirmed`.
  Other aircraft show their call sign, their operator or their type.
* **Point at** a marker to see who operates it, what the list says about it,
  its route when adsbdb knows it, and its photo when there is one. **Click** it for all its details and a
  larger photo, linked to its page ([Photos](#photos)).

The card keeps exactly one dashboard resource row for every Live Track module
together: the newest card version any of them carries, never an older one. A
card you installed yourself through the Marketplace is left alone. If your
dashboards' resources are set in YAML (`lovelace: resource_mode: yaml`),
nothing can be registered for you: a **Repairs** issue then gives the exact
line to add, which looks like this, with the integration's own address in
place of the placeholders:

```yaml
lovelace:
  resource_mode: yaml
  resources:
    - url: /live_track_salt/map-card/<12 hex>/live-track-map-card.js?v=<version>&h=<12 hex>
      type: module
```

Deleting the Live Track SALT entry hands the row to another Live Track module,
or removes it when none is left. If the integration's files are removed while
its entry is still set up, and no other Live Track module is installed,
remove the card's row yourself in **Settings → Dashboards → Resources**. To
install the card by hand instead, follow the card's README. A row you made
yourself, for a copy under `/local/` or at any other address, is never changed
or removed. While it loads the card, every Live Track module leaves the card to
it, even when a module carries a newer release, and nothing in **Repairs** says
so. To go back to the module's copy, remove your row in
**Settings → Dashboards → Resources** and restart Home Assistant. If you delete
your copy's file, remove its row too: while a row whose file is gone stays, the
module adds no row of its own. Any other map card that shows
`geo_location` entities shows the aircraft too, as plain markers.

---

## Use it in automations

Everything is an ordinary Home Assistant entity, so the automation editor
works with it, no code needed.

**A phone notification when a listed aircraft is on the map**:

1. **Settings → Automations & scenes → Create automation → Create new
   automation**.
2. **When**: **Add trigger**, type `numeric` in the search box, and choose
   **Numeric state crossed threshold**. Choose the **Entity** **Live Track
   SALT aircraft shown**, the **Attribute** **Listed shown**
   (`listed_shown`), and under **Above**, **Fixed number**, enter `0`.
3. **Then do**: **Add action**, search for your phone's notification action
   (it carries your phone's name), and enter a message, for example:

   ```text
   A listed enforcement aircraft is in the air
   ```

4. **Save**.

**Other ideas:** a light that turns on while a listed aircraft is inside your
focus area over Puerto Rico, from the **Show listed aircraft outside the
focus area** option turned off and the `listed_shown` attribute above 0; a
dashboard count of listed aircraft in the air from `listed_shown`; a message
when Live Track SALT proposes a new ICE Air tail for the list, from the
`proposed_for_list` attribute changing.

---

## Everything on the map, in detail

### Listed aircraft

[EnforcementAircraft](https://github.com/StrausbergAutomationWorks/EnforcementAircraft)
is a public list of aircraft used in immigration enforcement, published by
StrausbergAutomationWorks, each entry with its sources: federal
law-enforcement aircraft (DHS, CBP, ICE, DOJ, USMS), the charter airliners
that fly ICE Air, and state and local agencies with a sourced role in
immigration enforcement. On 19 November 2026 it held 416 aircraft, 344 of
them confirmed by their sources.

Live Track SALT asks for every aircraft on the list once a minute, wherever it
is. A listed aircraft is drawn with flashing red and blue lights and labelled
with its agency. Each one credits the list and the feed its position came
from.

Aircraft send their position by radio, a system called ADS-B. Volunteers
around the world run receivers and share what they hear through community
networks: Live Track SALT asks adsb.fi, and adsb.lol when adsb.fi does not
answer. Outside your focus area a listed aircraft moves once a minute.

On each aircraft: `enforcement_status` (`sourced`, `ice_air_charter` or
`detected_unconfirmed`), `enforcement_agency`, `enforcement_entry`,
`operator_short`, `outside_radius`, `identity` (the hex code), `callsign`,
`registration`, `aircraft_type`, `altitude_m`, `speed_kmh`, `course_deg`,
`last_seen`.

### ICE Air charters and ICE Air flights

Some airliners on the list fly ICE Air charters among other work. They are
labelled `ICE Air Charter?` and drawn with a steady glow: the question mark
says that the aircraft flies ICE Air charters, not that this flight is one.

While an aircraft registered in the United States broadcasts an ICE Air call
sign (`NASH`, the one in use since November 2026, `VELUX` or `TYSON` with two
digits, `TYS` with one to four digits, or `UX` with two digits, alone or after
`VEL` or `GXA`), it is an ICE Air flight: a charter's label loses its question mark, a listed government
aircraft keeps its own label, and `ice_air_flight` names the call sign family. An aircraft not on the list that flies one in your focus area is
drawn as a charter (`ice_air_charter_flight`), is remembered after a restart,
is watched everywhere from then on, and is listed in the sensor's
`proposed_for_list` attribute.

### Federal law-enforcement aircraft in the FAA registry

Every aircraft that the FAA registry (United States) lists as owned by a
federal law-enforcement agency is watched everywhere too, so an aircraft
registered after the list was built still appears. It is drawn in blue with
lights and named from the registry (`identified_by: faa_government`).

### Detections

An aircraft not on the list that broadcasts a call sign used by DHS (`TROY`
and digits) in your focus area is a detection. It is labelled `Detected,
unconfirmed`, drawn without lights under a dashed white ring, remembered after
a restart, and watched everywhere from then on. An aircraft whose address the
feed marks as privacy-protected is labelled `Potential PIA`, never more.

⚠ A detection is not a finding. Only the list's own review adds an aircraft
to the list.

### Your focus area

Every aircraft inside your focus area is drawn, as in
[Live Track Aircraft](https://github.com/StrausbergAutomationWorks/LiveTrackAircraft),
asked for every 15 seconds. When more aircraft are inside it than the option
**Most aircraft shown in the focus area (listed aircraft are always shown)** allows, the nearest are kept; listed aircraft are
always kept.

**With Live Track Aircraft installed**, each keeps to its own part: inside
Live Track Aircraft's area, Live Track Aircraft draws every aircraft, the
listed ones included; everywhere else Live Track SALT draws them. They share
one request to the sources, no aircraft is drawn twice, and a focus area that
lies wholly inside Live Track Aircraft's area costs no request of its own.

### Flight routes

For each aircraft, Live Track SALT asks adsbdb which route its call sign
flies, once per call sign. The answer is shown only when it fits where the
aircraft is: adsbdb's table is not always current, and a route that cannot be
true is left out. The hover box then shows both airports and an estimated
arrival time, and names adsbdb. Without a route it shows the aircraft's type
and registration. On 17 December 2026, of 44 airline flights near Kaliningrad
(Russia), adsbdb gave a route that fitted for 28.

Listed and government aircraft and flights on an ICE Air call sign are asked
for too, but adsbdb seldom knows them: on the same day it had a route for 4 of
18 such call signs. Such a flight often has no regular route, so read a route
shown there as one it has flown, not as proof of where it is going now. Any
other aircraft that flies under its registration is not asked for.

The arrival time is an estimate, not a schedule: the straight-line distance
left, at the aircraft's speed. With Live Track Aircraft installed, the two
share one set of answers and one limit on requests.

### Listed Coast Guard vessels: use Live Track Ships

Live Track SALT followed these vessels until version 0.1.12. Since 0.2.0 it
follows aircraft only, and [Live Track Ships](https://github.com/StrausbergAutomationWorks/LiveTrackShips)
draws the vessels: any Coast Guard vessel on the public
[EnforcementVessels](https://github.com/StrausbergAutomationWorks/EnforcementVessels)
list is marked with the red and blue glow wherever it sails inside your areas.
Both draw on the same map.

To see the waters the list names, add these in Live Track Ships, under **A
well-known stretch of water**: *Florida Straits and the Bahamas*, *Yucatán
Channel and western Cuba*, *Puerto Rico and the Mona Passage*, *Windward
Passage* and *Southern California*. ⚠ On 27 December 2026 Open Waters AIS heard
no ships at all in the Windward Passage, and few around Puerto Rico.

**Why it moved.** Live Track SALT asked Open Waters AIS for the listed vessels
by number. Since 27 December 2026 Open Waters records what each user asks for,
and keeps it for 90 days beside a shortened internet address and a code it can
trace back to the full one. That list of numbers pointed to a Live Track SALT
user by itself. Live Track Ships asks for areas of water, like anyone watching
ships there. Those areas are recorded too.

What an earlier version already sent stays in that record until the 90 days
have passed. The update deletes the Open Waters token kept in this integration.

### Photos

**Aircraft.** When you point at an aircraft, the map shows a photo of it from
[Planespotters.net](https://www.planespotters.net), if there is one, with the
photographer's name beside it. Click the aircraft to see the photo larger; the
photo links to its page on Planespotters.net. There is nothing to set up.

The photo is looked up only when someone points at that aircraft, never for
every aircraft on the map. Your Home Assistant asks Planespotters.net by the
aircraft's hex code and keeps the answer, a photo or no photo, for 12 hours, in
memory only, so a restart forgets it. The browser that shows the map loads the
picture straight from Planespotters.net. Home Assistant does not download,
store or pass on any picture.

⚠ A photo shows the aircraft as the photographer saw it, perhaps in an earlier
livery or with an earlier operator. Not every aircraft has a photo.

⚠ No photo is looked up for an aircraft that flies with a temporary address
for privacy (the Privacy ICAO Address program of the FAA, United States),
because that hex code does not identify the aircraft, or for a track without a
real hex code.

⚠ There is no option to turn photos off yet.

Each aircraft with a hex code carries `marker_photo_lookup`: the address on
your Home Assistant where the map asks for its photo. Only someone signed in
to your Home Assistant can use it. The recorder does not keep it. The photos are the work of their
photographers: see [Credits and licences](#credits-and-licences).

---

## All the entities it creates

| Entity | What it is |
|---|---|
| `sensor.live_track_salt_aircraft_shown` | **Live Track SALT aircraft shown**: how many aircraft are on the map now, listed and in your focus area together |
| `geo_location.salt_aircraft_…` | one per aircraft, named from its hex code (`geo_location.salt_aircraft_a1b2c3`); it comes and goes with the aircraft |

Each marker carries `source: live_track_salt`, and its state is its distance
from the centre of your focus area in kilometres.

The sensor's attributes say what is happening: `listed_shown` (listed aircraft
on the map), `outside_radius` (aircraft drawn outside your focus area),
`claimed_elsewhere` (aircraft Live Track Aircraft draws instead),
`federal_registrants`, `detected_by_callsign`, `proposed_for_list`,
`circle_status` (the last
answer for your focus area: `ok`, or what went wrong), `hex_status`,
`source_backoff`, `adsblol_key`, `list`, `radius_km`, `max_aircraft` and
`nationwide`.

⚠ **The markers have no unique ID, on purpose.** Aircraft come and go by the
thousand, and a registry row for each would make Home Assistant slower to
start for nothing. So they cannot be renamed, hidden or given an area in the
interface. Their entity IDs still come from the hex code, so the same
aircraft always gets the same ID. The sensor has a unique ID
and can be renamed.

⚠ **Your database.** Home Assistant's recorder stores a new row each time an
entity changes, and a moving marker changes at every update: every 15 seconds
in your focus area, once a minute elsewhere. Live Track SALT keeps only the
photo attributes out of the recorder itself. Unless you want the history of
every marker, keep them out of the recorder. Add this to `configuration.yaml`,
then restart:

```yaml
recorder:
  exclude:
    entity_globs:
      - geo_location.salt_aircraft_*
```

If your `configuration.yaml` already has a `recorder:` section, add only the
pattern to it, under `exclude:` and `entity_globs:`. A map card set to
draw history then has no trail to draw. The sensor is cheap to keep: its
attributes take few values, so the recorder stores them once.

Home Assistant also notes, for its voice assistants, every entity it has seen
that has no unique ID, and keeps the note for a month after the entity has gone.
So that these do not pile up, the integration removes a marker's note when the
marker goes, and at start-up any left from the last run. A marker you exposed to
an assistant yourself keeps its note.

---

## What it sends and downloads

**About your location.** The centre and radius of your focus area are sent to
adsb.fi at every update, every 15 seconds, and to adsb.lol while adsb.fi does
not answer. The centre is sent as you set it, and it starts at your home: to
stop sending your home, move the centre away from it (**Configure** →
**Centre of the focus area**) or delete the entry. When your focus area lies
wholly inside Live Track Aircraft's area, nothing is sent for it. The
once-a-minute request carries only the hex codes of the aircraft being
watched. Your adsb.lol key goes only to adsb.lol. The call signs of
the aircraft on the map are sent to adsbdb, once each. When someone points at an
aircraft on the map, its hex code is sent to Planespotters.net, at most once
every 12 hours for each aircraft, and the browser showing the map loads the
photo from there. There is no option to stop this
yet. Nothing else about you is sent anywhere. Each service sees your
internet address, as any website does.

⚠ **These services can tell that you use Live Track SALT.** The requests for
your focus area name this integration, and the list of watched aircraft is the
same for everyone who uses it. We found no published statement from adsb.fi on
what it logs or how long it keeps it (27 December 2026), so assume your
requests are recorded beside your internet address.

**How much.** Sizes measured on 19 November 2026 at 01:25 Central Time
(United States). ⚠ That is night in North America, when far fewer aircraft
fly.

| Source | What and how often | Measured size | After an error |
|---|---|---|---|
| adsb.fi | every aircraft in your focus area, every 15 seconds; one request a minute for every watched aircraft together (the list's, the FAA registry's federal law-enforcement aircraft and the detections) | focus area of 56 km (35 miles): 0.7 KB (1 aircraft); of 463 km (288 miles) over Texas: 18.9 KB (37 aircraft), and 307 KB (535 aircraft) by day on 1 November 2026 at 14:01; the once-a-minute request for the list's 416 aircraft: 3.6 KB (6 in the air) | asks adsb.lol instead. A source that refuses with HTTP 429 is skipped for the time it asks, up to 15 minutes; after two other failures in a row, for 1 minute, doubling up to 10 minutes. A failed focus area keeps its last answer for three updates |
| adsb.lol | the same requests, only while adsb.fi does not answer; the focus area at most every 30 seconds | focus area of 463 km over Texas: 18.3 KB | the same |
| Planespotters.net | one request for an aircraft's photo the first time someone points at it, then none for that aircraft for 12 hours. Answers are kept in memory only. The browser showing the map loads the photo itself | 407 bytes with a photo, 13 bytes without (two aircraft, 21 November 2026) | after HTTP 429, no photo is asked for during the time Planespotters.net asks, or for 10 minutes; after HTTP 403, for a day |
| adsbdb | one request per new call sign, at least 1 second apart and at most 200 an hour; an answer is kept 30 days, an "unknown" 24 hours. Answers are kept in memory only | about 640 bytes | not asked again for 15 minutes; all requests pause 15 minutes after HTTP 429 |
| EnforcementAircraft, from GitHub | a checksum file every 6 hours; the list itself only when it has changed | checksum 91 bytes; list 292 KB | tried again at the next hourly check; the copy you have stays in use |
| FAA aircraft registry (United States) | checked once a day; downloaded from `registry.faa.gov` when your copy is 7 days old | 73.1 MB | tried again the next day; the copy you have stays in use |

The downloaded files are shared with other Live Track modules, so each is
downloaded once however many modules you install. They are kept in Home
Assistant's `.storage` folder under names beginning `saw_`. If you remove Live
Track SALT and no other Live Track module uses them, you can delete them by
hand.

---

## Help it grow

Live Track SALT is still growing. We add data sources as we find them, and we
want to know what you would like next.

### Suggest something

Is your area or data source missing? Is something wrong, or hard to
understand? Tell us whichever way is easier for you:

* [**Fill in a short form**](https://github.com/StrausbergAutomationWorks/LiveTrackSALT/issues/new?template=en.yml)
  in English. You need a free GitHub account.
* **Write an email** to
  [StrausbergAutomationWorks@recordwise.org](mailto:StrausbergAutomationWorks@recordwise.org).
  No account needed.

Either way, it helps to tell us:

* what you would like to see, and where in the world;
* a link to where the data is published, if you know one (an open-data page,
  a public feed, a service's website): not needed, but it helps;
* your Home Assistant language, if the problem is the wording or a
  translation.

Write in English or in your own language, whichever is easier for you.

An aircraft that belongs on the list goes to
[EnforcementAircraft](https://github.com/StrausbergAutomationWorks/EnforcementAircraft),
which keeps the list, not to this form.

### Add it yourself, with our help

If you would like to add something yourself, we will help you do it, from
the first question to the finished release. You do not need to be a
developer to start:

* **A translation.** The words in the setup dialog are a short list of
  phrases in one text file. We will show you which file and which lines.
* **A new source.** Tell us where the data is published. We can write the
  code together, or look over yours.
* **Testing where you live.** Install it, look at your part of the map, and
  tell us what is right and what is not.
* **A fix to this README.** If a step did not match what you saw, tell us
  what you saw.

[**Tell us what you have in mind**](https://github.com/StrausbergAutomationWorks/LiveTrackSALT/issues/new?template=en.yml)
or write to
[StrausbergAutomationWorks@recordwise.org](mailto:StrausbergAutomationWorks@recordwise.org),
and we will reply with the next steps.

---

## Languages

This README: **English**, [Español](README.es.md). Each translated README is
complete. None has yet been read by a native speaker. If Spanish is your
language, please tell us whether its README reads well: see
[Help it grow](#help-it-grow).

The setup dialog and the options are in English only for now, whatever your
Home Assistant language. If you speak another language, you can translate
them yourself: it is a short list of phrases in one file, and [we will help
you do it](#add-it-yourself-with-our-help).

Found a mistake in a translation, or need another language? Tell us at
<https://github.com/StrausbergAutomationWorks/LiveTrackSALT/issues>, or
[translate it with our help](#add-it-yourself-with-our-help).

---

## Credits and licences

* **adsb.fi** (<https://adsb.fi>): aircraft positions, open data for personal,
  non-commercial use only, under the terms in its
  [open data README](https://github.com/adsbfi/opendata), which ask to cite
  adsb.fi and link to its home page. By installing this integration you use
  adsb.fi, and its terms apply to you.
* **adsb.lol** (<https://adsb.lol>): aircraft positions, under the
  [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/).
  By installing this integration you use adsb.lol, and its terms apply to you.
  Both networks are run by volunteers: if you can, support them by feeding a
  receiver.
* **EnforcementAircraft** ([StrausbergAutomationWorks](https://github.com/StrausbergAutomationWorks/EnforcementAircraft)):
  the list of aircraft used in immigration enforcement, under the
  [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
* **The FAA aircraft registry** (Federal Aviation Administration, United
  States): owners of aircraft registered in the United States, and the
  federal law-enforcement aircraft, public data of the United States
  government, downloaded by each installation.
* **ADS-B Radar** (<https://adsb-radar.com>): the aircraft icons, used with
  permission and under its terms. The icons are not covered by this
  repository's MIT licence. Some icons, among them the Beechcraft King Air 350
  in the brand icon, were drawn by StrausbergAutomationWorks and donated to
  ADS-B Radar, so they are under its terms too. The dashed ring drawn over a
  detection is this integration's own. Details are in
  [ATTRIBUTION.md](ATTRIBUTION.md).
* **adsbdb** (<https://www.adsbdb.com>): flight routes. Its
  route data is the work of David Taylor (Edinburgh) and Jim Mason (Glasgow),
  and may not be copied or republished without permission, so answers are
  kept in memory only, never written to a file, and every aircraft showing an
  adsbdb route credits them.
* **Planespotters.net** (<https://www.planespotters.net>): the aircraft
  photos, through its [photo API](https://www.planespotters.net/photo/api) and
  under its terms. Each photo is the work of its photographer, who is named
  beside it, and links to its page on Planespotters.net. No photo is copied
  into this repository, and Home Assistant does not download, store or pass on
  any picture. By installing this integration you use Planespotters.net, and
  its terms apply to you.
* **The map card** is [LiveTrackMapCard](https://github.com/StrausbergAutomationWorks/LiveTrackMapCard),
  MIT, a copy of [ha-map-card](https://github.com/nathan-gs/ha-map-card) by
  nathan-gs, MIT. Its map tiles and their credits are in its README.

None of these organisations made or endorsed this integration.

**Code**: MIT, in [LICENSE](LICENSE).

**For developers:** the entities follow the shared Live Track map contract,
so every module renders on one map; the list readers, the aircraft icons, the
shared aircraft request and the photo lookups are in the
[saw-livetrack](https://pypi.org/project/saw-livetrack/) library. The tests
run with `python -m unittest discover -s tests`, with `saw-livetrack`
installed.

---

## Keywords

Home Assistant immigration enforcement · ICE · ICE Air · deportation flights ·
CBP · DHS · Coast Guard · immigration aircraft · enforcement aircraft ·
ADS-B · ADS-B map · flight tracking · aircraft tracker ·
vuelos de deportación · aviones de ICE · inmigración · control migratorio ·
Guardia Costera · adsb.fi · adsb.lol · adsbdb · EnforcementAircraft ·
FAA registry · ADS-B Radar · Planespotters.net ·
aircraft photos · geo_location · map card ·
Lovelace · HACS · Marketplace · Live Track · LiveTrack ·
StrausbergAutomationWorks

---

**Acknowledgement.** StrausbergAutomationWorks acknowledges the Indigenous
peoples of every land and water on this map, all over the world, and pays its
respect to their Elders, past and present.
