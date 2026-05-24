# Research: sources/gaming/wine/dlls/xinput1_4/xinput1_4.spec

Source group: `group-019897-ca8d078008c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xinput1_4/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `xinput1_4.dll` module and ties it to shared XInput implementation code.

**Important symbols / configuration**
- `MODULE = xinput1_4.dll`: output DLL identity.
- `IMPORTS = hid setupapi advapi32 user32`: linked Win32/Wine dependency DLLs.
- `PARENTSRC = ../xinput1_3`: reuses source/layout from the `xinput1_3` directory.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine Common Controller API"`
  - `VER_PRODUCTVERSION = 6,3,9600,16384`
- `SOURCES = main.c`: local compilation unit list (single file).

**Dependencies**
- HID + SetupAPI suggest device enumeration/input plumbing.
- `advapi32`/`user32` indicate registry/system + user/session interaction dependencies.
- Build-time structural dependency on sibling `xinput1_3` source tree via `PARENTSRC`.

**Integration role**
- Acts as the module-level build wrapper so Wine can provide an `xinput1_4`-named DLL while sharing implementation with another XInput version lineage (`xinput1_3`).

**Risks**
- `PARENTSRC` coupling can hide version-specific behavior differences if not carefully overridden.
- ABI expectations are strict for XInput DLL names/exports; mismatched build settings can cause app compatibility regressions.
- Limited local `SOURCES` may make behavior tracing non-obvious (logic likely inherited/indirect).

**Study notes**
- Next useful cross-checks: compare this file with `xinput1_3/Makefile.in` and inspect `main.c` for version-specific wrappers vs passthrough behavior.
- Validate how version resource values map to expected Windows/XInput product identity in app checks.

---

### FILE: `sources/gaming/wine/dlls/xinput1_4/xinput1_4.spec`

**Purpose**
- Declares the exported ABI surface of `xinput1_4.dll` (ordinals, calling convention, visibility, stubs).

**Important symbols / configuration**
- Entry points include core XInput APIs:
  - `XInputGetState`, `XInputSetState`, `XInputGetCapabilities`, `XInputEnable`
  - `XInputGetBatteryInformation`, `XInputGetKeystroke`
- Extended/nonstandard ordinals:
  - `100 XInputGetStateEx`
  - `108 XInputGetCapabilitiesEx`
- `1 stdcall -private DllMain(...)`: private export marker for loader entry.
- `10 stub XInputGetAudioDeviceIds(...)`: declared but intentionally unimplemented stub.

**Dependencies**
- Runtime behavior depends on implementations in linked C sources and imported DLLs from build config.
- ABI contract depends on exact ordinal + signature mapping in this spec.

**Integration role**
- This file is the ABI contract consumed by Wine’s build system to generate exports compatible with Windows expectations for `xinput1_4`.
- Connects app-facing function names/ordinals to Wine internal implementations.

**Risks**
- Any ordinal/signature mismatch can break games relying on ordinal imports.
- Stubbed `XInputGetAudioDeviceIds` may cause feature gaps for titles expecting audio endpoint integration.
- Presence of Ex functions at high ordinals implies compatibility nuance; incorrect behavior here can impact game-specific controller paths.

**Study notes**
- Verify implementation coverage of each non-stub export in corresponding C sources.
- Compare with native Windows `xinput1_4` export set and Wine’s `xinput1_3` spec to identify intentional deviations.
- Test matrix should include games using ordinal imports and APIs beyond basic `GetState/SetState`.

