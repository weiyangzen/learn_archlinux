# Research: sources/graphics/vulkan-validation-layers/layers/legacy/legacy_manual.cpp

Source group: `group-022045-1ed1db8a6a29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/legacy/legacy_manual.cpp`

### Purpose
Implements legacy-extension validation hooks for Vulkan `CreateInstance` and `CreateDevice`. It warns when enabled extensions are promoted/obsoleted/superseded or deprecated without replacement, based on API version and generated legacy metadata.

### Important symbols / configuration
- `kLegacyExtensionVUID = "WARNING-legacy-extension"`: warning identifier used for all findings in this file.
- `Instance::ValidateLegacyExtensions(...)`:
  - Pulls metadata via `GetExtensionData(extension)`.
  - Uses `Reason` (`Promoted`, `Obsoleted`, `Superseded`, `Empty`) to decide message text.
  - Warns if target core version is already covered by requested API version (`1.1`/`1.2`/`1.3`/`1.4` checks).
  - Warns for versionless deprecation cases (`target.version == Empty`), with/without replacement extension.
- `PreCallValidateCreateInstance(...)`:
  - Iterates `pCreateInfo->ppEnabledExtensionNames`.
  - Converts names via `GetExtension(...)`.
  - Uses app-specified `apiVersion` (fallback `VK_API_VERSION_1_0`).
- `PreCallValidateCreateDevice(...)`:
  - Fetches physical-device API version via `DispatchGetPhysicalDeviceProperties`.
  - Computes extension validation API as `min(instance_api_version, device_api_version)`.
  - If extension is an instance extension (`IsInstanceExtension`), forces instance API version.

### Dependencies
- Generated headers:
  - `generated/dispatch_functions.h` (dispatch wrappers, e.g., `DispatchGetPhysicalDeviceProperties`).
  - `generated/legacy.h` (legacy metadata/types: `GetExtensionData`, `Reason`, target info).
- Shared layer utilities/types:
  - `Location`, `ErrorObject`, `APIVersion`, `vvl::Extension`, `vvl::Version`, `LogWarning`, `String(...)`, `GetExtension(...)`, `IsInstanceExtension(...)`.

### Integration role
This file is a manual validation module in `legacy::Instance` that plugs into pre-call validation flow for instance/device creation. It contributes advisory compatibility/modernization warnings, not hard failures.

### Risks / limitations
- Version checks are explicitly hardcoded through Vulkan `1.4`; future core versions require code updates.
- Behavior is warning-only (`LogWarning`), so legacy usage is not blocked.
- Correctness depends on generated legacy tables (`GetExtensionData`) and extension-name mapping.
- Assumes valid create-info pointers from call path; no local null guarding beyond API-version fallback.

### Study notes
- Follow `generated/legacy.h` for exact metadata schema (`dep_info`, `target`, `Reason` semantics).
- Check where `kLegacyExtensionVUID` is classified/routed in reporting policy.
- Compare with non-legacy validation modules to see whether similar checks are duplicated or centralized.

