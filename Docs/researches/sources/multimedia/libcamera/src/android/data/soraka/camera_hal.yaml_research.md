# Research: sources/multimedia/libcamera/src/android/data/soraka/camera_hal.yaml

Source group: `group-025376-b4eda7c0d079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/android/data/soraka/camera_hal.yaml`

**Purpose**  
Defines static Android camera HAL metadata for the `soraka` device: maps ACPI camera device paths to logical camera-facing direction and sensor rotation.

**Important symbols / configuration**  
- Top-level key: `cameras`
- Camera entry `\\_SB_.PCI0.I2C4.CAM1`
  - `location: front`
  - `rotation: 0`
- Camera entry `\\_SB_.PCI0.I2C2.CAM0`
  - `location: back`
  - `rotation: 0`

**Dependencies**  
- Consumed by libcamera Android integration/device data loader for `soraka`.
- Depends on platform firmware/ACPI naming stability (`\\_SB_.PCI0.I2C*.CAM*` paths must match runtime-discovered devices).
- Implicitly tied to Android camera framework expectations for facing and orientation metadata.

**Integration role**  
Acts as board-specific HAL configuration that bridges low-level camera identifiers (ACPI nodes) to user-visible camera properties used by Android camera clients.

**Risks / pitfalls**  
- ACPI path mismatch leads to missing or misclassified cameras.
- Incorrect `location` causes front/back swap in apps.
- Incorrect `rotation` causes wrong preview/capture orientation.
- File is minimal; no fallback/validation hints are visible here.

**Study notes**  
- Verify where this YAML is parsed and how unmatched camera nodes are handled.
- Cross-check ACPI node names against actual hardware tables for `soraka`.
- Confirm whether `rotation` semantics are degrees clockwise and whether additional transforms are applied elsewhere.

