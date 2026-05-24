# Research: sources/gaming/wine/dlls/xinput1_1/xinput1_1.spec

Source group: `group-019893-e768db9639c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xinput1_1/Makefile.in`

**Purpose**
Build definition for Wine’s `xinput1_1.dll`, a Common Controller API DLL variant, with source sharing from `xinput1_3`.

**Important symbols / configuration**
- `MODULE = xinput1_1.dll`: output binary identity.
- `IMPORTS = hid setupapi advapi32 user32`: linked Win32 subsystem dependencies.
- `PARENTSRC = ../xinput1_3`: indicates code/build inheritance or shared source tree from the `xinput1_3` implementation.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine Common Controller API"`
  - `VER_PRODUCTVERSION = 9,12,589,0000`
- `SOURCES = main.c`: local compilation unit list.

**Dependencies**
- `hid`: HID device communication path.
- `setupapi`: device enumeration/configuration APIs.
- `advapi32`: registry/security/system service helpers.
- `user32`: user/input messaging integration.

**Integration role**
Acts as the build-layer adapter wiring `xinput1_1` to shared implementation patterns (via `PARENTSRC`) while exposing the expected DLL identity/versioning for applications that load this specific XInput version.

**Risks**
- ABI/version skew risk if `xinput1_1` behavior diverges from what shared `xinput1_3` code provides.
- Dependency coupling to HID/SetupAPI stack can affect controller detection across environments.
- Single listed source (`main.c`) suggests most behavior may be indirect/shared; tracing may require parent directory review.

**Study notes**
- Next verification point: inspect `../xinput1_3` for concrete logic paths inherited by this module.
- Confirm whether version metadata is purely informational or used by app compatibility checks.

---

### FILE: `sources/gaming/wine/dlls/xinput1_1/xinput1_1.spec`

**Purpose**
Exports the `xinput1_1` DLL API surface and calling conventions for Wine’s PE/Win32 interface layer.

**Important symbols / configuration**
Exports (`@ stdcall`):
- `XInputEnable(long)`
- `XInputGetCapabilities(long long ptr)`
- `XInputGetDSoundAudioDeviceGuids(long ptr ptr)`
- `XInputSetState(long ptr)`
- `XInputGetState(long ptr)`

This defines argument shapes at ABI level (`long`, `ptr`) and `stdcall` convention.

**Dependencies**
Indirectly tied to whichever implementation object files back these exports (likely `main.c` and/or parent-shared sources). Also operationally dependent on input/device subsystems from Makefile imports.

**Integration role**
This spec is the contract boundary: it maps external app calls to internal Wine entry points for XInput 1.1 compatibility.

**Risks**
- Export/signature mismatch risk versus native expectations (especially parameter widths/pointer handling).
- Missing exports relative to app expectations can cause runtime load failures.
- `stdcall` correctness is critical; calling convention drift would break stack discipline.

**Study notes**
- Cross-check these entries against implementation symbols in `main.c` and generated export table.
- Compare exported set with other Wine XInput versions to understand intended compatibility scope.

