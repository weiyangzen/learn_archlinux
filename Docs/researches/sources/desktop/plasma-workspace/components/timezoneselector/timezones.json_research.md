# Research: sources/desktop/plasma-workspace/components/timezoneselector/timezones.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/plasma-workspace/components/timezoneselector/timezones.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/plasma-workspace/components/timezoneselector/timezones.json/chunk-7b94b8c63157-00001-of-00002_research.md` |
| 2 | 262144-365342 | `Docs/researches/chunks/sources/desktop/plasma-workspace/components/timezoneselector/timezones.json/chunk-7b94b8c63157-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7b94b8c63157-00001-of-00002`

## CHUNK Analysis — `sources/desktop/plasma-workspace/components/timezoneselector/timezones.json` (bytes `0-262144`, part 1/2)

**Purpose**
- Static geospatial dataset for timezone picking UI: maps world regions to IANA timezone IDs (`tzid`) so a map click/selection can resolve to a timezone.

**Important symbols / structure**
- Root object: GeoJSON-like `{"type":"FeatureCollection","features":[...]}`
- Per feature:
  - `type: "Feature"`
  - `geometry.type`: mostly `Polygon`, some `MultiPolygon`
  - `geometry.coordinates`: longitude/latitude pairs, nested by geometry type
  - `properties.tzid`: canonical timezone key (examples: `Africa/Abidjan`, `America/New_York`, `Asia/Tokyo`)
- This chunk covers many Africa/America/Antarctica/Asia zones and includes antimeridian/polar edge cases (`±180`, large Antarctica bands).

**Dependencies**
- Consumer must parse GeoJSON-style geometry and support both `Polygon` and `MultiPolygon`.
- `tzid` values depend on IANA tz database naming conventions.
- Coordinate interpretation assumes standard lon/lat ordering (WGS84-style usage).

**Integration role**
- Data layer for `timezoneselector`: rendering timezone regions and mapping pointer hits to `properties.tzid`.
- Likely paired with UI logic for highlighting, hit-testing, and returning selected timezone string to settings/session code.

**Risks / caveats**
- Large static payload: memory/load-time impact and slower hit-testing if not indexed.
- Precision/border ambiguity near coastlines/borders and tiny islands.
- Antimeridian and polar geometries can break naive point-in-polygon logic.
- Potential upstream drift: `tzid` names and political boundaries can change over time.
- This chunk ends mid-feature (truncated view), so full-file validity cannot be confirmed from this part alone.

**Study notes**
- Verify parser handling of coordinate nesting depth:
  - `Polygon`: `[[[lon,lat],...]]`
  - `MultiPolygon`: `[[[[lon,lat],...]], ...]`
- Audit for fallback behavior when a click lands outside polygons.
- Confirm update pipeline/source-of-truth for regenerating this JSON when tzdb/geodata changes.

### Chunk 2: `chunk-7b94b8c63157-00002-of-00002`

## `sources/desktop/plasma-workspace/components/timezoneselector/timezones.json` (chunk `00002-of-00002`)

**Purpose**
- This chunk is the tail of a large GeoJSON-like timezone boundary dataset used by Plasma’s timezone selector.
- It maps geographic regions to IANA timezone IDs via `properties.tzid` (for example `Europe/London`, `Pacific/Auckland`, `Etc/UTC`).

**Important symbols / configuration**
- Each entry is a `Feature` with:
  - `geometry.type`: `Polygon` or `MultiPolygon`
  - `geometry.coordinates`: longitude/latitude rings
  - `properties.tzid`: canonical timezone key used by application logic
- The chunk includes many Europe/Indian/Pacific zones plus Australia and Atlantic entries, with many island micro-polygons.
- Coordinates are high-precision decimal lon/lat and include antimeridian edges (`-180`/`180`) in Pacific zones (notably Fiji-like shapes).

**Dependencies**
- Requires strict JSON parsing.
- Requires geospatial point-in-polygon handling over WGS84-style lon/lat coordinates.
- UI/map logic must correctly handle:
  - MultiPolygon geometries
  - Small islands/exclaves
  - Dateline wrapping (antimeridian)

**Integration role**
- Provides the spatial lookup layer: user click/point on map -> polygon hit -> `tzid` -> timezone selection.
- Complements timezone metadata elsewhere (offset/DST are not present here; this file is geometric mapping data).

**Risks**
- Large static payload implies parse/load and memory cost.
- Dateline-crossing polygons can misclassify points if geometry code is naive.
- Very small polygons (islands, enclaves) increase miss risk with coarse hit-testing.
- Timezone/political boundary updates can stale this file over time.
- Potential edge ambiguity where neighboring timezone polygons touch or overlap.

**Study notes**
- Validate expected schema at load (`Feature`, `geometry`, `properties.tzid`).
- Test hit-detection specifically for antimeridian cases and tiny island zones.
- Check special synthetic-looking regions (`Etc/UTC` and some polar rectangles) for intended behavior in selector UX.
- Cross-check that every returned `tzid` is resolvable by the timezone backend used by Plasma.
