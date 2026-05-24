# Research: sources/gaming/proton/proton_3.7_tracked_files

Source group: `group-017915-5f0d019d13dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/proton_3.7_tracked_files`
- **Purpose**: Snapshot of files/directories tracked for a Proton 3.7 runtime/prefix payload (effectively a Wine prefix + Proton runtime layout).
- **Important symbols/configuration**:
  - Registry hives: `system.reg`, `user.reg`, `userdef.reg`.
  - Device mappings: `dosdevices/*` (`c:`, `z:`, `com*`).
  - Prefix structure: `drive_c/users/*`, `Program Files`, `windows/system32`, `windows/syswow64`, `winsxs`.
  - Graphics/audio stack signals: `d3d*`, `dxgi`, `vulkan-1.dll`, `winevulkan.dll`, `openal32.dll`, `xaudio*`, `xinput*`.
- **Dependencies**: Implies dependency on Wine/Proton-provided DLLs, WOW64 dual-arch layout, and Steam runtime packaging consistency.
- **Integration role**: Acts as a canonical file inventory for packaging/validation, migration, or reproducibility checks during build/distribution.
- **Risks**:
  - Very large static inventory is brittle across Proton/Wine updates.
  - Duplicated `system32`/`syswow64` trees can hide architecture-specific drift.
  - Missing semantic metadata (version/hash/owner/perms) limits integrity checking.
- **Study notes**: Compare this list against newer Proton branches to identify ABI/runtime deltas (especially D3D/Vulkan/VC runtimes and `winsxs` manifests).

### `sources/gaming/proton/steampipe_fixups.py`
- **Purpose**: Preserve filesystem semantics that Steampipe may lose (empty dirs + read-only file bits), then restore them after upload/download.
- **Important symbols/configuration**:
  - `DEFAULT_MANIFEST_NAME = "steampipe_fixups.json"`.
  - Manifest fields: `id` (randomized build-churn marker), `empty_dirs`, `no_write_paths`.
  - Core funcs: `process_dir()`, `do_process()`, `do_restore()`, `canonicalize()`.
- **Dependencies**: Python stdlib only (`json`, `os`, `secrets`, `stat`; `sys` imported in `__main__`).
- **Integration role**: Build pipeline helper around Steampipe round-trips; ensures prefix artifacts keep expected directory/perms behavior.
- **Risks**:
  - CLI help says `prepare`, code expects `process` (operator error risk).
  - `do_restore()` assumes manifest keys/files exist; limited validation/error handling.
  - `os.chmod()` clears all write bits for owner/group/other; may be broader than intended in edge cases.
- **Study notes**: Align verb naming (`prepare` vs `process`), add manifest schema checks, and add dry-run/report mode for CI diagnostics.

### `sources/gaming/proton/toolmanifest_arm64.vdf`
- **Purpose**: Steam tool manifest for ARM64 Proton compatibility manager tool entry.
- **Important symbols/configuration**:
  - `version "2"`, `commandline "/proton %verb%"`.
  - `require_tool_appid "4185400"` (ARM64-specific tool package).
  - `use_sessions "1"`, `compatmanager_layer_name "proton"`.
- **Dependencies**: Steam client/tooling resolves required app ID and launches `/proton`.
- **Integration role**: Wires Steam compatibility layer selection to the ARM64 Proton tool package.
- **Risks**: Wrong appid or commandline breaks tool resolution/launch.
- **Study notes**: Validate appid mapping against Steam depots and ensure parity with x86_64 behavior except architecture-specific IDs.

### `sources/gaming/proton/toolmanifest_x86_64.vdf`
- **Purpose**: Steam tool manifest for x86_64 Proton compatibility manager tool entry.
- **Important symbols/configuration**:
  - Same schema/flags as ARM64.
  - `require_tool_appid "4183110"` (x86_64 tool package).
- **Dependencies**: Steam compatibility manager and corresponding x86_64 tool depot.
- **Integration role**: Default Proton tool entry for x86_64 hosts.
- **Risks**: Architecture/appid mismatch across manifests can route users to wrong runtime.
- **Study notes**: Keep field parity with ARM64 manifest; only appid should normally differ.

### `sources/gaming/proton/user_settings.sample.py`
- **Purpose**: User-level sample config for global Proton env-var overrides (`user_settings.py` when enabled).
- **Important symbols/configuration**:
  - `user_settings` dict of env vars (logging/debug toggles).
  - Key toggles: `PROTON_LOG`, `DXVK_LOG_LEVEL`, `DXVK_NVAPI_LOG_LEVEL`, `VKD3D_DEBUG`, `VKD3D_SHADER_DEBUG`, `GST_DEBUG_NO_COLOR`.
  - Optional compatibility switches: `PROTON_USE_WINED3D`, `PROTON_NO_D3D11`, `PROTON_NO_ESYNC`, `PROTON_NO_FSYNC`.
- **Dependencies**: Proton launcher reads this file and exports variables consumed by Wine/DXVK/VKD3D/GStreamer/Mono/Xalia components.
- **Integration role**: Troubleshooting and compatibility override surface without editing core Proton scripts.
- **Risks**:
  - Verbose logging can hurt performance and leak app/runtime details.
  - Global scope affects all games on that Proton version, causing unintended regressions.
- **Study notes**: Treat as debug profile; prefer per-game overrides when isolating issues.

### `sources/gaming/proton/xalia-fixups.gudl`
- **Purpose**: Placeholder note indicating Proton-specific fixups to Xalia `main.gudl` should be tracked here.
- **Important symbols/configuration**: No active rules; only comment text.
- **Dependencies**: Conceptual dependency on Xalia GUDL sources and Proton patch workflow.
- **Integration role**: Documentation anchor for accessibility/UI fixup diffs rather than executable config (as currently provided).
- **Risks**: Empty placeholder can drift from real fixups; maintainers may assume coverage that does not exist.
- **Study notes**: Populate with concrete patch directives or link to authoritative diff source to keep Proton/Xalia integration auditable.

