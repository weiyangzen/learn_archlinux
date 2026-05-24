# Research: sources/desktop/plasma-workspace/applets/systemmonitor/coreusage/contents/config/faceproperties

Source group: `group-012462-cb490f9da475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/coreusage/contents/config/faceproperties`

### Purpose
Defines the default visualization and value range behavior for the System Monitor “core usage” applet face. It chooses which chart plugin to render and which CPU sensors to prioritize/display.

### Important symbols / configuration
- `[Config]`
  - `chartFace=org.kde.ksysguard.barchart`  
    Selects the bar chart face implementation.
  - `highPrioritySensorIds=["cpu/cpu.*/usage"]`  
    Regex-like sensor selector for per-core CPU usage sensors; marked as high-priority.
  - `totalSensors=["cpu/all/usage"]`  
    Aggregate CPU usage sensor for total/overall value.
- `[FaceConfig]`
  - `rangeAuto=false`  
    Disables automatic axis/range scaling.
  - `rangeFrom=0`
  - `rangeTo=100`  
    Fixes chart range to percentage semantics (0–100).

### Dependencies
- KDE Plasma System Monitor/Plasma Workspace config loading.
- KSysGuard sensor ID namespace (`cpu/.../usage`).
- Face plugin ID `org.kde.ksysguard.barchart` being available.

### Integration role
Acts as a static preset consumed by the applet at startup/config load, binding CPU sensor streams to a specific chart face with a fixed percentage range. It ensures consistent cross-device CPU usage presentation.

### Risks / edge cases
- Hard dependency on sensor naming conventions; changed IDs would break data binding.
- `rangeAuto=false` with fixed `0..100` assumes normalized percentage sensors; non-normalized values would clip/misrepresent.
- If `org.kde.ksysguard.barchart` is missing/renamed, face selection may fail or fall back.

### Study notes
- Verify where this file is parsed to confirm precedence vs user overrides.
- Check whether `cpu/cpu.*/usage` is true regex or pattern-matching variant in this stack.
- Compare with other applet `faceproperties` files to understand shared schema and optional keys.

