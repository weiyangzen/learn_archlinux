# Research: sources/base-system/usbutils/man/usbhid-dump.8

Source group: `group-009217-9330941944e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/usbutils/man/lsusb.8`

- **Purpose**
  - Man page for `lsusb(8)`, the core USB bus/device listing utility.
  - Documents summary listing, filtered queries, tree view, and verbose descriptor inspection.

- **Important symbols / configuration**
  - `-v/--verbose`: descriptor-heavy output (can combine with `-t`).
  - `-s [[bus]:[devnum]]`: decimal bus/device filter.
  - `-d [vendor]:[product]`: hex VID:PID filter.
  - `-D device`: inspect one `/dev/bus/usb/...` node directly (root required; verbose-like output).
  - `-t/--tree`: physical topology tree, with extra verbosity levels via repeated `-v`.
  - Return behavior: non-zero if specified device not found.

- **Dependencies**
  - Uses udev hardware database for human-readable vendor/product naming.
  - Reads USB device nodes under `/dev/bus/usb`.

- **Integration role**
  - Baseline enumeration command used alongside other usbutils tools (`usbview`, `usb-devices`, `usbhid-dump`, `usbreset`) for triage and identification.

- **Risks / caveats**
  - Root-only behavior for `-D` can surprise automation.
  - Filter bases differ (`-s` decimal vs `-d` hex), easy to misuse.
  - “Not found” maps to non-zero exit; scripts must handle this explicitly.

- **Study notes**
  - Distinguish `lsusb` default output (inventory) from `-v`/`-t` (diagnostics/topology).
  - Keep numeric-format expectations in mind when building wrappers.

---

### `sources/base-system/usbutils/man/lsusb.py.1`

- **Purpose**
  - Man page for `lsusb.py(1)`, a Python-based USB lister with richer interface/endpoints/driver-level reporting than `lsusb(8)`.

- **Important symbols / configuration**
  - `-i/--interfaces`: show interface details (excluding hubs).
  - `-I/--hub-interfaces`: include hub interface details.
  - `-u/--hide-empty-hubs`, `-U/--hide-hubs`: hub visibility controls.
  - `-e/--endpoints`: include endpoint details.
  - `-c/--color`, `-C/--no-color`: output styling.
  - `-f/--usbids-path`: override `usb.ids` path.

- **Dependencies**
  - Uses `usb.ids` for vendor/product naming (not udev hwdb per this page).

- **Integration role**
  - Complements `lsusb` when interface-to-driver mapping and endpoint-level visibility are needed for debugging Linux device binding.

- **Risks / caveats**
  - Documentation inconsistency/typo: `-I` text says both “including hubs” and “excluding hubs”.
  - Help text references `lsusb(1)` while related docs use `lsusb(8)`; possible section mismatch.
  - Behavior may vary with `usb.ids` freshness/path overrides.

- **Study notes**
  - Treat this as “deep inspect with Linux-driver context,” versus `lsusb` as primary enumerator.
  - Verify ambiguous options (`-I`) in implementation or runtime help before scripting.

---

### `sources/base-system/usbutils/man/usb-devices.1`

- **Purpose**
  - Man page for `usb-devices(1)`, a shell script printing detailed USB bus/device information.

- **Important symbols / configuration**
  - No CLI options documented; script-style output command.
  - Returns non-zero if `sysfs` is not mounted.
  - Data source paths called out explicitly:
    - `/sys/bus/usb/devices/usb*`
    - legacy `/proc/bus/usb/devices`
    - `/sys/kernel/debug/usb/devices`

- **Dependencies**
  - Requires mounted `sysfs` for normal operation.
  - Historically aligns with `usb/devices` views from `usbfs`/`debugfs`.

- **Integration role**
  - Fallback/introspection tool when canonical `usb/devices` file is unavailable; useful for scriptable diagnostics.

- **Risks / caveats**
  - Output intentionally differs from raw `usb/devices` ordering/format.
  - Only active (`*`) interfaces/endpoints are listed; inactive interface visibility is reduced.
  - Kernel/mount-layout differences can affect comparability across hosts.

- **Study notes**
  - Best used for operational troubleshooting on live systems, not strict format-stable parsing without normalization.

---

### `sources/base-system/usbutils/man/usbhid-dump.8`

- **Purpose**
  - Man page for `usbhid-dump(8)`, a HID-focused dump tool for report descriptors and live report streams.

- **Important symbols / configuration**
  - Target selection:
    - `-a/--address=bus[:dev]` (decimal, 1–255, `0` wildcard)
    - `-m/--model=vid[:pid]` (hex, 1–FFFF, `0` wildcard)
    - `-i/--interface=NUMBER` (`255` wildcard)
  - Dump mode: `-e/--entity=descriptor|stream|all` (abbrev allowed).
  - Stream control:
    - `-t/--stream-timeout` (default `60000 ms`, `0` = infinite)
    - `-p/--stream-paused`
    - `-f/--stream-feedback` (progress dots)
  - Runtime signal controls: `USR1/USR2` pause/resume.
  - Output format: chunked with header `BUS:DEVICE:INTERFACE:ENTITY TIMESTAMP` then hex bytes.

- **Dependencies**
  - Explicitly uses `libusb`.
  - Operates on HID interfaces and temporarily detaches kernel drivers.

- **Integration role**
  - Specialized low-level HID diagnostics beyond inventory tools; useful for reverse engineering/report analysis and device-input debugging.

- **Risks / caveats**
  - Detaches kernel drivers while active; can disrupt normal input flow.
  - High operator-risk with USB keyboards (loss of terminal control until timeout/SIGINT path).
  - Stream dumps may fragment large reports across chunks.

- **Study notes**
  - Prefer bounded timeouts for safety in interactive sessions.
  - Parse chunks as potentially partial stream framing for large reports.

---

### `sources/base-system/usbutils/man/usbreset.1`

- **Purpose**
  - Man page for `usbreset(1)`, utility to send a USB port reset to a selected device.

- **Important symbols / configuration**
  - Device selector formats:
    - `VVVV:PPPP` (VID:PID)
    - `BBB/DDD` (bus/device)
    - `SN:SERIAL` (serial)
    - `Product` (product-name match)
  - No-arg behavior: prints usage plus connected-device list.
  - Return behavior: non-zero if specified device not found.

- **Dependencies**
  - Depends on system USB enumeration/state sufficient to resolve IDs, bus/dev, serial, or product name.

- **Integration role**
  - Recovery/operations tool for unresponsive USB devices; typically used after identification via `lsusb`/related tools.

- **Risks / caveats**
  - Product-name matching may be ambiguous.
  - Reset is disruptive to active device sessions and can affect downstream services.
  - Quoting-sensitive product names (example shows quoted hub name).

- **Study notes**
  - Prefer deterministic selectors (`VID:PID` + bus/dev) in scripts.
  - Treat as remediation action, not passive inspection.

