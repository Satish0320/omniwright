---
name: maps-location
description: How to show maps, find addresses, calculate distance and use the person's location with care for cost and privacy. Use for store finders, delivery areas, routes and nearby lists.
---

# Maps and places

## User decides

Provider and cost: Google Maps, Mapbox, MapLibre with OpenStreetMap data, Apple. Prices are for each load and each address search. Set a limit in the account. Read the terms: Google does not allow saving most of its data or showing it on other maps. The free tile server of OpenStreetMap is not for larger products, and OpenStreetMap must be named.

Often no map is needed: a list with distance and a link "Open in maps" is faster and works for everyone.

## Address and place

- Search with suggestions: use session tokens, start after 3 letters, wait 250 ms, limit to the country.
- Save what the person typed, the cleaned parts, latitude, longitude and how exact it is. Let them move the pin.
- Address forms differ by country. Do not demand a state or postcode everywhere.
- Order is a classic mistake: GeoJSON and Mapbox use **longitude, latitude**. Google and people say latitude, longitude.

## Near me

Ask only after a click, with a reason, and offer typing a place. Handle no, slow and inexact. Town level is often enough: ask and save no more than needed. Live tracking of people needs a clear yes, a visible sign and an end.

Distance in the database: PostGIS with an index (`ST_DWithin`), sort, then limit. Straight distance is not the way by road: say "about". Delivery area: a drawn area, tested with `ST_Covers`, checked again on the server at checkout. Time zones: from the place, not from the browser.

## Show it

- Load the map only when it is seen or clicked. A still picture first.
- Keys for the browser are limited to your domain. Server keys stay on the server.
- Many points: groups (clusters), only what is in view.
- On phones the map must not catch scrolling: two fingers.
- The same information as a list, for keyboard and screen readers.

## Check

Refused location, address that does not exist, two equal town names, the date line, a border of the area, slow network, cost of 1,000 visits.
