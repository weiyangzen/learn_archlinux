# Research: sources/multimedia/libcamera/src/android/data/nautilus/camera_hal.yaml

Source group: `group-025375-545498f65902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/android/data/nautilus/camera_hal.yaml`

### Purpose
Device-specific Android camera HAL metadata for the `nautilus` target, mapping discovered camera identifiers to user-facing properties (`location`, `rotation`).

### Important symbols / configuration
- Top-level key: `cameras`
- Camera entry 1 key: `\\_SB_.PCI0.I2C2.CAM0`
  - `location: back`
  - `rotation: 0`
- Camera entry 2 key: `\\_SB_.PCI0.XHCI.RHUB.HS09-9:1.0-04f2:b647`
  - `location: front`
  - `rotation: 0`
- License marker: `SPDX-License-Identifier: CC0-1.0`

### Dependencies
- Relies on exact identifier matching for camera devices (ACPI-like path for one sensor, USB path with VID:PID `04f2:b647` for the other).
- Consumed by libcamera Android integration data path (`src/android/data/...`) for static per-device camera characteristics.

### Integration role
- Bridges low-level device enumeration names to Android-facing camera placement semantics.
- Affects how front/back camera identity is exposed to higher layers and clients.
- `rotation` values inform orientation handling assumptions in HAL metadata.

### Risks / fragility
- Identifier mismatch (firmware/device path changes, USB topology changes) can break mapping silently or mislabel cameras.
- Incorrect `location` leads to wrong camera selection UX behavior.
- Incorrect `rotation` can cause orientation issues in capture/preview pipelines.

### Study notes
- Validate where this YAML is loaded in Android/libcamera path and how unmatched devices are handled.
- Check whether `rotation` is interpreted as sensor mount angle or display compensation value in this stack.
- Compare with other board YAMLs to confirm schema stability and optional keys.

