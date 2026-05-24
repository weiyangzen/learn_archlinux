# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qabilitystage/QAbilityStage.ets

Source group: `group-014428-7d2766e8c0da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/qabilitystage/QAbilityStage.ets`

**Purpose**
- Defines HarmonyOS `AbilityStage` glue code for a Qt app template.
- Bridges stage lifecycle and multi-process/want routing events into native Qt platform code (`libqohos.so` via `qpa`).
- Ensures Qt app context setup happens once per process before handling incoming wants/process requests.

**Important symbols / configuration**
- `QAbilityStage extends AbilityStage`: main stage class exported by default.
- `private static appArgs?: Array<string>`: optional override for startup args passed to Qt setup (comment notes it overrides initial `Want` args).
- `private static setupQtApplicationCalled: boolean = false`: one-time init guard.
- `initQtAppContextImpl(appContext, abilityClassName)`: central initializer calling `qpa.setupQtApplication(...)` with:
  - `appContext`
  - `modules: QtUtils.getModulesMapForQt()`
  - `appName: APP_LIBRARY_NAME`
  - `appArgs: QAbilityStage.appArgs`
  - `abilityClassName` (`QAbility.name` via wrapper)
  - `_unusedQChildProcess: new QChildProcess()` (explicit object passed into native bridge payload)
- Lifecycle handlers:
  - `onCreate` -> `qpa.handleAbilityStageOnCreate(this)`
  - `onNewProcessRequest` -> init-if-needed + `qpa.handleAbilityStageOnNewProcessRequest(...)`
  - `onAcceptWant` -> init-if-needed + `qpa.handleAbilityStageOnAcceptWant(...)`
  - `onDestroy` -> `qpa.handleAbilityStageOnDestroy(this)`

**Dependencies**
- HarmonyOS APIs: `@ohos.app.ability.AbilityStage`, `Want`, `common.ApplicationContext`, `@ohos.hilog`.
- Local Qt template modules: `QAbility`, `QChildProcess`, `QtUtils`, `QtAppConstants`.
- Native binding: `qpa` imported from `libqohos.so`.

**Integration role**
- Acts as the ETS-side entry/lifecycle adapter between HarmonyOS ability-stage events and Qt runtime initialization/event dispatch.
- Supplies module map and app identity to native Qt setup, enabling Qt-side bootstrapping and per-want/per-process routing.

**Risks / caveats**
- One-time init flag is process-local and static; behavior depends on HarmonyOS process model and class loading (expected, but critical for correctness).
- `appArgs` is static mutable global state; if modified late or unexpectedly, startup behavior may diverge from incoming `Want`.
- Logging includes `JSON.stringify(want.parameters)`; could expose sensitive parameters in logs.
- Heavy reliance on `qpa` native handlers; ETS layer has little validation/error handling if native side fails.

**Study notes**
- Pair this file with implementations/contracts of:
  - `libqohos.so` exported handlers (`setupQtApplication`, `handleAbilityStageOn*`)
  - `QtUtils.getModulesMapForQt()` module mapping format
  - `QAbility` and `QChildProcess` expected roles in native bridge payload
- Confirm where/if `QAbilityStage.appArgs` is set, since that controls argument precedence.

