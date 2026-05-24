# Research: sources/desktop/mutter/src/tests/stacking/closed-transient-no-input-parents-queued-default-focus-destroyed.metatest

Source group: `group-011685-b5d61506fcef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/stacking/always-on-top-map-new-maximized.metatest`
- **Purpose:** Verifies that mapping a new maximized window does not steal focus when an always-on-top window mostly covers it.
- **Key symbols/config:** `resize_monitor`, `make_above`, `maximize`, `assert_focused`, `assert_stacking`.
- **Deps/integration/risk/study:** Uses Mutter metatest stacking/focus heuristics for Wayland; risk is brittle “mostly covered” visibility threshold logic, so study focus decision code around map-time occlusion.

### `sources/desktop/mutter/src/tests/stacking/always-on-top-map-new-partial.metatest`
- **Purpose:** Tests focus/stacking behavior when new windows are partially visible with multiple always-on-top windows and cascade placement.
- **Key symbols/config:** `set_pref center-new-windows true`, `make_above`, `local_activate`, `assert_position`, `assert_focused`.
- **Deps/integration/risk/study:** Exercises map-time visibility scoring + always-above layer; risk is regression from placement offsets (50px cascade) and occlusion math.

### `sources/desktop/mutter/src/tests/stacking/always-on-top.metatest`
- **Purpose:** Baseline always-on-top behavior across activation and workspace switches.
- **Key symbols/config:** `num_workspaces`, `make_above true/false`, `local_activate`, `activate_workspace`, workspace-specific stacking asserts.
- **Deps/integration/risk/study:** Integrates focus restoration + stack layers per workspace; study interaction between “above” windows and workspace focus memory.

### `sources/desktop/mutter/src/tests/stacking/auto-maximize-dialog.metatest`
- **Purpose:** Ensures `auto-maximize` applies to large transient/dialog windows.
- **Key symbols/config:** `set_pref auto-maximize true`, `set_parent`, large resize then `wait_reconfigure`.
- **Deps/integration/risk/study:** Connects size-threshold auto-maximize with transient handling; risk is parent/dialog exceptions diverging from normal windows.

### `sources/desktop/mutter/src/tests/stacking/auto-maximize.metatest`
- **Purpose:** Validates auto-maximize threshold (>80%) and restore size after unmaximize for Wayland/X11.
- **Key symbols/config:** `set_pref auto-maximize`, `unmaximize`, expected restore `447x447`, both `wayland` and `x11`.
- **Deps/integration/risk/study:** Cross-backend parity test; includes known decorated-X11 restore uncertainty, so regressions may be backend-specific.

### `sources/desktop/mutter/src/tests/stacking/basic-wayland.metatest`
- **Purpose:** Basic Wayland stacking/activation behavior.
- **Key symbols/config:** `local_activate` used instead of protocol `activate`; comments note backend limitation.
- **Deps/integration/risk/study:** Serves as minimum sanity for Wayland test client + compositor stack ordering.

### `sources/desktop/mutter/src/tests/stacking/basic-x11.metatest`
- **Purpose:** Basic X11 stacking plus both external activate and local activate paths.
- **Key symbols/config:** `activate`, `local_activate`, `wait`, `assert_stacking`.
- **Deps/integration/risk/study:** Baseline for EWMH/ICCCM activation semantics; helps detect activation routing regressions.

### `sources/desktop/mutter/src/tests/stacking/click-to-focus-and-raise.metatest`
- **Purpose:** Confirms click-to-focus and raise behavior, including `raise-on-click false` and workspace focus retention.
- **Key symbols/config:** pointer events (`move_cursor_to`, `click`), `set_pref raise-on-click false`, `activate_workspace`.
- **Deps/integration/risk/study:** Integrates input handling with stacking policy; risk around focus changes without raise.

### `sources/desktop/mutter/src/tests/stacking/client-resize-focus-change.metatest`
- **Purpose:** Checks client-initiated resize stability across focus changes caused by mapping another window.
- **Key symbols/config:** `resize`, `wait_reconfigure`, `assert_size`, `assert_focused`.
- **Deps/integration/risk/study:** Guards against resize state corruption when focus/stack changes mid-lifecycle.

### `sources/desktop/mutter/src/tests/stacking/client-resize-respect-constraints.metatest`
- **Purpose:** Ensures post-resize constraints keep windows on-screen after client-initiated size expansion.
- **Key symbols/config:** known monitor size, move near edge, resize beyond bounds, assert adjusted position.
- **Deps/integration/risk/study:** Exercises geometry constraint solver for Wayland/X11 parity.

### `sources/desktop/mutter/src/tests/stacking/client-side-decorated.metatest`
- **Purpose:** Validates stacking behavior with CSD X11 windows through create/destroy cycles.
- **Key symbols/config:** `create ... csd`, `destroy`, repeated stack assertions.
- **Deps/integration/risk/study:** Regression guard for manage/unmanage order when client-side decorations are involved.

### `sources/desktop/mutter/src/tests/stacking/cloned-windows.metatest`
- **Purpose:** Tests clone/minimize/hide/declone lifecycle.
- **Key symbols/config:** `clone`, `minimize`, `hide`, `wait_for_effects`, `declone`.
- **Deps/integration/risk/study:** Integrates compositor effects pipeline with actor clones; risk is stale clone actor/state leaks.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-no-default-focus.metatest`
- **Purpose:** After closing focused transient chain where parents refuse focus, verifies no default focus is assigned.
- **Key symbols/config:** `accept_focus false`, nested `set_parent`, `assert_focused none`.
- **Deps/integration/risk/study:** Focus fallback path test for X11 transients; risk is unexpected delayed default focus.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-no-input-no-take-focus-parent.metatest`
- **Purpose:** On transient close, focus should fall back to eligible top-level when immediate parent can’t take/accept focus.
- **Key symbols/config:** `can_take_focus false`, `accept_focus false`, `destroy`, `assert_focused 1/1`.
- **Deps/integration/risk/study:** Tests X11 focus candidate filtering order.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-no-input-no-take-focus-parents.metatest`
- **Purpose:** Similar fallback logic with another client present; focus should jump to other eligible window.
- **Key symbols/config:** two clients, parent chain all non-focusable, close deepest transient.
- **Deps/integration/risk/study:** Guards global fallback selection across clients/workspace stack.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-no-input-parent-delayed-focus-default-cancelled.metatest`
- **Purpose:** Verifies delayed default-focus task is canceled when user activates another window first.
- **Key symbols/config:** close transient, `activate 2/1`, `wait_focused 2/1`.
- **Deps/integration/risk/study:** Tests async focus timeout cancellation race.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-no-input-parent.metatest`
- **Purpose:** Ensures delayed focus restoration to parent after transient close when parent is eligible.
- **Key symbols/config:** `accept_focus false` on intermediate transient, `sleep 150` then expect parent focus.
- **Deps/integration/risk/study:** Timed focus fallback behavior; sensitive to timeout value changes.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-no-input-parents-queued-default-focus-destroyed.metatest`
- **Purpose:** Tests queued default-focus resolution when parts of transient chain are destroyed before focus settles.
- **Key symbols/config:** deep transient chain, multiple `accept_focus false`, sequential destroys, `wait_focused`.
- **Deps/integration/risk/study:** Race-heavy focus queue robustness test.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-no-input-parents.metatest`
- **Purpose:** Validates delayed focus fallback with multi-level non-focusable transient parents.
- **Key symbols/config:** deep parent chain, `sleep 600`, later destroy parent and re-check focus.
- **Deps/integration/risk/study:** Covers long-delay fallback and chain mutation safety.

### `sources/desktop/mutter/src/tests/stacking/closed-transient-only-take-focus-parents.metatest`
- **Purpose:** Ensures focus restoration can use WM_TAKE_FOCUS-only windows.
- **Key symbols/config:** `accept_focus false`, `can_take_focus true`, `accept_take_focus true`.
- **Deps/integration/risk/study:** ICCCM take-focus path coverage; critical for older X11 apps.

### `sources/desktop/mutter/src/tests/stacking/closed-transient.metatest`
- **Purpose:** Basic transient close restacking in Wayland.
- **Key symbols/config:** `set_parent`, `destroy`, `assert_stacking`.
- **Deps/integration/risk/study:** Sanity for transient ordering/unmanage behavior.

### `sources/desktop/mutter/src/tests/stacking/default-size.metatest`
- **Purpose:** Checks hidden/shown windows preserve latest client-set size on X11 and Wayland.
- **Key symbols/config:** `hide`, `show`, `wait_reconfigure`, `assert_size`.
- **Deps/integration/risk/study:** Guards default-size persistence across remap cycles.

### `sources/desktop/mutter/src/tests/stacking/drag-cancel.metatest`
- **Purpose:** Drag-to-unmaximize canceled via `Esc` should restore maximized state; tested across edge-tiling on/off and X11/Wayland.
- **Key symbols/config:** `click_and_hold`, pointer moves with durations, `key_press KEY_ESC`, `wait_for_effects`.
- **Deps/integration/risk/study:** High-value interactive move state machine test; race-prone around animation and grab cancellation.

### `sources/desktop/mutter/src/tests/stacking/drag-maximized-then-remaximize.metatest`
- **Purpose:** Dragging a maximized window to unmaximize then moving to top edge should re-maximize and preserve restore state.
- **Key symbols/config:** `edge-tiling true`, drag path, `release_click`, `unmaximize`.
- **Deps/integration/risk/study:** Tests immediate re-maximize trigger during move op.

### `sources/desktop/mutter/src/tests/stacking/drag-maximized-to-monitor.metatest`
- **Purpose:** Moving maximized window between monitors by drag should re-maximize to target monitor size.
- **Key symbols/config:** dual monitors, drag across seam, assert target monitor geometry.
- **Deps/integration/risk/study:** Multi-monitor maximize state transition coverage.

### `sources/desktop/mutter/src/tests/stacking/drag-restore-initial.metatest`
- **Purpose:** Tiling-by-drag to top then unmaximize should restore original centered geometry (Wayland + X11).
- **Key symbols/config:** `edge-tiling true`, drag to top edge, `unmaximize`.
- **Deps/integration/risk/study:** Restore-rect persistence test across interactive maximize.

### `sources/desktop/mutter/src/tests/stacking/drag-restore-maximized.metatest`
- **Purpose:** Complex drag-unmaximize behavior with “slow client” (`freeze`/`thaw`) in two timing scenarios.
- **Key symbols/config:** repeated `move_cursor_to` while frozen, `wait_reconfigure`, focus change after mapping new window.
- **Deps/integration/risk/study:** Critical race/latency resilience test for compositor vs client configure timing.

### `sources/desktop/mutter/src/tests/stacking/drag-then-unmaximize.metatest`
- **Purpose:** Drag maximized window to another monitor, then unmaximize; checks restore placement policy.
- **Key symbols/config:** mapped-maximized and post-map maximize variants; explicit note about current non-ideal behavior.
- **Deps/integration/risk/study:** Documents known heuristic limitation; useful anchor when improving unmaximize placement logic.

### `sources/desktop/mutter/src/tests/stacking/focus-default-window-globally-active-input.metatest`
- **Purpose:** Ensures `focus_default_window` can target a globally-active-input X11 window.
- **Key symbols/config:** `accept_focus false`, `can_take_focus true`, `accept_take_focus true`, `focus_default_window`.
- **Deps/integration/risk/study:** Covers non-standard focus model compatibility.

### `sources/desktop/mutter/src/tests/stacking/fullscreen-after-tiled.metatest`
- **Purpose:** Verifies transitions among floating/tiled/fullscreen across monitors and proper restoration.
- **Key symbols/config:** `fullscreen`, `unfullscreen`, `untile`, meta-drag tiling gesture with `KEY_LEFTMETA`.
- **Deps/integration/risk/study:** Integration of tiling/fullscreen state stacks; regression risk in restore precedence.

### `sources/desktop/mutter/src/tests/stacking/fullscreen-maximize.metatest`
- **Purpose:** State-machine test: maximize ↔ fullscreen ↔ unmaximize cycles preserve expected geometry (Wayland/X11).
- **Key symbols/config:** canonical sequence with `assert_size` on each transition.
- **Deps/integration/risk/study:** Core window-state transition contract.

### `sources/desktop/mutter/src/tests/stacking/fullscreen-on-monitor.metatest`
- **Purpose:** Fullscreen-on-specific-monitor behavior, including legacy X11 semantics for map-time fullscreen target.
- **Key symbols/config:** `fullscreen ... secondary`, pointer moves, explicit comment on existing X11 behavior.
- **Deps/integration/risk/study:** Captures intentional but possibly undesirable legacy behavior; avoid accidental behavior drift.

### `sources/desktop/mutter/src/tests/stacking/interactive-move.metatest`
- **Purpose:** Confirms maximize/unmaximize during interactive move does not introduce spurious position changes.
- **Key symbols/config:** move, maximize/unmaximize, then assert stable coordinates after focus change.
- **Deps/integration/risk/study:** Protects against state-change side effects in move ops.

### `sources/desktop/mutter/src/tests/stacking/keyboard-resize.metatest`
- **Purpose:** Keyboard resize flow (`Alt+F8`) for all directions, commit (`Enter`), and cancel (`Esc`) on Wayland/X11.
- **Key symbols/config:** arrow-driven edge warps/resizes, explicit size/position deltas.
- **Deps/integration/risk/study:** Input-grab + resize-controller coverage; good regression test for keybinding changes.

### `sources/desktop/mutter/src/tests/stacking/map-fixed-size.metatest`
- **Purpose:** Mapping initially maximized/fullscreen windows should produce full monitor size after `show`.
- **Key symbols/config:** pre-map `maximize`/`fullscreen`, `assert_stacking` empty before show.
- **Deps/integration/risk/study:** Ensures pre-map state requests are honored across backends.

### `sources/desktop/mutter/src/tests/stacking/map-fullscreen.metatest`
- **Purpose:** Fullscreen-mapped windows should restore to placement derived from non-fullscreen geometry.
- **Key symbols/config:** `resize_ignore_titlebar`, `fullscreen`, `unfullscreen`, centered placement offsets.
- **Deps/integration/risk/study:** Tests stored restore rect on map-time fullscreen path.

### `sources/desktop/mutter/src/tests/stacking/map-maximized.metatest`
- **Purpose:** Maximized-mapped windows should restore to placement from unmaximized geometry.
- **Key symbols/config:** pre-map `maximize`, `unmaximize`, expected offsets for Wayland/X11.
- **Deps/integration/risk/study:** Parallel to fullscreen map test, for maximize state.

### `sources/desktop/mutter/src/tests/stacking/map-on-hotplug.metatest`
- **Purpose:** Monitor hotplug during async map of frozen client should not corrupt final size/stack.
- **Key symbols/config:** `freeze`, `show ... async`, `resize_monitor`, `thaw`, `sync_shown`.
- **Deps/integration/risk/study:** Important hotplug/map race coverage.

### `sources/desktop/mutter/src/tests/stacking/map-on-monitor.metatest`
- **Purpose:** Placement of floating/maximized/fullscreen windows on monitor under pointer, including restore after unmaximize/unfullscreen.
- **Key symbols/config:** dual monitor, pointer steering, `resize_ignore_titlebar`, backend split.
- **Deps/integration/risk/study:** Exercises monitor selection heuristic and restore-monitor memory.

### `sources/desktop/mutter/src/tests/stacking/maximize-unmaximize-race.metatest`
- **Purpose:** Handles rapid unmaximize→maximize while client is frozen, ensuring final state is maximized and stable.
- **Key symbols/config:** `freeze`, sequential state toggles, double `wait_reconfigure`.
- **Deps/integration/risk/study:** Classic async state race guard.

### `sources/desktop/mutter/src/tests/stacking/minimized.metatest`
- **Purpose:** Basic minimize/unminimize stack behavior on X11.
- **Key symbols/config:** `minimize`, stacking syntax with `|` (minimized/separate state), `activate` to restore.
- **Deps/integration/risk/study:** Notes GTK de-iconify limitation; useful for expected-test behavior context.

### `sources/desktop/mutter/src/tests/stacking/mixed-windows.metatest`
- **Purpose:** Stacking interactions between Wayland and X11 windows under activation/lower operations.
- **Key symbols/config:** two clients/backends, `local_activate`, `lower`.
- **Deps/integration/risk/study:** Cross-backend stack ordering sanity.

### `sources/desktop/mutter/src/tests/stacking/modals.metatest`
- **Purpose:** Regression for modal/transient handling when parent is frozen and transient shown; repeated hide should be safe.
- **Key symbols/config:** `freeze`, async show, `set_parent`, repeated `hide`.
- **Deps/integration/risk/study:** Tied to referenced Mutter issue; prevents double-hide/unmap edge bugs.

### `sources/desktop/mutter/src/tests/stacking/monitors-changed-position.metatest`
- **Purpose:** Small monitor geometry change should not drift existing window position.
- **Key symbols/config:** `resize_monitor` 500→501, verify unchanged position/size for Wayland and X11.
- **Deps/integration/risk/study:** Protects monitor-change re-layout logic from unintended recentering.

### `sources/desktop/mutter/src/tests/stacking/move-maximized-to-monitor.metatest`
- **Purpose:** Move maximized window via keybinding to adjacent monitor and ensure focus changes don’t alter its placed geometry.
- **Key symbols/config:** `META+SHIFT+LEFT` sequence, triple-monitor layout, click other window after move.
- **Deps/integration/risk/study:** Keybinding-to-monitor move path with maximized state retention.

### `sources/desktop/mutter/src/tests/stacking/move-to-monitor-minimized.metatest`
- **Purpose:** Moving a minimized maximized window between monitors should update main monitor/maximized geometry while staying minimized.
- **Key symbols/config:** `move_to_monitor`, `assert_window_main_monitor`, `assert_minimized`.
- **Deps/integration/risk/study:** Ensures hidden-window geometry bookkeeping is correct.

### `sources/desktop/mutter/src/tests/stacking/move-to-monitor.metatest`
- **Purpose:** Simple maximized move-to-monitor behavior with correct resized maximized bounds.
- **Key symbols/config:** `move_to_monitor`, dual monitors with different sizes.
- **Deps/integration/risk/study:** Minimal regression test for monitor move API.

### `sources/desktop/mutter/src/tests/stacking/move-to-smaller-monitor.metatest`
- **Purpose:** Moving large/tall window to monitor with strut-constrained work area should clamp position correctly.
- **Key symbols/config:** top strut on default monitor, keyboard move-to-monitor-left.
- **Deps/integration/risk/study:** Tests work-area-aware monitor transfer math.

### `sources/desktop/mutter/src/tests/stacking/multi-monitor-placement.metatest`
- **Purpose:** Window placement with non-primary monitor order and `workspaces-only-on-primary` preference.
- **Key symbols/config:** `set_monitor_order`, `set_pref center-new-windows false`, `workspaces-only-on-primary true`.
- **Deps/integration/risk/study:** Multi-monitor + workspace policy interaction; verifies target monitor ownership vs displayed coords.

### `sources/desktop/mutter/src/tests/stacking/override-redirect.metatest`
- **Purpose:** X11 override-redirect stacking and manual raise/lower behavior.
- **Key symbols/config:** `create ... override`, `activate`, `lower`, `raise`.
- **Deps/integration/risk/study:** Covers unmanaged-like X11 windows and stacking rules around them.

### `sources/desktop/mutter/src/tests/stacking/overview-focus.metatest`
- **Purpose:** Focus suppression while overview is active, restored when leaving overview (Wayland/X11).
- **Key symbols/config:** `toggle_overview`, map during overview, `assert_focused none` then focused after toggle.
- **Deps/integration/risk/study:** GNOME Shell overview integration point.

### `sources/desktop/mutter/src/tests/stacking/partially-maximized.metatest`
- **Purpose:** Exhaustive partial maximize (vertical/horizontal) + drag/resize + full maximize/unmaximize restore for both backends.
- **Key symbols/config:** `set_maximize_flag`, interactive moves, directional resize operations.
- **Deps/integration/risk/study:** High-coverage state graph test; vulnerable to restore-rect and axis-specific maximize regressions.

### `sources/desktop/mutter/src/tests/stacking/popup-focus.metatest`
- **Purpose:** Pointer/keyboard focus behavior across popups with and without grabs, including implicit grab interactions.
- **Key symbols/config:** `popup_at ... grab`, `assert_pointer_focus`, `assert_keyboard_focus`, drag during popup lifetime.
- **Deps/integration/risk/study:** Input routing correctness for Wayland popup protocols; includes comment noting a known failing expectation.

### `sources/desktop/mutter/src/tests/stacking/popup-positions.metatest`
- **Purpose:** Validates popup anchor positioning, nested popups, reactive/non-reactive resize, and flip behavior.
- **Key symbols/config:** `popup_at` directions (`right/bottom/left/top`), flags `resize`, `flip`.
- **Deps/integration/risk/study:** Covers popup placement engine and constraint adjustment logic.

### `sources/desktop/mutter/src/tests/stacking/popups.metatest`
- **Purpose:** Stacking lifecycle of popups for Wayland and X11, including parent activation effects.
- **Key symbols/config:** `popup`, nested popup chain, `dismiss`, `local_activate`.
- **Deps/integration/risk/study:** Basic popup stacking/cleanup regression safety.

### `sources/desktop/mutter/src/tests/stacking/resize-after-unmaximize.metatest`
- **Purpose:** After unmaximize, immediate interactive resize should start from restored geometry and update incrementally.
- **Key symbols/config:** `begin_resize/update_resize/end_resize`, reconfigure asserts each step.
- **Deps/integration/risk/study:** Tests state handoff between unmaximize and resize controller.

### `sources/desktop/mutter/src/tests/stacking/restore-position.metatest`
- **Purpose:** Position restoration across maximize/unmaximize and tile/untile transitions for X11 and Wayland.
- **Key symbols/config:** `tile left`, `untile`, interleaved maximize operations.
- **Deps/integration/risk/study:** Restore-rect precedence test across multiple state transitions.

### `sources/desktop/mutter/src/tests/stacking/restore-size.metatest`
- **Purpose:** Size restoration after maximize/unmaximize and tile/untile for both backends.
- **Key symbols/config:** varied initial resizes, tiling sides, full maximize chain.
- **Deps/integration/risk/study:** Core restore-size correctness; catches stale “saved rect” bugs.

### `sources/desktop/mutter/src/tests/stacking/set-override-redirect-parent.metatest`
- **Purpose:** Exercises parent relationships involving override-redirect windows across several client patterns.
- **Key symbols/config:** combinations of normal/override windows with `set_parent`.
- **Deps/integration/risk/study:** Mostly structural setup test; risk lies in transient relationship handling with unmanaged windows.

### `sources/desktop/mutter/src/tests/stacking/set-parent-exported.metatest`
- **Purpose:** Tests exported parent assignment changes stacking and remains stable across activation/destroy.
- **Key symbols/config:** `set_parent_exported`, `local_activate`, post-destroy behavior.
- **Deps/integration/risk/study:** Wayland exported-handle parenting integration.

### `sources/desktop/mutter/src/tests/stacking/set-parent.metatest`
- **Purpose:** Basic dynamic `set_parent` behavior and resulting stacking constraints.
- **Key symbols/config:** two windows, runtime parent change, activation attempt.
- **Deps/integration/risk/study:** Transient relation updates after mapping.

### `sources/desktop/mutter/src/tests/stacking/shake-loose-and-insta-maximize.metatest`
- **Purpose:** Dragging maximized window loose then moving to top edge of another monitor should instantly re-maximize there.
- **Key symbols/config:** `edge-tiling false`, drag-down “shake loose”, then top-edge move.
- **Deps/integration/risk/study:** Gesture/state transition edge case across monitor boundaries.

### `sources/desktop/mutter/src/tests/stacking/sloppy-focus-auto-raise.metatest`
- **Purpose:** Sloppy focus with auto-raise delay; focus moves immediately, raise occurs after delay.
- **Key symbols/config:** `focus-mode sloppy`, `auto-raise true`, `auto-raise-delay 25`, `sleep 50`.
- **Deps/integration/risk/study:** Distinguishes focus vs raise timing semantics.

### `sources/desktop/mutter/src/tests/stacking/sloppy-focus-pointer-rest.metatest`
- **Purpose:** Pointer-rest mode delays focus switches until pointer dwell timeout.
- **Key symbols/config:** `focus-change-on-pointer-rest true`, controlled pointer moves and sleeps.
- **Deps/integration/risk/study:** Timer-driven focus behavior; timing-sensitive test.

### `sources/desktop/mutter/src/tests/stacking/sloppy-focus-switch-with-keyboard.metatest`
- **Purpose:** Ensures keyboard focus switch (alt-tab-like) “sticks” despite sloppy pointer location until pointer moves.
- **Key symbols/config:** `map_overlay/unmap_overlay`, `local_activate`, pointer “unstick” move.
- **Deps/integration/risk/study:** Shell overlay/input graph integration with sloppy focus policy.

### `sources/desktop/mutter/src/tests/stacking/sloppy-focus.metatest`
- **Purpose:** Baseline sloppy-focus behavior plus `focus_default_window` interaction and local activation.
- **Key symbols/config:** pointer motion between windows, `focus_default_window`, stack/focus asserts.
- **Deps/integration/risk/study:** Core sloppy mode semantics regression guard.

### `sources/desktop/mutter/src/tests/stacking/sticky-modals.metatest`
- **Purpose:** Sticky propagation rules across modal and non-modal transient trees.
- **Key symbols/config:** `set_modal`, `stick`, `unstick`, assertions for each node.
- **Deps/integration/risk/study:** Complex propagation invariants; comments include expected ancestor/descendant propagation behavior.

### `sources/desktop/mutter/src/tests/stacking/sticky-transients.metatest`
- **Purpose:** Sticky propagation in non-modal transient chains.
- **Key symbols/config:** chain `set_parent`, toggle sticky on root/middle/leaf and assert per-node outcomes.
- **Deps/integration/risk/study:** Simpler counterpart to modal sticky propagation logic.

### `sources/desktop/mutter/src/tests/stacking/sticky.metatest`
- **Purpose:** Sticky windows/transients across workspace switches for Wayland and X11.
- **Key symbols/config:** `num_workspaces`, `stick/unstick`, `assert_stacking_showing`, `quit_client`.
- **Deps/integration/risk/study:** Workspace visibility semantics and sticky flag propagation across backend types.

### `sources/desktop/mutter/src/tests/stacking/strut-changes.metatest`
- **Purpose:** Comprehensive work-area/strut impact on maximized window geometry for all edges and combinations.
- **Key symbols/config:** `set_strut`, `add_strut`, `clear_struts`, expression-based geometry asserts.
- **Deps/integration/risk/study:** High-coverage work-area computation test; sensitive to arithmetic and strut precedence changes.

### `sources/desktop/mutter/src/tests/stacking/strut-monitor-changes.metatest`
- **Purpose:** Strut behavior under monitor reload/reconfigure, including issue-specific sequence.
- **Key symbols/config:** `reload_monitors`, event hooks `::monitors-changed => ...`, strut reapplication.
- **Deps/integration/risk/study:** Guards against monitor-change/strut race (explicitly references known issue).

### `sources/desktop/mutter/src/tests/stacking/suspend-state-timeout.metatest`
- **Purpose:** Ensures hidden window suspend-state timeout path executes without failure.
- **Key symbols/config:** `hide`, `wait_for_effects`, `sleep suspend_timeout`.
- **Deps/integration/risk/study:** Timeout-driven lifecycle coverage; mostly stability/smoke.

### `sources/desktop/mutter/src/tests/stacking/tiling.metatest`
- **Purpose:** Two-window tiling geometry and coupled resize behavior.
- **Key symbols/config:** `tile left/right`, resizing one edge updates both windows, cumulative delta checks.
- **Deps/integration/risk/study:** Verifies shared tiling boundary math.

### `sources/desktop/mutter/src/tests/stacking/unfullscreen-strut-change.metatest`
- **Purpose:** After unfullscreen, concurrent strut change should still restore original window size (Wayland/X11).
- **Key symbols/config:** `stop_after_next`, `continue`, `set_strut` during transition.
- **Deps/integration/risk/study:** Race test between state transition and work-area change.

### `sources/desktop/mutter/src/tests/stacking/unmaximize-new-size.metatest`
- **Purpose:** Wayland-only: resize request while maximized should define post-unmaximize restore size.
- **Key symbols/config:** resize while maximized, note about racy waiting (`wait` + `sleep 1`), final `assert_size 300x500`.
- **Deps/integration/risk/study:** Documents backend discrepancy (broken on X11); fragile timing noted in file comments.

### `sources/desktop/mutter/src/tests/stacking/unmaximize-placement.metatest`
- **Purpose:** Unmaximized placement after maximizing on secondary monitor should restore centered-on-secondary geometry.
- **Key symbols/config:** dual monitors, pointer sets target monitor, backend parity checks.
- **Deps/integration/risk/study:** Placement heuristic consistency across backends.

### `sources/desktop/mutter/src/tests/stacking/unminimize.metatest`
- **Purpose:** Unminimize should restore maximized state; and minimize+unmaximize while hidden should still unminimize to correct floating geometry.
- **Key symbols/config:** `minimize`, `local_activate` as restore trigger, dual monitor centered placement.
- **Deps/integration/risk/study:** Hidden-state geometry bookkeeping and state-combination correctness.

### `sources/desktop/mutter/src/tests/stacking/window-placement.metatest`
- **Purpose:** Grid-like new-window placement order and focus, including always-on-top window presence.
- **Key symbols/config:** `center-new-windows false`, repeated `create/resize/show`, `make_above`.
- **Deps/integration/risk/study:** Placement algorithm sanity under normal and always-above conditions.

### `sources/desktop/mutter/src/tests/stacking/workspace-basic.metatest`
- **Purpose:** Basic workspace switching, focus activation, and moving windows across workspaces.
- **Key symbols/config:** `activate_workspace_with_focus`, `window_to_workspace`, per-workspace stack asserts.
- **Deps/integration/risk/study:** Core workspace bookkeeping and cross-workspace stack visibility.

### `sources/desktop/mutter/src/tests/stacking/workspace-maximized.metatest`
- **Purpose:** Maximized window on right-side primary monitor remains stable across workspace switches; unmaximize restores secondary-centered geometry.
- **Key symbols/config:** monitor layout + `center-new-windows true`, Wayland/X11 parity.
- **Deps/integration/risk/study:** Multi-monitor workspace transitions with maximized state persistence.

### `sources/desktop/mutter/src/tests/stacking/workspace-only-on-primary-focus.metatest`
- **Purpose:** With `workspaces-only-on-primary`, verifies focus behavior on secondary monitor windows and workspace change invariance.
- **Key symbols/config:** `raise-on-click false`, `workspaces-only-on-primary true`, click focus without raise.
- **Deps/integration/risk/study:** Focus policy interaction with non-primary-monitor windows across workspaces.

### `sources/desktop/mutter/src/tests/stacking/workspace-test.metatest`
- **Purpose:** Workspace assignment and stacking when windows from different clients are created on different active workspaces.
- **Key symbols/config:** two clients, `activate_workspace_with_focus`, per-workspace asserts.
- **Deps/integration/risk/study:** General workspace-scoped stacking correctness.

### `sources/desktop/mutter/src/tests/stacking/workspace-unmanaging-window.metatest`
- **Purpose:** Smoke test for client quit/unmanage across workspace switch.
- **Key symbols/config:** `quit_client`, `activate_workspace`, waits.
- **Deps/integration/risk/study:** Ensures no crash/inconsistent state when managed windows vanish.

### `sources/desktop/mutter/src/tests/stacking/x11-move.metatest`
- **Purpose:** Validates honoring explicit X11 geometry at map time in multi-monitor setup.
- **Key symbols/config:** `x11_geometry 100x100+700+10`, `assert_position`.
- **Deps/integration/risk/study:** Basic X11 configure-request placement contract.

