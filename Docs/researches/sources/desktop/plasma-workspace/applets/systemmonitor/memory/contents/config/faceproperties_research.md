# Research: sources/desktop/plasma-workspace/applets/systemmonitor/memory/contents/config/faceproperties

Source group: `group-012470-bdef40c606f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/memory/contents/config/faceproperties`

**Purpose**
- Defines default visualization and sensor wiring for the System Monitor memory applet face.
- Configures how memory metrics are mapped into chart inputs and display range behavior.

**Important symbols / configuration**
- `[Config]`
  - `chartFace=org.kde.ksysguard.piechart`: selects pie chart renderer face.
  - `highPrioritySensorIds=["memory/physical/used"]`: emphasizes used-memory absolute value.
  - `totalSensors=["memory/physical/usedPercent"]`: uses used-memory percentage as the total/progress basis.
  - `lowPrioritySensorIds=["memory/physical/total"]`: includes total physical memory as lower-priority context.
- `[FaceConfig]`
  - `rangeAuto=true`: chart range is auto-managed.
  - `rangeFrom=0`, `rangeTo=100`: explicit percent-style bounds, consistent with `usedPercent`.

**Dependencies**
- KDE System Monitor sensor namespace (`memory/physical/*`) from KSysGuard data providers.
- Face plugin id `org.kde.ksysguard.piechart` must exist and be loadable.
- Consumer parser must support JSON-like list syntax in INI values.

**Integration role**
- Acts as static default config consumed by the Plasma applet at runtime.
- Bridges sensor backend ids to UI face semantics (priority/total/range), shaping memory widget behavior without code changes.

**Risks**
- Sensor id drift/rename would silently break displayed values.
- Mixed semantics (absolute sensors + percent total) may confuse downstream assumptions if a face expects uniform units.
- If `rangeAuto` and fixed `0..100` are interpreted differently by renderer versions, behavior may vary across Plasma/KSysGuard updates.

**Study notes**
- Verify where this file is loaded in applet initialization and whether user overrides supersede it.
- Cross-check other applet `faceproperties` files for consistent `totalSensors` semantics (percent vs absolute).
- Confirm pie chart face interpretation of `highPrioritySensorIds`/`lowPrioritySensorIds` in current framework version.

