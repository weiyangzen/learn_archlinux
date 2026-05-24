# Research: sources/gaming/wine/dlls/version/version.spec

Source group: `group-019593-0aa4f0518423`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/version/Makefile.in`
**Purpose**
Build metadata for Wine’s `version.dll` module.

**Important symbols/configuration**
- `MODULE = version.dll`: target DLL name.
- `IMPORTLIB = version`: import library name exposed to linkers.
- `IMPORTS = kernelbase`: links against `kernelbase` for delegated APIs.
- `VER_PRODUCTVERSION = 5,1,2600,2180`: embedded product version tuple.
- `SOURCES = version.c`: single implementation unit.

**Dependencies**
- Wine build system conventions (`Makefile.in` variables).
- Runtime dependency on `kernelbase` exports.

**Integration role**
- Declares that most VERSION APIs are either forwarded/imported and only local overrides in `version.c` are compiled into this DLL.

**Risks**
- Minimal here; correctness risk is mainly mismatch between declared imports/exports and `version.spec`.

**Study notes**
- Read together with `version.spec` to understand which entry points are implemented locally vs imported/forwarded.

---

### `sources/gaming/wine/dlls/version/version.c`
**Purpose**
Implements `VerInstallFileA/W` and helper logic for version-aware file installation/copy semantics in Wine’s `VERSION.DLL`.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(ver)`: debug channel tagging.
- `_fetch_versioninfo()`:
  - Allocates buffer, calls `GetFileVersionInfoA`, adjusts for required length.
  - Locates `VS_FIXEDFILEINFO` via hardcoded offsets (`0x14` / `0x28`) with Unicode-signature hack.
- `_error2vif()`: maps Win32 errors to `VIF_*` flags.
- `VerInstallFileA()`:
  - Opens source via `LZOpenFileA`, copies to temp via `LZCopy`.
  - Compares destination vs temp `VS_FIXEDFILEINFO` unless `VIFF_FORCEINSTALL`.
  - Sets `VIF_*` status bits (`MISMATCH`, `SRCOLD`, `DIFFTYPE`, `TEMPFILE`, etc.).
  - Replaces destination using `DeleteFileA` + `MoveFileA`.
- `VerInstallFileW()`:
  - Thin ANSI bridge via `WideCharToMultiByte`/`MultiByteToWideChar`.
  - Allocates converted buffers and delegates to `VerInstallFileA()`.

**Dependencies**
- Win32/Wine APIs: `GetFileVersionInfoA`, `VerQueryValueA`, `LZOpenFileA/LZCopy/LZClose`, file APIs, heap APIs, codepage conversion APIs.
- Headers: `winver.h`, `lzexpand.h`, `winerror.h`, etc.

**Integration role**
- Provides one of the few non-forwarded behaviors in this DLL: installer-style version conflict handling and status-bit reporting expected by legacy setup tooling.

**Risks**
- Fixed-size path buffers (`char[260]`) + `sprintf` can overflow with long paths.
- Hardcoded `VS_FIXEDFILEINFO` offsets are fragile.
- Multiple `FIXME` markers: no robust “file in use” checks; incomplete language-difference handling.
- `VerInstallFileW` uses `CP_ACP` conversion (lossy for non-ACP paths).
- `VIF_BUFFTOOSMALL` size handling in W path is marked “not correct”.
- Return-flag logic is bitmask-based; callers must handle mixed success/error states carefully.

**Study notes**
- Cross-check with Win32 `VerInstallFile` contract for edge-case parity.
- Good candidate for hardening around path handling, Unicode fidelity, and in-use file detection.

---

### `sources/gaming/wine/dlls/version/version.spec`
**Purpose**
Defines exported entry points and forwarding/import behavior for `version.dll`.

**Important symbols/configuration**
- `-import` entries for most VERSION APIs (`GetFileVersionInfo*`, `VerFindFile*`, `VerQueryValue*`): imported rather than implemented here.
- Local implementations exported:
  - `VerInstallFileA`
  - `VerInstallFileW`
- Forwarders:
  - `VerLanguageNameA -> kernel32.VerLanguageNameA`
  - `VerLanguageNameW -> kernel32.VerLanguageNameW`

**Dependencies**
- Export table contract consumed by Windows applications.
- `kernel32` and imported module(s) providing forwarded/imported implementations.

**Integration role**
- Central ABI map for this DLL: determines dispatch boundaries between local code (`version.c`) and external providers.

**Risks**
- Any signature/calling-convention mismatch in `.spec` can break app compatibility.
- Heavy import/forward strategy means behavior parity depends on upstream imported implementations.

**Study notes**
- Use this file first when tracing call ownership for any VERSION API in Wine.

