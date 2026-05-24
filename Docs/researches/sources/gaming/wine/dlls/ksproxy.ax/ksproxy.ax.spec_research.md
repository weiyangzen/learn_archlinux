# Research: sources/gaming/wine/dlls/ksproxy.ax/ksproxy.ax.spec

Source group: `group-018976-e9fab6a9b300`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ksproxy.ax/Makefile.in`

- **Purpose**
  - Declares build metadata for Wine’s `ksproxy.ax` module (a DirectShow/Kernel Streaming proxy filter DLL-style binary with `.ax` extension).

- **Important symbols/configuration**
  - `MODULE = ksproxy.ax`: names the produced module/artifact.
  - `VER_PRODUCTVERSION = 5,3,0,900`: embeds product version metadata in module resources/version info.

- **Dependencies**
  - No explicit deps listed in this snippet; actual compile/link deps are likely inherited from Wine’s common `dlls` build system and nearby source files not shown.

- **Integration role**
  - Serves as the minimal build-system entrypoint so Wine can include `ksproxy.ax` in the overall build and package/install flow.

- **Risks / gaps**
  - Sparse file: no direct visibility into source list, imports, or conditional flags.
  - Version value may diverge from expected Windows component versions if not synchronized elsewhere.

- **Study notes**
  - Next step is to inspect adjacent Wine build includes/macros and any sibling source files to map actual object list and link targets.
  - Check whether version is referenced by tests/installer logic.

---

## FILE: `sources/gaming/wine/dlls/ksproxy.ax/ksproxy.ax.spec`

- **Purpose**
  - Defines the exported entry points for `ksproxy.ax` in Wine, including COM DLL lifecycle exports and several Kernel Streaming helper APIs.

- **Important symbols/configuration**
  - `DllCanUnloadNow` (`stdcall`, `-private`): COM unload check; private export.
  - `DllGetClassObject` (`stub`): class factory retrieval currently unimplemented.
  - `DllRegisterServer` / `DllUnregisterServer` (`stdcall`, `-private`): COM registration lifecycle hooks.
  - `KsGetMediaType`, `KsGetMediaTypeCount`, `KsGetMultiplePinFactoryItems`, `KsOpenDefaultDevice`, `KsResolveRequiredAttributes`, `KsSynchronousDeviceControl` (`stub`): declared but unimplemented KS helper surface.
  - `stub` indicates placeholder behavior (typically returns “not implemented” path in Wine).

- **Dependencies**
  - COM loader behavior depends on correct DLL exports (`Dll*` symbols).
  - KS-related consumers (media frameworks/apps) may call `Ks*` functions expecting Windows-compatible behavior.

- **Integration role**
  - Export contract layer between Wine runtime and applications expecting `ksproxy.ax`.
  - Enables module presence/compatibility signaling even when functionality is incomplete.

- **Risks / gaps**
  - Multiple critical `Ks*` APIs are stubs: likely functional limitations for apps needing kernel streaming/media pin negotiation.
  - `DllGetClassObject` as stub can block COM activation paths entirely for classes hosted by this module.
  - Private export flags may affect external visibility assumptions if tooling/tests expect public exports.

- **Study notes**
  - Correlate this `.spec` with implementation files to confirm actual return codes and trace logs for each stub.
  - Identify app regressions tied to `ksproxy.ax` by searching Wine bug reports/tests for these specific `Ks*` symbols.

