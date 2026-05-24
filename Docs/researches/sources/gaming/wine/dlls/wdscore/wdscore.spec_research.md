# Research: sources/gaming/wine/dlls/wdscore/wdscore.spec

Source group: `group-019614-e4a7ae4af139`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wdscore/Makefile.in`

**Purpose**
- Declares a Wine DLL module build target: `wdscore.dll`.
- Marks the DLL as native-preferred via extra build flags.

**Important symbols / configuration**
- `MODULE = wdscore.dll`: registers the output DLL name in Wine’s build system.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: asks Wine loader behavior to prefer a native Windows `wdscore.dll` when available, rather than Wine’s builtin one.

**Dependencies**
- Implicit dependency on Wine’s `makefiles`/`tools/winebuild` infrastructure (no direct library list in this file).
- Runtime dependency behavior is influenced by loader resolution order due to `--prefer-native`.

**Integration role**
- This is a minimal packaging/build descriptor for the `wdscore` DLL subtree.
- Works together with `wdscore.spec` to define exported entry points for the builtin placeholder DLL.

**Risks**
- Native-preferred policy can hide builtin behavior and make debugging inconsistent across systems with/without native DLLs.
- If no native DLL is present, calls may fall back to builtin exports that are currently stubs.

**Study notes**
- Compare with other Wine DLLs using `--prefer-native` to understand expected fallback patterns.
- Verify how this flag interacts with app-specific DLL override settings (`winecfg` / `WINEDLLOVERRIDES`).

---

## FILE: `sources/gaming/wine/dlls/wdscore/wdscore.spec`

**Purpose**
- Defines the export table for `wdscore.dll` in Wine.
- Almost all exports are declared as `stub`, indicating unimplemented placeholders.

**Important symbols / configuration**
- `@ stub WdsGetPointer` plus a long list of `Wds*` and task/logging helpers.
- Commented externs:
  - `#@ extern g_Kernel32`
  - `#@ extern g_bEnableDiagnosticMode`
  These suggest potential planned global imports/state, but they are inactive.
- Functional clusters visible from names:
  - Blackboard/state APIs: `WdsCreateBlackboard`, `WdsSetBlackboardValue`, `WdsEnum*BlackboardItem`, etc.
  - Collection/data APIs: `WdsAllocCollection`, `WdsPackCollection`, `WdsInitializeData*`.
  - Work queue/execution APIs: `WdsExecuteWorkQueue*`, `WdsLockExecutionGroup`, `WdsSetNextExecutionGroup`.
  - Logging/diagnostics: `WdsLog*`, `WdsSetupLog*`, `WdsEnableDiagnosticMode`.

**Dependencies**
- No concrete C implementation symbols are bound here (all stubs), so functional dependencies are intentionally absent at this stage.
- ABI dependency: consumers may import these exact names/ordinals; spec preserves load-time compatibility surface.

**Integration role**
- Provides a compatibility shell so binaries expecting `wdscore.dll` can resolve imports.
- Likely intended to prevent hard load failures while implementation is incomplete or deferred to native DLLs.

**Risks**
- Runtime breakage risk is high if applications actually execute these APIs: stub calls typically return failure or trigger `FIXME`/unimplemented behavior.
- Wide API surface of stubs may create false confidence: app starts, then fails deeper in workflow.
- Commented externs may indicate incomplete migration/design decisions.

**Study notes**
- Prioritize implementation by tracing which exports are called in real game/app workloads (`WINEDEBUG=+loaddll,+relay` or import analysis).
- Map this spec against Microsoft WDS documentation to identify minimum viable subset.
- Check for tests under Wine’s test suites covering `wdscore`; if absent, add smoke tests for load + key API failure semantics.

