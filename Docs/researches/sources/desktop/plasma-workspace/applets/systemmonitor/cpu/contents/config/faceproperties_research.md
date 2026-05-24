# Research: sources/desktop/plasma-workspace/applets/systemmonitor/cpu/contents/config/faceproperties

Source group: `group-012464-e9d1e78768ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/cpu/contents/config/faceproperties`

**Purpose**
- Defines default visualization and sensor wiring for the CPU system monitor applet face.
- Sets the face type to a pie chart and fixes the displayed metric range.

**Important symbols / configuration**
- `[Config]`
  - `chartFace=org.kde.ksysguard.piechart`: chooses the KSysGuard pie chart face plugin.
  - `highPrioritySensorIds=["cpu/all/usage"]`: primary metric to emphasize.
  - `totalSensors=["cpu/all/usage"]`: aggregate metric used for overall display/summary.
  - `lowPrioritySensorIds=["cpu/all/cpuCount","cpu/all/coreCount"]`: contextual metadata sensors (counts, not usage percentages).
- `[FaceConfig]`
  - `rangeAuto=false`: disables autoscaling.
  - `rangeFrom=0`, `rangeTo=100`: hard-codes percentage scale bounds.

**Dependencies**
- Depends on KSysGuard/System Monitor sensor namespace and IDs:
  - `cpu/all/usage`, `cpu/all/cpuCount`, `cpu/all/coreCount`.
- Depends on face plugin ID `org.kde.ksysguard.piechart` being available in the runtime Plasma/KSysGuard stack.

**Integration role**
- Acts as applet-level default face properties consumed by Plasma System Monitor UI at load time.
- Bridges backend sensor IDs to frontend chart behavior and prioritization.

**Risks / caveats**
- Sensor ID drift or backend renames will break data binding silently or degrade display quality.
- Fixed `0..100` range is correct for usage %, but not suitable if face/plugin behavior changes to non-percent metrics.
- `cpuCount` vs `coreCount` semantics may vary across architectures/virtualized environments.

**Study notes**
- Verify where this file is loaded in applet initialization to confirm precedence vs user overrides.
- Cross-check sensor ID definitions in KSysGuard data engine/provider code to confirm stability.
- Compare with other applet `faceproperties` files to understand shared conventions for priority sensor groups.

