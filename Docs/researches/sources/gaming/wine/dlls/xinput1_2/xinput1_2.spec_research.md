# Research: sources/gaming/wine/dlls/xinput1_2/xinput1_2.spec

Source group: `group-019894-8fe3f57874e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/xinput1_2/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `xinput1_2.dll`, a compatibility DLL for Microsoft XInput 1.2 API surface.

**Important symbols / configuration**
- `MODULE = xinput1_2.dll`: output binary name.
- `IMPORTS = hid setupapi advapi32 user32`: links against HID/device setup, registry/security, and user-session APIs.
- `PARENTSRC = ../xinput1_3`: reuses source tree from `xinput1_3` (key design choice; this DLL is likely a versioned wrapper variant).
- Version resources:
  - `VER_FILEDESCRIPTION_STR = "Wine Common Controller API"`
  - `VER_PRODUCTVERSION = 9,14,701,0000`
- `SOURCES = main.c`: only local compilation unit listed here.

**Dependencies**
- External Wine/Win32 import DLLs: `hid`, `setupapi`, `advapi32`, `user32`.
- Build-time coupling to sibling directory `../xinput1_3` via `PARENTSRC`.

**Integration role**
- Produces one of several XInput-version DLLs expected by games.
- Likely shares implementation logic with `xinput1_3` to provide consistent behavior across XInput version names.

**Risks**
- Tight coupling to `xinput1_3` can cause unintended behavior drift if version-specific differences are needed.
- Import list implies low-level device stack dependence; regressions in HID/setup handling can affect controller detection.
- Version metadata may matter for title-specific DLL/version checks.

**Study notes**
- Next step: inspect `main.c` (and parent source under `xinput1_3`) to confirm whether exports are true implementations, forwards, or stubs.
- Compare with other `xinput1_*` Makefiles for consistency in imports and parent-source strategy.

---

## `sources/gaming/wine/dlls/xinput1_2/xinput1_2.spec`

**Purpose**
- Declares the exported ABI for `xinput1_2.dll` using stdcall signatures.

**Important symbols / configuration**
- Exported functions:
  - `XInputEnable(long)`
  - `XInputGetCapabilities(long long ptr)`
  - `XInputGetDSoundAudioDeviceGuids(long ptr ptr)`
  - `XInputSetState(long ptr)`
  - `XInputGetState(long ptr)`
- `@` entries indicate ordinal-based export declarations in Wine spec format.

**Dependencies**
- Depends on implementation side matching these prototypes exactly (calling convention and parameter layout).
- Functional dependency on input/audio device plumbing behind XInput semantics.

**Integration role**
- Defines the contract games load dynamically (`LoadLibrary/GetProcAddress`) or by import table when expecting XInput 1.2.
- Ensures ABI parity with expected Windows-era XInput entry points.

**Risks**
- Signature mismatch (types/calling convention) would cause hard runtime breakage/crashes.
- Missing other-version functions is expected for strict 1.2 scope, but can still break nonconformant apps assuming newer exports.
- `XInputGetDSoundAudioDeviceGuids` may be edge-sensitive due to legacy DirectSound GUID mapping.

**Study notes**
- Validate each exported function is implemented and wired in `main.c`/parent source.
- Cross-check with `xinput1_3.spec` to identify intentional version deltas vs shared behavior.

