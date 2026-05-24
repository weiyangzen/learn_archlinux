# Research: sources/gaming/wine/dlls/xaudio2_7/xaudio_register.idl

Source group: `group-019888-4372493afb47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/Makefile.in`
- **Purpose:** Build recipe for Wine’s `xaudio2_7.dll` variant.
- **Important symbols/config:** `EXTRADEFS=-DXAUDIO2_VER=7` pins compile-time API behavior; `MODULE=xaudio2_7.dll`; `IMPORTS` includes `$(FAUDIO_PE_LIBS)` plus Win32 COM/system DLLs; `EXTRAINCL=$(FAUDIO_PE_CFLAGS)` injects FAudio headers/flags.
- **Dependencies:** FAudio/F3DAudio/FAPO ecosystem via imported libs and include flags; Wine build system.
- **Integration role:** Central wiring point selecting source set and version macro for shared multi-version code paths.
- **Risks:** Wrong `XAUDIO2_VER` or missing FAudio flags would silently compile incompatible ABI behavior.
- **Study notes:** Compare with sibling `xaudio2_*` module Makefiles to understand version-splitting strategy.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/x3daudio.c`
- **Purpose:** Thin bridge from Wine X3DAudio exports to F3DAudio implementation.
- **Important symbols/config:** `X3DAudioInitialize`, `LEGACY_X3DAudioInitialize`, `X3DAudioCalculate`; conditional calling conventions (`WINAPI` vs `CDECL`) and version macros (`XAUDIO2_VER`, `X3DAUDIO1_VER`).
- **Dependencies:** `x3daudio.h`, `F3DAudio.h`, Wine debug macros.
- **Integration role:** Provides binary-compatible entry points while delegating DSP math to FAudio-side library.
- **Risks:** ABI mismatch risk across legacy versions due to macro-controlled signatures; mostly passthrough with minimal validation.
- **Study notes:** Verify expected exports/calling conventions per target game/runtime version.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xapo.c`
- **Purpose:** Implements XAPO/XAPOFX COM wrappers and class factory around FAPO/FAPOFX objects.
- **Important symbols/config:** `XA2XAPOFXImpl`; `XAPOFX_Vtbl`, `XAPOFXParameters_Vtbl`; factory path `make_xapo_factory`; effect constructors (`reverb_create`, `volume_meter_create`); CLSID routing in `xapocf_CreateInstance`.
- **Dependencies:** `xaudio_private.h`, `xapofx.h`, `FAPO.h`, `FAPOFX.h`, `FAudioFX.h`, custom allocator hooks.
- **Integration role:** Converts COM-facing XAPO requests into FAudio effect instances and exposes them to XAudio2 voice/effect chain code.
- **Risks:** `XAPOFX_CalcInputFrames`/`CalcOutputFrames` return `0` (likely incomplete); `LockServer` stub; version-sensitive CLSID gating can reject expected effects if macros/config differ.
- **Study notes:** Trace lifecycle ownership between COM refcount and underlying `fapo->Release`; validate frame calc behavior expectations in callers.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xapofx.c`
- **Purpose:** Implements `CreateFX` API shim, normalizing XAPOFX CLSIDs and object creation flow.
- **Important symbols/config:** Two `CreateFX` signatures (for `XAUDIO2_VER>=8` vs `XAPOFX1_VER`); CLSID remap (`*_27` to canonical FX CLSIDs); optional init path via `IXAPO_Initialize`.
- **Dependencies:** `xaudio_private.h`, `xapofx.h`, COM (`CoCreateInstance`), local `make_xapo_factory`.
- **Integration role:** Entry point consumed by apps/libraries creating effects independent of full engine creation path.
- **Risks:** Fallback `CoCreateInstance` behavior depends on registration/environment; initdata only handled in `>=8` branch.
- **Study notes:** Check how Wine exports this symbol per target DLL and whether legacy branches are built from same source with different defines.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xaudio2_7.spec`
- **Purpose:** Declares exported COM server functions for this DLL.
- **Important symbols/config:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Implementations expected in compiled sources/common Wine infrastructure.
- **Integration role:** Defines loader-visible ABI surface for COM activation/registration.
- **Risks:** Only private exports listed; if expected non-private exports differ by version/build, runtime lookup failures can happen.
- **Study notes:** Cross-check with actual compiled symbols and neighboring xaudio modules’ `.spec` files.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xaudio_allocator.c`
- **Purpose:** Provides allocator callbacks bound to COM task memory APIs.
- **Important symbols/config:** `XAudio_Internal_Malloc/Free/Realloc` map directly to `CoTaskMemAlloc/Free/Realloc`.
- **Dependencies:** `ole2.h` COM memory allocator.
- **Integration role:** Passed into FAudio/FAPOFX constructors so allocation semantics align with COM expectations across boundaries.
- **Risks:** Assumes COM allocator availability and compatibility for all consuming components.
- **Study notes:** Confirm all FAudio object creation paths in module consistently use these allocators.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xaudio_classes.idl`
- **Purpose:** Header-generation glue IDL for XAudio/XAudioFX type definitions.
- **Important symbols/config:** `#pragma makedep header`; includes `xaudio2.idl`, `xaudio2fx.idl`.
- **Dependencies:** Wine IDL toolchain and upstream IDLs.
- **Integration role:** Produces `xaudio_classes.h` used by C sources to avoid directly including fixed-version generated headers.
- **Risks:** If included IDLs change incompatibly, shared sources may break across versioned builds.
- **Study notes:** Pair with `xaudio_private.h` comments about include-path/version pitfalls.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xaudio_dll.c`
- **Purpose:** Core XAudio2 engine, voice, callback, effect-chain, COM factory, and export implementation backed by FAudio.
- **Important symbols/config:**  
  - Core structs/use: `IXAudio2Impl`, `XA2VoiceImpl`.  
  - Wrapper layers: `wrap_xapo`, `wrap_effect_chain`, `wrap_voice_sends`.  
  - Voice vtables: source/submix/mastering `IXAudio2*VoiceVtbl`.  
  - Engine vtable: `XAudio2_Vtbl`; factory `XAudio2CF_*`; init `xaudio2_initialize`.  
  - Version-gated exports: `DllGetClassObject` (`<=7`) vs `XAudio2Create`/`XAudio2CreateWithVersionInfo` (`>=8`).  
  - x86 asm shim for callback register-corruption workaround.
- **Dependencies:** Windows COM/base APIs, Wine list/debug/asm helpers, FAudio API, XAPO wrappers from same module.
- **Integration role:** Main translation layer from Microsoft XAudio2 COM/API semantics to FAudio runtime behavior.
- **Risks:**  
  - Several stubs/partial behaviors (`LockServer` stubs; processor affinity warning-only).  
  - Complex lock/refcount flows in voice reuse paths can be fragile.  
  - `FAudio_CreateMasteringVoice*` return value not checked before marking `in_use`.  
  - Null-path handling differs by `XAUDIO2_VER`, potentially changing failure semantics.
- **Study notes:** Focus audit on voice lifecycle (`create_*voice`, `destroy_voice`, list reuse), error propagation consistency, and version-conditional ABI differences.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xaudio_private.h`
- **Purpose:** Internal shared declarations/types/macros for module sources.
- **Important symbols/config:** `COMPAT_E_*` macros for version-specific HRESULT compatibility; internal structs `XA2XAPOImpl`, `XA2XAPOFXImpl`, `XA2VoiceImpl`, `IXAudio2Impl`; extern declarations for cross-file helpers.
- **Dependencies:** `xaudio_classes.h`, `xapo.h`, `FAudio.h`, `FAPO.h`, Wine list/windef.
- **Integration role:** ABI/control center for internal object layout and shared function contracts.
- **Risks:** Struct layout changes are high-impact; comment highlights subtle include-order/version hazards for generated headers.
- **Study notes:** Keep this as primary map when navigating ownership and callback links across `xaudio_dll.c`, `xapo.c`, `xapofx.c`.

### FILE: `sources/gaming/wine/dlls/xaudio2_7/xaudio_register.idl`
- **Purpose:** Registration-focused IDL dependency unit.
- **Important symbols/config:** `#pragma makedep register`; includes `xaudio2.idl`, `xaudio2fx.idl`.
- **Dependencies:** Wine IDL/register generation pipeline.
- **Integration role:** Drives COM registration artifacts for exposed XAudio/XAPOFX classes/interfaces.
- **Risks:** Registration metadata drift if included IDLs or class IDs diverge from factory/runtime behavior.
- **Study notes:** Compare generated registry output with CLSIDs handled in `DllGetClassObject`/`make_xapo_factory` paths.

