# Research: sources/gaming/wine/dlls/resutils/resutils.spec

Source group: `group-019373-0775439b842b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/resutils/Makefile.in`

- **Purpose**
  - Declares build metadata for Wine’s `resutils` module, producing `resutils.dll` and its import library.

- **Important symbols / configuration**
  - `MODULE = resutils.dll`: target DLL name.
  - `IMPORTLIB = resutils`: generates an import library for link-time symbol resolution by other modules.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: requests Wine loader/build behavior that prefers a native Windows DLL when available.

- **Dependencies**
  - No explicit source/object dependencies are listed in this snippet.
  - Implicit dependency on Wine’s build system (`Makefile.in` conventions and `-Wb` flag handling).

- **Integration role**
  - Registers `resutils` as a loadable Wine DLL component and exposes an import-lib surface for callers.
  - Works together with `resutils.spec` to define export availability/shape.

- **Risks / gaps**
  - `--prefer-native` can shift runtime behavior depending on whether a native `resutils.dll` exists, increasing environment-dependent outcomes.
  - Minimal file content means actual implementation linkage is defined elsewhere; this file alone does not guarantee functional exports.

- **Study notes**
  - Verify how Wine resolves `--prefer-native` precedence in mixed builtin/native setups.
  - Cross-check generated exports against `resutils.spec` to confirm ABI expectations.

---

### FILE: `sources/gaming/wine/dlls/resutils/resutils.spec`

- **Purpose**
  - Defines the exported API surface for `resutils.dll`; every listed export is currently marked as a `stub`.

- **Important symbols / configuration**
  - All entries use `@ stub <FunctionName>`, including:
    - Cluster worker lifecycle: `ClusWorkerCreate`, `ClusWorkerStart`, `ClusWorkerTerminate`, `ClusWorkerCheckTerminate`.
    - Property enumeration/get/set/verify families: `ResUtilEnum*`, `ResUtilGet*`, `ResUtilSet*`, `ResUtilVerify*`.
    - Resource/service helpers: `ResUtilStartResourceService`, `ResUtilStopResourceService`, `ResUtilVerifyService`, etc.
  - The ordinal placeholder `@` indicates exported functions with auto-assigned ordinals per Wine spec conventions.

- **Dependencies**
  - No direct code dependencies shown here; spec file depends on matching implementation symbols in C/ASM if/when implemented.
  - Consumer dependencies: any module importing these functions can link, but runtime behavior is stubbed.

- **Integration role**
  - Provides ABI compatibility scaffolding for Windows `resutils` API so dependent software can resolve symbols.
  - Likely used to satisfy load/link requirements even before full functionality exists.

- **Risks / gaps**
  - High functional risk: all APIs are stubs, so real cluster/resource-management behavior is absent.
  - Callers may succeed at load-time but fail or degrade at runtime when invoking these functions.
  - Large API surface means broad compatibility claims with minimal implementation.

- **Study notes**
  - Prioritize identifying which exported functions are called by target apps to guide implementation order.
  - Compare against native `resutils.dll` behavior/docs to define expected return codes and side effects for each stubbed family.

