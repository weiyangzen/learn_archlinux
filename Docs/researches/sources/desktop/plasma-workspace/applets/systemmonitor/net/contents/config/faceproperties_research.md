# Research: sources/desktop/plasma-workspace/applets/systemmonitor/net/contents/config/faceproperties

Source group: `group-012472-6cf8b1c8709c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/plasma-workspace/applets/systemmonitor/net/contents/config/faceproperties`

### Purpose
Defines default face/presentation properties for the Plasma System Monitor **network** applet. This is a small config payload controlling which chart face is used and which sensors are prioritized.

### Important symbols / configuration
- `[Config]`
  - `chartFace=org.kde.ksysguard.linechart`
    - Selects the line-chart visualization plugin/face.
  - `highPrioritySensorIds=["network/all/download","network/all/upload"]`
    - Marks aggregate network download/upload sensors as priority signals.
- `[FaceConfig]`
  - `lineChartSmooth=true`
    - Enables smoothed rendering for the selected line chart.

### Dependencies
- KDE Plasma System Monitor/Plasma Workspace config loading conventions (`[Config]`, `[FaceConfig]`).
- A face/plugin identified as `org.kde.ksysguard.linechart`.
- Sensor IDs exposed by the system monitor backend for:
  - `network/all/download`
  - `network/all/upload`

### Integration role
Acts as the default UI behavior for the network applet’s chart face. It ties backend sensor identifiers to a specific frontend visualization mode so the applet surfaces total network throughput prominently.

### Risks
- Hardcoded sensor IDs may fail silently or degrade UX if backend naming changes.
- `chartFace` depends on plugin availability; missing plugin could trigger fallback behavior.
- Smoothing (`lineChartSmooth=true`) may trade precision feel for readability and add minor rendering cost.

### Study notes
- Check sibling applet `faceproperties` files to confirm shared patterns and defaults.
- Verify where `highPrioritySensorIds` is consumed in code to understand impact (ordering, alerts, sampling priority).
- Confirm whether `lineChartSmooth` is face-specific or globally interpreted for chart faces.

