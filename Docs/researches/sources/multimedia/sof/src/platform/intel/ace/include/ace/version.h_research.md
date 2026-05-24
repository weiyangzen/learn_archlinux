# Research: sources/multimedia/sof/src/platform/intel/ace/include/ace/version.h

Source group: `group-026005-69b257c24d5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/intel/ace/include/ace/version.h`

**Purpose**
- Centralizes Intel ACE hardware-generation version constants and selects one active build-time ACE version from Kconfig-style `CONFIG_ACE_VERSION_*` defines.
- Exposes the selected value as both `ACE_VERSION` and `HW_CFG_VERSION`.

**Important symbols / configuration**
- Version constants:
  - `ACE_VERSION_1_5 = 0x10500` (`/* MTL */`)
  - `ACE_VERSION_2_0 = 0x20000` (`/* LNL */`)
  - `ACE_VERSION_3_0 = 0x30000` (`/* PTL */`)
  - `ACE_VERSION_4_0 = 0x40000` (`/* NVL */`)
- Selection logic:
  - `#if defined(CONFIG_ACE_VERSION_1_5)` ... `#elif ...` picks exactly one `ACE_VERSION`.
- Alias:
  - `#define HW_CFG_VERSION ACE_VERSION`

**Dependencies**
- Relies on external build configuration defining one of:
  - `CONFIG_ACE_VERSION_1_5`, `CONFIG_ACE_VERSION_2_0`, `CONFIG_ACE_VERSION_3_0`, `CONFIG_ACE_VERSION_4_0`.
- No includes; pure preprocessor header.

**Integration role**
- Acts as a foundational platform/version contract header used by ACE platform code that needs a single numeric hardware config version.
- `HW_CFG_VERSION` suggests downstream generic hardware-config code consumes this alias rather than `ACE_VERSION` directly.

**Risks / edge cases**
- If no `CONFIG_ACE_VERSION_*` is defined, `ACE_VERSION` (and thus `HW_CFG_VERSION`) remain undefined, causing compile failures or subtle preprocessor-path issues downstream.
- If multiple `CONFIG_ACE_VERSION_*` are accidentally defined, first-match `#if/#elif` silently wins; this can mask misconfiguration.
- Numeric encoding scheme is implicit; no helper macros/documentation here to parse major/minor components.

**Study notes**
- Verify where `HW_CFG_VERSION` is consumed to understand expected numeric semantics.
- Check Kconfig/defconfig sources to confirm mutual exclusivity of `CONFIG_ACE_VERSION_*`.
- Confirm whether comments (`MTL/LNL/PTL/NVL`) align with platform codepaths and release branches.

