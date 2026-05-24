# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QEmbeddedComponentCreatorTsModule.ets

Source group: `group-014427-cf04b029d050`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/LocalStorageTsModule.ets](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/LocalStorageTsModule.ets)
- **Purpose**: Minimal factory bridge that exposes `LocalStorage` creation through a string-keyed interface map.
- **Important symbols/config**: `makeNewLocalStorage(initializingProperties?)`, `getLocalStorageTsInterface()`, exported key `'makeNewLocalStorage'`.
- **Dependencies**: Relies on runtime-available `LocalStorage` type; no explicit imports.
- **Integration role**: Designed for reflective/dynamic lookup (likely consumed by Qt bridge map assembly).
- **Risks**: Loose typing (`object`, `Record<string, object>`) reduces compile-time safety; key name changes would silently break downstream dynamic callers.
- **Study notes**: Confirm where `'makeNewLocalStorage'` is resolved/consumed and whether key constants exist to avoid drift.

### [sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/OhosExportModules.ts](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/OhosExportModules.ts)
- **Purpose**: Central registry that imports many HarmonyOS/Kit APIs and re-exports them in a string-to-module object map.
- **Important symbols/config**: `getOhosExportModules()`; map keys like `'@ohos.window'`, `'@kit.ArkWeb.webview'`, `'@ohos.abilityAccessCtrl.Permissions'`.
- **Dependencies**: Broad dependency surface across `@ohos.*` and `@kit.*` packages.
- **Integration role**: Acts as module injection table for Qt-side access to platform APIs without direct static imports in consumer code.
- **Risks**: Large static import set can increase startup/bundle cost; string-key contract is fragile; duplicate-source import pattern (`@ohos.abilityAccessCtrl` and `.Permissions`) may confuse ownership/versioning.
- **Study notes**: Trace call sites expecting specific keys; verify whether lazy loading is possible; validate compatibility with target HarmonyOS SDK versions.

### [sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QAbility.ets](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QAbility.ets)
- **Purpose**: Main `UIAbility` subclass that forwards lifecycle events to native Qt/Harmony bridge (`libqohos.so`).
- **Important symbols/config**: Class `QAbility`; lifecycle hooks `onCreate`, `onDestroy`, `onWindowStageCreate`, `onForeground`, etc.; `QAbilityStage.initQtAppContextIfNeeded(...)`; native bridge calls `qpa.handleAbility...`; logging via `LOG_DOMAIN`/`LOG_TAG`.
- **Dependencies**: `@ohos.app.ability.*`, `@ohos.window`, `@ohos.hilog`, local `QAbilityStage`, local constants, and native module `libqohos.so`.
- **Integration role**: Primary control handoff from HarmonyOS ability lifecycle into Qt platform abstraction (QPA).
- **Risks**: Heavy reliance on native handlers means runtime failures surface late; lifecycle ordering assumptions are implicit; `localStorage` field exists but is unused in shown code.
- **Study notes**: Inspect `libqohos.so` exported handler behavior and error handling paths; verify async terminate hooks (`onPrepareToTerminateAsync`) are supported across OS versions.

### [sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QEmbeddedComponentCreator.ets](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QEmbeddedComponentCreator.ets)
- **Purpose**: Encapsulates construction of an embedded ArkUI `Web` component with externally provided controller and event callbacks.
- **Important symbols/config**: `EmbeddedWebComponentAttributes` interface; `@Builder createWebComponent(...)`; `QEmbeddedComponentCreator.createEmbeddedWebComponent(...)`; `wrapBuilder`.
- **Dependencies**: `@kit.ArkUI` (`UIContext`, `ComponentContent`) and `@kit.ArkWeb` (`webview.WebviewController` and related event types).
- **Integration role**: Provides a reusable typed factory likely callable from Qt bridge code to host web content inside app-managed UI context.
- **Risks**: Callback contract is strict and all handlers are required; no default/fallback handlers; event type imports are implicit (assumed global typings).
- **Study notes**: Verify lifecycle/disposal behavior of returned `ComponentContent`; confirm null/error handling expectations for web events.

### [sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QEmbeddedComponentCreatorTsModule.ets](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QEmbeddedComponentCreatorTsModule.ets)
- **Purpose**: Thin TS-module wrapper exposing `QEmbeddedComponentCreator` constructor via interface map.
- **Important symbols/config**: `makeNewQEmbeddedComponentCreator()`, `getQEmbeddedComponentCreatorTsInterface()`, key `'makeNewQEmbeddedComponentCreator'`.
- **Dependencies**: Local class `QEmbeddedComponentCreator`.
- **Integration role**: Dynamic instantiation entry point for non-direct consumers (likely Qt/native bridge layer).
- **Risks**: Same string-key fragility and loose return typing (`Record<string, object>`) as other TS-module wrappers.
- **Study notes**: Check whether all creator methods needed by bridge are exposed or only constructor creation is required.

### [sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QtUtils.ets](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qability/QtUtils.ets)
- **Purpose**: Aggregates exported platform/module bridges into one map for Qt consumption.
- **Important symbols/config**: `QtUtils.getModulesMapForQt()`, additions under keys `'LocalStorage'` and `'QEmbeddedComponentCreator'`.
- **Dependencies**: `getOhosExportModules`, `getLocalStorageTsInterface`, `getQEmbeddedComponentCreatorTsInterface`.
- **Integration role**: Final composition point that merges OS API registry with custom helper modules.
- **Risks**: Mutates `modules` object in place; untyped object indexing may hide collisions/overwrites; no immutability/validation of final map.
- **Study notes**: Locate the consumer of `getModulesMapForQt()` to document required key schema and add potential schema checks/tests.

