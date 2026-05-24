# Research: sources/desktop/plasma-workspace/applets/systemmonitor/diskusage/contents/config/faceproperties

Source group: `group-012468-65051e1dfb86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/diskusage/contents/config/faceproperties`

### Purpose
Defines default visualization and sensor wiring for the System Monitor disk-usage applet face. It configures both which chart face to use and how disk metrics are prioritized/displayed.

### Important Symbols / Configuration
- `[Config]`
  - `chartFace=org.kde.ksysguard.horizontalbars`: selects the horizontal bar face plugin.
  - `highPrioritySensorIds=["disk/.*/usedPercent"]`: regex-like sensor pattern for per-disk used percentage; likely drives prominent series.
  - `totalSensors=["disk/all/usedPercent"]`: aggregate disk usage percentage across all disks.
  - `lowPrioritySensorIds=["disk/all/total"]`: lower-priority aggregate total-capacity metric.
- `[FaceConfig]`
  - `rangeAuto=true`: auto-range enabled for chart scaling.
  - `rangeFrom=0`, `rangeTo=100`: explicit percent bounds, consistent with `usedPercent` sensors.

### Dependencies
- KDE Plasma System Monitor face/plugin id: `org.kde.ksysguard.horizontalbars`.
- Sensor namespace/provider expected to expose:
  - `disk/.*/usedPercent`
  - `disk/all/usedPercent`
  - `disk/all/total`

### Integration Role
Acts as a static applet config artifact loaded by Plasma workspace’s system monitor applet at runtime to bind disk sensors to a predefined face and value range.

### Risks / Edge Cases
- Pattern `disk/.*/usedPercent` may match unexpected sensor ids if naming conventions change.
- Mixing percent sensors with `disk/all/total` (capacity) can be semantically inconsistent in one face unless the UI clearly separates units.
- `rangeAuto=true` plus fixed `0..100` may produce ambiguous behavior depending on face implementation precedence.
- Hardcoded plugin id creates coupling; face id changes would break rendering choice.

### Study Notes
- Verify sensor id schema in the data engine to confirm regex handling and exact unit metadata.
- Check face implementation rules for priority lists and interaction between `rangeAuto` and fixed range.
- Compare with other applet `faceproperties` files to infer intended conventions for total vs per-device metrics.

