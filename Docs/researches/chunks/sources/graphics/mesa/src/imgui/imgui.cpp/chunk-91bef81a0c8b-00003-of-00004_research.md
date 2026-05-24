## `sources/graphics/mesa/src/imgui/imgui.cpp` (chunk `524288-786432`)

### Purpose
This chunk is core Dear ImGui runtime logic for:
- font state transitions (`PushFont`/`PopFont`, rasterizer density),
- ID generation/stacking,
- input ingestion + ownership + shortcut routing,
- item submission/layout/scrolling,
- tooltip/popup lifecycle,
- focus and keyboard/gamepad navigation,
- error checks/recovery scaffolding.

It is effectively the “frame-time control plane” tying IO state to widget behavior.

### Important symbols / configuration
- Font + sizing:
  - `SetFontRasterizerDensity()`, `PushFont()`, `PopFont()`
  - `g.FontBaked`, `g.FontBakedScale`, `g.FontRasterizerDensity`
- ID system:
  - `ImGuiWindow::GetID(...)`, `PushID/PopID`, `PushOverrideID`, `GetIDWithSeed`
  - Hashing via `ImHashStr` / `ImHashData`
- Input/key model:
  - `GetKeyData()`, `GetKeyName()`, `GetKeyChordName()`
  - Repeat logic: `CalcTypematicRepeatAmount`, `GetTypematicRepeatRate`
  - Routing/ownership: `UpdateKeyRoutingTable`, `SetShortcutRouting`, `SetKeyOwner`, `TestKeyOwner`, `Shortcut`
- Mouse/keyboard event update:
  - `UpdateKeyboardInputs()`, `UpdateMouseInputs()`, `UpdateInputEvents()`
  - Trickle queue behavior controlled by `io.ConfigInputTrickleEventQueue`
- Error and recovery:
  - `DebugCheckVersionAndDataLayout()`
  - `ErrorCheckNewFrameSanityChecks()`, `ErrorCheckEndFrameSanityChecks()`
  - `ErrorRecoveryStoreState()` + `ErrorRecoveryTryToRecoverState()`
- Item/layout/scroll:
  - `ItemAdd()`, `ItemSize()`, `SameLine()`, width stack APIs, `BeginGroup()/EndGroup()`
  - `ScrollToRectEx()`, `SetScrollFromPosX/Y()`, `SetScrollHereX/Y()`
- Popups/tooltips:
  - `BeginTooltipEx()`, popup open/close stack (`OpenPopupEx`, `ClosePopupToLevel`, `BeginPopup*`, `EndPopup`)
- Focus/nav:
  - `FocusWindow()`, `SetNavWindow()`, `NavProcessItem()`, `NavUpdate*()` pipeline

### Dependencies and integration role
- Heavy dependence on global `ImGuiContext` (`g`) and `ImGuiIO` (`io`).
- Integrates with:
  - backend capabilities (`ImGuiBackendFlags_*`, gamepad, mouse-pos setting, texture support),
  - window/table/nav subsystems (`CurrentWindow`, `CurrentTable`, popup/window stacks),
  - frame lifecycle (`NewFrame()`/`EndFrame()` expected invariants).
- This code is called continuously each frame and governs deterministic ordering of input, ownership, routing, focus, and clipping.

### Risks / sharp edges
- Ownership/routing timing is frame-delayed by design (`RoutingNext` -> `RoutingCurr`), easy to misuse if callers expect immediate effect.
- Many behavior switches depend on subtle flag combinations (`Route*`, `Repeat*`, `Lock*`, popup flags, nav flags).
- Event trickling can defer events across frames; incorrect assumptions can cause “missing input” bugs.
- Compatibility/legacy bridges remain (obsolete flags/APIs remapping), increasing migration risk.
- Error recovery is best-effort; stack mismatch recovery may hide upstream structural misuse if ignored.
- Several in-code `FIXME` notes indicate known limitations (table skip-item early-out, nav scoring/wrap behavior, scroll/windowing nuances).

### Study notes
- Read this chunk in execution order, not file order:
  1. `UpdateInputEvents` -> `UpdateKeyboardInputs`/`UpdateMouseInputs`
  2. routing/ownership (`SetShortcutRouting`, `SetKeyOwner`, `Shortcut`)
  3. item submission (`ItemAdd`) and nav scoring (`NavProcessItem`)
  4. popup/focus/nav end-of-frame handling.
- Track `Curr` vs `Next` state fields (`OwnerCurr/Next`, `RoutingCurr/Next`) explicitly when debugging.
- For behavior bugs, inspect flag masks first; most branches are flag-gated rather than type-gated.
