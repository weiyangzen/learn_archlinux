# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/qt/oh-package.json5

Source group: `group-014429-db3af0ae4869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/qt/libqohos.d.ts`

### Purpose
Type declaration surface for the HarmonyOS-facing Qt bridge module (`libqohos.so`). It defines the expected lifecycle hooks and setup APIs that Qt integration code must provide/consume in a HarmonyOS `UIAbility`/`AbilityStage` app.

### Important symbols / configuration
- `QtChildProcessParams`
  - `modules: object`
  - Minimal contract for child-process bootstrap.
- `QtApplicationSetupParams`
  - Core bootstrap payload: `appContext`, `modules`, `appName`, optional `appArgs`, `abilityClassName`, plus `_unusedQChildProcess`.
- Exported lifecycle handlers:
  - Ability-level: `handleAbilityOnCreate`, `...OnDestroy`, `...OnForeground`, `...OnBackground`, `...OnContinue`, etc.
  - Stage-level: `handleAbilityStageOnCreate`, `...OnNewProcessRequest`, `...OnAcceptWant`, `...OnDestroy`.
- Bootstrap/runtime entry points:
  - `setupQtApplication(params)`
  - `runQtChildProcess(params)`

### Dependencies
Directly typed against HarmonyOS SDK modules:
- `@ohos.app.ability.AbilityConstant`
- `@ohos.app.ability.AbilityStage`
- `@ohos.app.ability.Want`
- `@ohos.window`
- `@ohos.app.ability.common`
- `@kit.AbilityKit` (`UIAbility`)

### Integration role
This file is the TypeScript contract between HarmonyOS Ability lifecycle and Qt platform startup/runtime behavior. App template code can import this module and get compile-time signatures for forwarding HarmonyOS callbacks into Qt.

### Risks
- Very loose typing (`object`, `Record<string, Object>`) reduces static safety and can hide shape mismatches.
- Mixed sync/async handler return types require careful caller handling to avoid lifecycle timing bugs.
- `_unusedQChildProcess` indicates compatibility baggage; future cleanup may break consumers relying on current param shape.

### Study notes
- Map each exported handler to the corresponding HarmonyOS lifecycle callback to verify coverage and ordering assumptions.
- Trace where `setupQtApplication` and `runQtChildProcess` are called in template runtime code to understand process model.
- Check whether stronger interfaces can replace generic `object` fields without breaking ABI expectations.

---

## FILE: `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/qt/oh-package.json5`

### Purpose
Package metadata for the HarmonyOS module artifact representing Qt platform abstraction bindings.

### Important symbols / configuration
- `"name": "libqohos.so"`: package/module identity aligned with native shared library naming.
- `"types": "./libqohos.d.ts"`: binds TypeScript type definitions to this module.
- `"version": "5.12.12"`: declares packaged version.
- `"description": "Qt Platform Abstraction"`: human-readable intent.

### Dependencies
Implicitly depends on `libqohos.d.ts` existing at the referenced path and on runtime availability of `libqohos.so`.

### Integration role
Connects the native Qt HarmonyOS bridge artifact to TypeScript tooling, enabling typed imports of the module in app/template code.

### Risks
- Version may drift from actual Qt source/runtime version if not maintained consistently.
- If `types` path or binary name changes, consumers can fail at compile time or runtime.
- Metadata is minimal; lacks extra compatibility constraints that could help prevent mismatched deployments.

### Study notes
- Verify packaging/build scripts emit `libqohos.so` with this exact name.
- Confirm versioning policy: whether `5.12.12` tracks Qt baseline or HarmonyOS integration release cadence.
- Validate TypeScript consumers resolve `types` correctly in HarmonyOS build environment.

