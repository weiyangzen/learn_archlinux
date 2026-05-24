# Research: sources/gaming/wine/dlls/msvcr90/msvcr90.manifest

Source group: `group-019173-48b198339db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcr90/Makefile.in`

**Purpose**  
Build recipe for Wine’s `msvcr90.dll` (VC++ 2008 CRT runtime).

**Important symbols/configuration**  
- `MODULE = msvcr90.dll`, `IMPORTLIB = msvcr90` define output DLL/import lib identity.
- `EXTRADEFS = -D_CRTIMP=` neutralizes CRT import decoration during this build.
- `IMPORTS = $(MUSL_PE_LIBS) ntdll`; `DELAYIMPORTS = advapi32 user32`.
- `PARENTSRC = ../msvcrt` indicates shared source ancestry with base `msvcrt`.
- `SOURCES` mixes CRT domains: startup (`crt_*main.c`), exception handling (`except_*` per arch), stdio/file/process/thread/locale/math/string/mbcs/wcs, plus resource script `msvcr90.rc`.

**Dependencies**  
- Wine build system make macros.
- Runtime linkage to `ntdll`, delayed `advapi32`/`user32`, and MUSL PE support libs.
- Shared code expectations from `../msvcrt`.

**Integration role**  
Defines the concrete compilation unit set and link surface for VC90-compatible CRT behavior inside Wine.

**Risks**  
- Export/ABI mismatch if `SOURCES` implementations drift from `msvcr90.spec`.
- Arch-specific EH files (`except_arm*`, `except_i386`, `except_x86_64`) must stay behaviorally aligned.
- Delay-load dependencies can hide runtime failures until specific code paths execute.

**Study notes**  
- Cross-check this source list against `msvcr90.spec` high-risk areas (EH, RTTI, locale, stdio).
- Verify how much behavior is inherited vs overridden from `../msvcrt`.

---

## FILE: `sources/gaming/wine/dlls/msvcr90/msvcr90.manifest`

**Purpose**  
Side-by-side assembly manifest describing VC90 CRT assembly identity and member DLLs.

**Important symbols/configuration**  
- `assemblyIdentity`: `name="Microsoft.VC90.CRT"`, `version="9.0.30729.6161"`, `publicKeyToken="1fc8b3b9a1e18e3b"`.
- `file` entries: `msvcr90.dll`, `msvcp90.dll`, `msvcm90.dll`.
- `processorArchitecture=""` (empty string in this manifest text).

**Dependencies**  
- Windows/Wine activation context loader behavior for SxS manifests.
- Co-deployment expectations with `msvcp90` and `msvcm90`.

**Integration role**  
Declares the CRT assembly identity apps may bind to; ties C runtime and C++ runtime/helper DLLs into one VC90 assembly unit.

**Risks**  
- Identity/version/token mismatches can break activation or app probing assumptions.
- Empty `processorArchitecture` may rely on loader tolerance; portability/compat assumptions should be validated.

**Study notes**  
- Confirm whether Wine intentionally uses this exact version/token for compatibility targets.
- Validate interactions with embedded manifest resource in `msvcr90.rc`.

---

## FILE: `sources/gaming/wine/dlls/msvcr90/msvcr90.rc`

**Purpose**  
Resource script embedding the VC90 manifest into the DLL resources.

**Important symbols/configuration**  
- `WINE_MANIFEST 24 msvcr90.manifest`.
- `/* @makedep: msvcr90.manifest */` ties build dependency tracking to manifest changes.

**Dependencies**  
- Wine resource tooling/macros (`WINE_MANIFEST`).
- `msvcr90.manifest` content/version identity.

**Integration role**  
Ensures `msvcr90.dll` carries manifest metadata required for activation-context and compatibility behavior.

**Risks**  
- Resource ID/type mismatch or missing manifest causes subtle runtime binding issues.
- Manifest edits without rebuild dependency would be dangerous; `@makedep` mitigates this.

**Study notes**  
- Check resulting PE resources to verify manifest is present and correctly typed as RT_MANIFEST/id 24.

---

## FILE: `sources/gaming/wine/dlls/msvcr90/msvcr90.spec`

**Purpose**  
Master export definition for `msvcr90.dll`: symbol names, calling conventions, architecture gating, aliases/forwards, extern data exports, and stub markers.

**Important symbols/configuration**  
- Massive API surface spanning:
  - C runtime (`malloc/free`, stdio, string, time, locale, process/thread, filesystem, wchar/mbcs).
  - C++ runtime/ABI (`operator new/delete`, RTTI/type_info, `std::exception` family, EH handlers).
  - Internal CRT globals/pointers (`__argc`, `__argv`, `_environ`, `_timezone`, etc.).
- Spec directives heavily used:
  - `cdecl`, `stdcall`, `thiscall`, `varargs`, `extern`, `stub`, `-arch=...`, `-ret64`, `-norelay`, `-private`.
- Many aliases/forwards to shared implementations (e.g., `kernel32.GetCurrentThreadId`, `MSVCRT_*`, `_snwprintf` mapping).
- Numerous decorated C++ names with per-arch signatures to preserve ABI compatibility.

**Dependencies**  
- Implementations in listed source files (and shared `msvcrt` code).
- Other DLL entry points (`kernel32`, and symbols exposed via MSVCRT-prefixed internals).
- Architecture-specific exception/runtime plumbing.

**Integration role**  
Defines the contract Wine presents to binaries expecting Microsoft VC++ 2008 CRT, including exact export names and calling conventions.

**Risks**  
- `stub` exports indicate intentionally unimplemented behavior; app compatibility risk on call paths hitting them.
- Decorated C++ symbol ABI is brittle; minor signature/calling-convention mistakes can cause crashes.
- Arch-conditional exports can create uneven behavior across i386/x86_64/arm/arm64.
- Forwarded/internal-global exports can diverge from native semantics even when symbols resolve.

**Study notes**  
- Prioritize auditing high-impact `stub` entries used by modern apps (`_set_*`, validation, secure CRT variants, mbcs edge APIs).
- Compare export presence/signatures against native `msvcr90.dll` for ABI parity.
- Test EH/RTTI flows and locale/mbcs behavior across architectures, not only symbol resolution.

