# Research: sources/gaming/wine/dlls/msxml6/msxml6.manifest

Source group: `group-019209-77392d948911`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msxml6/Makefile.in`
- **Purpose:** Build definition for `msxml6.dll` in Wine.
- **Important symbols/configuration:** `MODULE = msxml6.dll`; `IMPORTS = oleaut32 ole32 advapi32`; version metadata (`VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`, `VER_OLESELFREGISTER = 1`); `SOURCES` only includes `msxml6_tlb.idl` and `rsrc.rc`.
- **Dependencies:** COM/OLE and registry-facing Windows libs via imports; no C implementation file listed here.
- **Integration role:** Produces a mostly registration/metadata-oriented DLL shell, relying on typelib/resource inputs.
- **Risks:** Minimal source list suggests behavior is delegated elsewhere; version fields may need consistency checks against manifest/spec wiring.
- **Study notes:** Trace build macros for `VER_OLESELFREGISTER` and where registration entrypoints are implemented/resolved.

### `sources/gaming/wine/dlls/msxml6/msxml6.manifest`
- **Purpose:** Side-by-side assembly manifest embedded/shipped for `msxml6.dll`.
- **Important symbols/configuration:** `assemblyIdentity` with `name="Microsoft-Windows-MSXML60"`, `version="6.0.6000.16386"`, `publicKeyToken="31bf3856ad364e35"`, empty `processorArchitecture`.
- **Dependencies:** References local file `msxml6.dll`.
- **Integration role:** Provides Windows-compatible assembly identity for loader/activation/resource metadata behavior.
- **Risks:** Manifest version (`6.0.6000.16386`) differs from Makefile product version (`6,30,7601,24498`); empty architecture field could be sensitive for strict consumers.
- **Study notes:** Compare with other Wine XML DLL manifests to confirm intended identity/version strategy.

### `sources/gaming/wine/dlls/msxml6/msxml6.spec`
- **Purpose:** Export table definition for COM DLL entrypoints.
- **Important symbols/configuration:** Exports `DllCanUnloadNow`, `DllRegisterServer`, `DllUnregisterServer`; `DllGetClassObject` is forwarded to `msxml3.DllGetClassObject`.
- **Dependencies:** Runtime dependency on `msxml3` implementation for class factory resolution.
- **Integration role:** Exposes expected MSXML6 COM DLL interface while reusing msxml3 class-object logic.
- **Risks:** Forwarding can couple msxml6 behavior/compatibility to msxml3 internals; regressions in msxml3 may surface in msxml6 activation paths.
- **Study notes:** Verify where the non-forwarded entrypoints are implemented and whether registration maps CLSIDs to msxml3-backed classes.

### `sources/gaming/wine/dlls/msxml6/msxml6_tlb.idl`
- **Purpose:** Type library build input for MSXML6.
- **Important symbols/configuration:** `#pragma makedep regtypelib` indicates typelib dependency/registration generation; includes `msxml6.idl`.
- **Dependencies:** Relies on definitions in `msxml6.idl` (not shown here).
- **Integration role:** Ensures COM typelib artifacts are generated and available for registration/introspection.
- **Risks:** Any mismatch between `msxml6.idl` interfaces and forwarded runtime implementation can cause COM tooling/client confusion.
- **Study notes:** Inspect `msxml6.idl` for interface/CLSID coverage and versioning attributes.

### `sources/gaming/wine/dlls/msxml6/rsrc.rc`
- **Purpose:** Resource script embedding the DLL manifest.
- **Important symbols/configuration:** `/* @makedep: msxml6.manifest */` and `WINE_MANIFEST 24 msxml6.manifest` (resource ID 24, standard manifest resource slot).
- **Dependencies:** Depends on `msxml6.manifest` at build time.
- **Integration role:** Binds assembly metadata into the DLL resource section so loader/activation can discover it.
- **Risks:** If manifest content/version drifts from exported/runtime behavior, activation or compatibility edge cases may appear.
- **Study notes:** Confirm resource pipeline behavior for `WINE_MANIFEST` and whether external vs embedded manifest precedence matters for this module.

