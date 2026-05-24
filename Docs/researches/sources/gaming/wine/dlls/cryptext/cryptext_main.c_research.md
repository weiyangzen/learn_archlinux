# Research: sources/gaming/wine/dlls/cryptext/cryptext_main.c

Source group: `group-018579-53dcf6d1b624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cryptext/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `cryptext.dll` module (Crypto Shell Extensions shim).

**Important symbols/configuration**
- `MODULE = cryptext.dll`: output DLL identity.
- `IMPORTS = crypt32 cryptui user32`: links against certificate parsing (`crypt32`), cert UI (`cryptui`), and window/message APIs (`user32`).
- `EXTRADLLFLAGS = -Wb,--prefer-native`: prefers native Windows implementation when available.
- `SOURCES = cryptext_main.c`: single C implementation unit.

**Dependencies**
- Build-time and runtime dependence on Wine/Windows crypto + UI stacks.
- No local helper sources beyond `cryptext_main.c`.

**Integration role**
- Registers/produces Wine’s `cryptext` export surface while encouraging fallback to native DLL behavior.

**Risks**
- `--prefer-native` can hide Wine-side incompleteness during testing.
- Single-source implementation means missing functionality is concentrated in one file.

**Study notes**
- Start here to understand intent: this DLL is intentionally thin and likely compatibility-oriented rather than fully reimplemented.

---

## `sources/gaming/wine/dlls/cryptext/cryptext.spec`

**Purpose**
- Declares exported entry points and calling conventions for `cryptext.dll`.

**Important symbols/configuration**
- Many exports are `@ stub` (unimplemented), including most `Add*` and `Open*` handlers.
- Implemented exports declared with `@ stdcall`:
  - `CryptExtAddPFX(str)`
  - `CryptExtAddPFXW(wstr)`
  - `CryptExtOpenCER(long ptr str long)`
  - `CryptExtOpenCERW(long ptr wstr long)`
- COM-style/private lifecycle exports:
  - `DllCanUnloadNow`, `DllRegisterServer`, `DllUnregisterServer` are marked `-private`.
  - `DllGetClassObject` is stubbed.

**Dependencies**
- ABI contract depends on correct stdcall signatures and A/W variants.

**Integration role**
- Acts as the authoritative ABI map between callers and `cryptext_main.c` implementations/stubs.

**Risks**
- Large stub surface can cause runtime `E_NOTIMPL` paths for expected shell-extension behavior.
- Signature mismatches here would break interop even if C code exists.

**Study notes**
- Cross-check this file first when tracing “missing function” behavior; it tells whether absence is by design (stub) vs implementation bug.

---

## `sources/gaming/wine/dlls/cryptext/cryptext_main.c`

**Purpose**
- Implements current `cryptext` behavior: minimal certificate open/view flow plus placeholder PFX handlers.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(cryptext)`: enables channelized TRACE/FIXME logging.
- `strdupAW`: ANSI→UTF-16 helper via `MultiByteToWideChar(CP_ACP, ...)`.
- Implemented functions:
  - `CryptExtAddPFX` / `CryptExtAddPFXW`: log `FIXME`, return `E_NOTIMPL`.
  - `CryptExtOpenCERW`: loads cert from file using `CryptQueryObject`, displays via `CryptUIDlgViewCertificateW`, frees context.
  - `CryptExtOpenCER`: ANSI wrapper calling `CryptExtOpenCERW`.
- Error path in `CryptExtOpenCERW`:
  - On invalid cert, shows `MessageBoxW("This is not a valid certificate", ...)`.
  - Returns `S_OK` intentionally (“according to the tests”).

**Dependencies**
- Win32/Wine APIs: `crypt32` (`CryptQueryObject`, `CertFreeCertificateContext`), `cryptui` (`CryptUIDlgViewCertificateW`), `user32` (`MessageBoxW`), NLS conversion.
- C runtime: `malloc`, `free`, `memset`.

**Integration role**
- Provides the concrete behavior behind non-stub `.spec` exports.
- Bridges A/W API variants and user-facing cert inspection UI.

**Risks**
- Functional gap: PFX import paths are unimplemented.
- `CryptExtOpenCERW` ignores `showcmd` and `hinst` parameters.
- UI error string is hardcoded (not resource-localized).
- Returns `S_OK` even on invalid certificate parse failure; callers cannot detect failure via HRESULT.

**Study notes**
- Key behavioral quirk is success-on-failure for invalid cert files; preserve this unless tests/spec change.
- If extending functionality, implement missing exports in `.spec` + corresponding C entry points together to keep ABI and behavior aligned.

