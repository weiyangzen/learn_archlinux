# Research: sources/gaming/wine/dlls/mscorwks/mscorwks.spec

Source group: `group-019060-9273c9b9c2d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mscorwks/Makefile.in`

- **Purpose**: Declares a Wine DLL module named `mscorwks.dll`.
- **Important symbols/configuration**:
  - `MODULE = mscorwks.dll`
  - `EXTRADLLFLAGS = -Wb,--prefer-native`
- **Dependencies**:
  - Depends on Wine’s build/link pipeline (`Makefile.in` conventions, Wine build tools).
  - Runtime behavior is coupled to presence of a **native** `mscorwks` due to `--prefer-native`.
- **Integration role**:
  - Positions this DLL as a compatibility layer in Wine’s .NET stack, likely alongside `mscoree`.
- **Risks**:
  - Native preference can create environment-dependent behavior (works on systems with native .NET bits, fails differently without them).
  - No object/source list shown here, so behavior likely driven heavily by export spec and forwarding rather than local implementation.
- **Study notes**:
  - Cross-check with the corresponding `.spec` to see which exports are forwarded vs stubbed.
  - Verify runtime fallback behavior when native `mscorwks` is unavailable.

### FILE: `sources/gaming/wine/dlls/mscorwks/mscorwks.spec`

- **Purpose**: Defines the export table/ABI surface for `mscorwks.dll` in Wine.
- **Important symbols/configuration**:
  - Many `@ stdcall ... mscoree.<name>` entries are **forwarded exports** to `mscoree` (e.g., `_CorExeMain`, `_CorDllMain`, strong-name verification/token APIs, `ClrCreateManagedInstance`).
  - Large number of `@ stub` entries indicate declared but unimplemented APIs.
  - Uses typed signatures (`wstr`, `ptr`, `long`) to preserve calling convention/ABI compatibility.
- **Dependencies**:
  - Strong direct dependency on `mscoree` for forwarded functionality.
  - Implicit dependency on PE export/loader semantics and strict stdcall signature matching.
- **Integration role**:
  - Provides a compatibility façade for applications importing `mscorwks` symbols while routing core CLR entry points to `mscoree`.
  - Helps Wine satisfy import resolution for .NET-related binaries even when full CLR behavior is incomplete.
- **Risks**:
  - Stub-heavy surface means many code paths will still fail at runtime (`E_NOTIMPL`-style behavior).
  - ABI/signature drift risk if forwarded declarations do not exactly match `mscoree`.
  - Security/identity-related APIs (strong-name, manifest/cache helpers) being stubbed can break install/verification flows.
- **Study notes**:
  - Prioritize mapping which exported APIs are actually used by target games/apps.
  - Compare this spec against native `mscorwks` export sets to identify high-impact missing functions.
  - Trace forwarded entry points in `mscoree` to understand real execution paths.

