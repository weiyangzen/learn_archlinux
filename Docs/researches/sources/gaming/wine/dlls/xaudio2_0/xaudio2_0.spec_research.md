# Research: sources/gaming/wine/dlls/xaudio2_0/xaudio2_0.spec

Source group: `group-019881-5dca1e97cca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/xaudio2_0/Makefile.in`

**Purpose**
Build recipe for Wine’s `xaudio2_0.dll` shim layer, wiring version-specific settings (`XAUDIO2_VER=0`) to shared XAudio implementation code.

**Important symbols / configuration**
- `EXTRADEFS = -DXAUDIO2_VER=0`: compile-time version selector; likely gates behavior/API quirks for XAudio2.0.
- `MODULE = xaudio2_0.dll`: target PE DLL name.
- `PARENTSRC = ../xaudio2_7`: indicates code reuse from the `xaudio2_7` directory rather than a fully independent implementation.
- `SOURCES`: local files include COM/registration and helper pieces:
  - `xapo.c`
  - `xaudio_allocator.c`
  - `xaudio_classes.idl`
  - `xaudio_dll.c`
  - `xaudio_register.idl`

**Dependencies**
- `IMPORTS = $(FAUDIO_PE_LIBS) advapi32 ole32 user32 uuid`
  - `FAUDIO_PE_LIBS` + `EXTRAINCL = $(FAUDIO_PE_CFLAGS)` tie this DLL to FAudio-backed implementation.
  - `ole32`/`uuid` strongly suggest COM class/object activation paths.
  - `advapi32` likely for registry interaction during registration.
  - `user32` may support message/thread/window interactions used by audio runtime pieces.

**Integration role**
Acts as a versioned frontend DLL in Wine’s XAudio family, reusing common implementation while exposing `xaudio2_0`-specific binary identity and compile-time behavior.

**Risks**
- Version macro misuse (`XAUDIO2_VER`) can silently create ABI/behavior drift versus native XAudio2.0 expectations.
- Shared-parent (`xaudio2_7`) coupling can introduce regressions when common code changes for other XAudio versions.
- FAudio import/CFLAGS mismatch could break build or runtime linkage in PE builds.

**Study notes**
- Next files to inspect for actual behavior split: `../xaudio2_7/*` with `#if XAUDIO2_VER` conditionals.
- Compare with sibling version directories (`xaudio2_1`, `xaudio2_7`, etc.) to map what is truly version-specific vs shared glue.

---

### `sources/gaming/wine/dlls/xaudio2_0/xaudio2_0.spec`

**Purpose**
Wine spec file defining exported entry points for `xaudio2_0.dll`.

**Important symbols / configuration**
- Exports only COM/registration-style DLL functions:
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
- All marked `-private`, meaning internal/private export handling in Wine’s build/export model (not presented as broad public API surface in this spec file).

**Dependencies**
- Function set aligns with COM server lifecycle; depends on class factory and registration logic implemented in paired C/IDL sources from this module.

**Integration role**
Defines the binary contract for loader/COM activation and registration tasks of `xaudio2_0.dll`; this is the minimal external interface visible here.

**Risks**
- If native consumers expect additional exports from historical/native DLLs, this minimal set may cause compatibility edge cases.
- Signature or calling-convention mismatches here would cause hard runtime failures (class activation/registration breakage).

**Study notes**
- Verify mapping from these spec exports to implementations in `xaudio_dll.c` and generated registration code from `xaudio_register.idl`.
- Cross-check with other Wine XAudio spec files to confirm whether export surface parity is intentionally limited for this version.

