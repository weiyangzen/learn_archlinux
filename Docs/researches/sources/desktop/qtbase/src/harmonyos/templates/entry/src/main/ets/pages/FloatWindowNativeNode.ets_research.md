# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/pages/FloatWindowNativeNode.ets

Source group: `group-014425-f54cc1bcdaeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/pages/FloatWindowNativeNode.ets`

**Purpose**
- Defines an ArkUI `@Entry` page/component that hosts a native `XComponent` node for a float window scenario.
- Uses shared local storage to receive runtime creation data (`createInfo`) before rendering.

**Important symbols / configuration**
- `FloatWindowNativeNodeCreateInfo`:
  - `xComponentId: string`
  - `onAppear: () => void`
  - `onDisAppear: () => void`
- `XComponent` config:
  - `type: XComponentType.NODE`
  - `id: this.createInfo.xComponentId`
  - `libraryname: 'qohos'`
- Layout is full-screen via `.width('100%').height('100%')` on both `Stack` and `XComponent`.

**Dependencies**
- ArkUI decorators/lifecycle/state (`@Entry`, `@Component`, `@State`, `aboutToAppear`, `build`).
- `UIContext` shared local storage (`getSharedLocalStorage()`).
- Native library binding through `libraryname: 'qohos'`.

**Integration role**
- Acts as a thin bridge page: JS/ETS layer instantiates and wires lifecycle callbacks to a native node identified by `xComponentId`.
- Depends on upstream code placing `createInfo` under local storage key `'createInfo'`.

**Risks**
- Hardcoded storage key (`'createInfo'`) can collide or break if producer/consumer drift.
- If `createInfo` is absent, page renders empty `Stack` silently.
- Callback type is required but not guarded at call site (assumes valid producer).

**Study notes**
- Pattern is minimal and reusable; float/sub/main variants mostly differ by callback set.
- `onDisAppear` naming follows ArkUI API spelling in this codebase (nonstandard English casing).


### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/pages/MainWindowNativeNode.ets`

**Purpose**
- Main-window counterpart of the native node host page, with an additional attach lifecycle hook.

**Important symbols / configuration**
- `WindowNativeNodeCreateInfo` adds `onAttach: () => void` to appear/disappear callbacks.
- `XComponent` uses same native binding:
  - `type: NODE`, `libraryname: 'qohos'`, dynamic `id`.
- Event wiring order includes:
  - `.onAttach(this.createInfo.onAttach)`
  - `.onAppear(...)`
  - `.onDisAppear(...)`

**Dependencies**
- Same ArkUI/state/local-storage dependencies as other templates.
- Requires a producer that provides a fully populated `WindowNativeNodeCreateInfo`.

**Integration role**
- Entry point likely intended for primary window embedding where attach timing matters.
- Bridges ArkUI lifecycle to native Qt/HarmonyOS node lifecycle callbacks.

**Risks**
- Same `'createInfo'` coupling and silent no-op render when missing.
- `onAttach` is mandatory here; missing/invalid function from producer will fail at runtime.

**Study notes**
- This file is the only non-UI-extension page making `onAttach` required, indicating main-window setup likely needs immediate attach-time native initialization.


### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/pages/SubWindowNativeNode.ets`

**Purpose**
- Sub-window host page for a native `XComponent` node, parallel to float window behavior.

**Important symbols / configuration**
- `SubWindowNativeNodeCreateInfo` includes:
  - `xComponentId`
  - `onAppear`
  - `onDisAppear`
- `XComponent` is configured identically to float window page (`NODE`, `qohos`, full-size).

**Dependencies**
- ArkUI component/lifecycle/state and shared local storage.
- Native library contract via `libraryname: 'qohos'`.

**Integration role**
- Provides a dedicated entry/component for sub-window rendering while keeping the same callback contract as float window.
- Enables window-type-specific routing/template separation without changing bridge mechanics.

**Risks**
- Same key-based data handoff fragility (`'createInfo'`).
- No explicit diagnostic logging if `createInfo` missing.

**Study notes**
- Highly symmetric with `FloatWindowNativeNode.ets`; differences are mostly semantic naming for window role separation.


### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/pages/UiExtensionNativeNode.ets`

**Purpose**
- UI-extension-specific native node host with optional attach callback receiving `UIContext`, plus error logging on missing state.

**Important symbols / configuration**
- Imports:
  - `hilog` from `@ohos.hilog`
  - `LOG_DOMAIN`, `LOG_TAG` from `../common/QtAppConstants`
- `UiExtensionWindowNativeNodeCreateInfo`:
  - `xComponentId`
  - `onAttach?: (uiContext: UIContext) => void` (optional)
  - `onAppear`, `onDisAppear`
- `XComponent`:
  - Same native setup (`NODE`, `qohos`, dynamic id, full-size)
  - Custom `.onAttach(() => { ... })` wrapper:
    - Calls optional `onAttach` with `this.getUIContext()`
    - Logs error if `createInfo` unexpectedly undefined

**Dependencies**
- ArkUI framework + shared local storage.
- HarmonyOS logging facility (`hilog`) and project logging constants.
- UIContext type/availability during attach event.

**Integration role**
- Extends the standard native-node bridge with UI-extension-specific context propagation.
- Provides better runtime observability than other templates via explicit error log path.

**Risks**
- Still relies on shared storage `'createInfo'` contract.
- `createInfo` is checked defensively in `onAttach`, but `onAppear`/`onDisAppear` remain directly bound and assume valid state at bind time.
- Optional `onAttach` may hide missed initialization if caller forgets to provide it.

**Study notes**
- This file is the most defensive and instrumentation-aware variant; good reference if hardening other page templates for diagnostics.

