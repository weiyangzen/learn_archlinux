# Research: sources/multimedia/sof/src/drivers/amd/CMakeLists.txt

Source group: `group-025833-d70b870b0b3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/drivers/amd/CMakeLists.txt`

**Purpose**
- Selects which AMD driver subdirectories are compiled into SOF firmware based on platform config flags.

**Important symbols / configuration**
- Always includes: `common`
- Conditional platform includes:
  - `CONFIG_RENOIR` -> `renoir`
  - `CONFIG_REMBRANDT` or `CONFIG_ACP_6_3` or `CONFIG_ACP_7_0` -> `rembrandt`
  - `CONFIG_VANGOGH` -> `vangogh`
- Uses `if/elseif` chain, so only one platform-specific directory is selected.

**Dependencies**
- Relies on CMake config symbols (`CONFIG_*`) being defined from the Kconfig/build configuration pipeline.
- Assumes corresponding subdirectories exist and contain valid `CMakeLists.txt`.

**Integration role**
- Acts as AMD-driver build router between shared code (`common`) and SoC-family-specific implementations.
- Enforces mutually exclusive platform selection at build graph level.

**Risks**
- If multiple platform symbols are enabled, `elseif` priority decides selection silently (may mask misconfiguration).
- Missing/new platform symbols require explicit updates here or platform code won’t build.
- Tight coupling between Kconfig symbol naming and CMake condition names.

**Study notes**
- Trace where `CONFIG_RENOIR`, `CONFIG_REMBRANDT`, `CONFIG_ACP_6_3`, `CONFIG_ACP_7_0`, `CONFIG_VANGOGH` are defined to confirm intended exclusivity.
- Verify whether platform overlap is prevented earlier (Kconfig constraints) or only implicitly by this file.

---

### `sources/multimedia/sof/src/drivers/amd/Kconfig`

**Purpose**
- Defines AMD-specific Kconfig option controlling binary firmware artifact inclusion needs.

**Important symbols / configuration**
- `config AMD_BINARY_BUILD`
  - Type: `bool`
  - Default: `n`
  - Help text: enable when platform needs firmware binaries.

**Dependencies**
- No explicit `depends on`/`select` here; dependency semantics likely handled by higher-level Kconfig menus or build scripts.

**Integration role**
- Provides a feature gate for AMD binary-build behavior that other Kconfig entries/Make/CMake logic can key off.
- Serves as policy knob separating source-only vs binary-required platform builds.

**Risks**
- Because default is `n`, required binary paths may be omitted unless explicitly enabled by platform configs.
- Lack of local constraints can allow inconsistent states if not guarded elsewhere.
- Minimal help text may be insufficient for distinguishing which AMD platforms require it.

**Study notes**
- Locate all references to `AMD_BINARY_BUILD` to map actual effect surface (packaging, signing, firmware blob inclusion, etc.).
- Check board/platform defconfigs to see whether this symbol is auto-enabled where mandatory.

