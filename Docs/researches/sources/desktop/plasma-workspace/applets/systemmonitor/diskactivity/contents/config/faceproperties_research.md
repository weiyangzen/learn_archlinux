# Research: sources/desktop/plasma-workspace/applets/systemmonitor/diskactivity/contents/config/faceproperties

Source group: `group-012466-604a6232b998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/diskactivity/contents/config/faceproperties`

### Purpose
Defines the default visualization “face” and chart behavior for the Plasma System Monitor disk activity applet.

### Important Symbols / Configuration
- `[Config]`
  - `chartFace=org.kde.ksysguard.linechart`
    - Selects the line chart renderer/plugin for this widget face.
  - `highPrioritySensorIds=["disk/all/write","disk/all/read"]`
    - Marks aggregate disk write/read sensors as prioritized data sources.
- `[FaceConfig]`
  - `rangeAuto=true`
    - Enables automatic y-axis/range scaling.
  - `lineChartStacked=true`
    - Enables stacked line-chart mode (values visually accumulated).

### Dependencies
- KDE System Monitor face/plugin ID: `org.kde.ksysguard.linechart`.
- Sensor naming contract expected from the metrics backend:
  - `disk/all/write`
  - `disk/all/read`

### Integration Role
This file is part of the applet’s packaged defaults under `contents/config`, so it influences initial UI behavior without code changes. It bridges:
- data layer (sensor IDs),
- rendering layer (face plugin),
- UX defaults (auto-range + stacked display).

### Risks / Fragility
- Hardcoded sensor IDs can break if backend sensor naming changes.
- `lineChartStacked=true` may reduce clarity for users wanting separate, non-accumulated trends.
- Auto-range can hide absolute performance comparisons over time (visual rescaling effect).

### Study Notes
- Verify where `highPrioritySensorIds` is consumed to confirm whether it affects polling priority, sorting, or display emphasis.
- Compare with other applet `faceproperties` files to identify shared schema and reusable defaults.
- Check runtime fallback behavior when `chartFace` plugin ID is unavailable.

