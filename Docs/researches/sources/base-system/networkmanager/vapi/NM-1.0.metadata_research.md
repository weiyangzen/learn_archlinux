# Research: sources/base-system/networkmanager/vapi/NM-1.0.metadata

Source group: `group-004160-44aacf813c8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/vapi/NM-1.0.metadata`

- **Purpose:** Vala metadata override file for `libnm` bindings; adjusts naming, typing, and symbol ownership when generating Vala API from GIR.
- **Important symbols/config:**
  - Async/name fixes: `Client.new_async name="new_@async"`, `DeviceWifi.request_scan_options_async finish_name=...`.
  - Type corrections to Vala-friendly containers: e.g. `Device.lldp_neighbors`, `Device.ports`, `IPConfig.addresses` mapped to `GLib.GenericArray<...>`.
  - Virtual/out annotations: `VpnEditorPlugin.get_vt#virtual_method`, `.out_vt_size out`.
  - Large regex-based constant remapping groups (`SETTING_*`, `DEVICE_*`, `VPN_*`, `WIREGUARD_*`, etc.) to attach C constants/functions to specific `NM.*` classes and normalize names.
  - Explicit enum-like fix: `VLAN_FLAGS_ALL ... type="NM.VlanFlags"`.
- **Dependencies:** Implicitly depends on `libnm` GIR symbol names staying compatible with these patterns.
- **Integration role:** Consumed during VAPI generation to make produced Vala API usable/idiomatic and keep constants/methods under correct class namespaces.
- **Risks:**
  - Header comment states API is unstable.
  - Regex remaps are broad; upstream symbol renames/additions can silently change binding results.
  - Manual typing overrides can drift from actual GIR/C ABI if upstream signatures change.
- **Study notes:** Treat this as a binding patch layer; when Vala compile/runtime issues appear, check this file first for stale `name=`, `type=`, and regex parent mappings.

## `sources/base-system/networkmanager/vapi/libnm.deps`

- **Purpose:** Declares Vala package dependency list for `libnm` VAPI.
- **Important symbols/config:** Single dependency: `gio-2.0`.
- **Dependencies:** Requires GLib/GIO Vala package availability in build environment.
- **Integration role:** Ensures consumers of generated `libnm.vapi` also pull GIO types used by the API.
- **Risks:** Minimal, but missing/incorrect versioned GIO package in toolchain breaks Vala compilation.
- **Study notes:** If adding new external types in metadata/GIR, this deps file may need additional packages.

## `sources/base-system/networkmanager/vapi/meson.build`

- **Purpose:** Meson rule to generate and install Vala bindings from GIR.
- **Important symbols/config:**
  - Uses `gnome.generate_vapi(...)`.
  - Inputs: `libnm_name`, `libnm_gir[0]`.
  - Package exposure: `packages: 'gio-2.0'`.
  - `install: true` publishes generated VAPI.
- **Dependencies:** Meson GNOME module + GIR artifact (`libnm_gir`) + `gio-2.0`.
- **Integration role:** Build-system bridge from introspection data to distributable Vala API (`libnm` VAPI).
- **Risks:**
  - Build breakage if `libnm_gir` target/index changes.
  - Dependency mismatch if `meson.build` package list diverges from `libnm.deps`.
- **Study notes:** Keep `packages` and `.deps` aligned; metadata, GIR, and this rule form one pipeline.

