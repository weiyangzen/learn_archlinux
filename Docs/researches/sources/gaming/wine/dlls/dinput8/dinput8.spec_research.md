# Research: sources/gaming/wine/dlls/dinput8/dinput8.spec

Source group: `group-018745-e5d51abd73a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dinput8/Makefile.in`

**Purpose**
Build manifest for Wine’s `dinput8.dll` module (DirectInput 8 implementation), defining compilation units, linked imports, and build metadata.

**Important symbols / configuration**
- `MODULE = dinput8.dll`: output binary name.
- `IMPORTLIB = dinput8`: import library name.
- `IMPORTS = dinput8 cfgmgr32 dxguid uuid comctl32 ole32 user32 advapi32 hid`: DLL dependencies resolved at link/runtime.
- `EXTRADEFS = -DDIRECTINPUT_VERSION=0x0800`: compiles code against DirectInput 8 API version.
- `PARENTSRC = ../dinput`: indicates code sharing/inheritance from parent `dinput` source tree.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine DirectInput 8"`
  - `VER_PRODUCTVERSION = 5,1,2600,881`
- `SOURCES` includes core input handling units (`device.c`, `dinput.c`, `dinput_main.c`) plus device-specific paths (`keyboard.c`, `mouse.c`, `joystick_hid.c`) and COM/RC assets (`dinput8.idl`, `dinput.rc`).

**Dependencies**
- COM/runtime: `ole32`, `uuid`.
- Device/input stack: `hid`, `cfgmgr32`.
- UI/system: `user32`, `comctl32`, `advapi32`.
- GUID/constants: `dxguid`.
- Also imports `dinput8` (likely forwarding/reuse pattern in Wine build graph).

**Integration role**
Acts as the module-level contract tying COM declarations (`.idl`), exports (via spec), and implementation C files into a single DirectInput 8 DLL used by applications expecting Windows `dinput8`.

**Risks / watchpoints**
- Dependency drift: removing/changing an import can silently break runtime COM/device paths.
- `DIRECTINPUT_VERSION` mismatch would alter exposed behavior/struct layouts.
- `PARENTSRC` coupling may hide cross-directory assumptions during refactors.

**Study notes**
- Map each `SOURCES` file to corresponding DirectInput object/interface responsibilities.
- Check how `PARENTSRC` is consumed by Wine build scripts for shared code inclusion.
- Verify whether imported `dinput8` indicates self-import indirection or split implementation details.

---

## `sources/gaming/wine/dlls/dinput8/dinput8.idl`

**Purpose**
IDL registration definition for COM classes exposed by `dinput8`: DirectInput8 and DirectInputDevice8 class identities and threading model metadata.

**Important symbols / configuration**
- `#pragma makedep register`: build-time registration dependency hook.
- `coclass DirectInput8`
  - UUID: `25e609e4-b259-11cf-bfc7-444553540000`
  - Interface: `IDirectInput8`
  - `threading(both)`
- `coclass DirectInputDevice`
  - UUID: `25e609e5-b259-11cf-bfc7-444553540000`
  - Interface: `IDirectInputDevice8`
  - `threading(both)`

**Dependencies**
- Requires interface definitions for `IDirectInput8` / `IDirectInputDevice8` from included/related DirectInput headers/IDLs (not shown here).
- Consumed by COM class factory paths (`DllGetClassObject`, registration functions).

**Integration role**
Defines canonical CLSIDs and class/interface binding used by COM activation and registration for DirectInput 8 objects; this is the identity layer that must match Windows expectations.

**Risks / watchpoints**
- CLSID/interface mismatch breaks COM activation compatibility.
- Threading model changes (`both`) can affect apartment behavior and reentrancy assumptions.
- Minimal IDL here means correctness depends heavily on external interface definitions.

**Study notes**
- Trace generated proxy/type info outputs from this IDL in Wine build.
- Cross-check CLSIDs against Microsoft DirectInput 8 canonical values for compatibility assurance.

---

## `sources/gaming/wine/dlls/dinput8/dinput8.spec`

**Purpose**
Wine spec export table for `dinput8.dll`, declaring callable entry points and visibility (public vs private).

**Important symbols / configuration**
- Public export:
  - `DirectInput8Create(long long ptr ptr ptr)` via `stdcall`.
- Private COM server exports:
  - `DllCanUnloadNow`
  - `DllGetClassObject`
  - `DllRegisterServer`
  - `DllUnregisterServer`
  (all marked `-private`).

**Dependencies**
- `DirectInput8Create` ties into module implementation (`dinput_main.c`/related).
- COM private exports depend on class factory/registration logic and IDL-defined coclasses.

**Integration role**
Defines ABI surface Wine exposes to applications/loader. `DirectInput8Create` is the primary entry used by games/apps; COM exports support internal registration/class factory mechanisms.

**Risks / watchpoints**
- Signature mismatch in `.spec` vs C implementation causes stack/call corruption.
- Incorrect private/public marking could expose unintended API surface or break expected loader behavior.
- Calling convention (`stdcall`) must remain exact for Windows compatibility.

**Study notes**
- Confirm argument mapping of `DirectInput8Create` against Windows SDK prototype.
- Correlate `DllGetClassObject` supported CLSIDs with `dinput8.idl` coclasses.

