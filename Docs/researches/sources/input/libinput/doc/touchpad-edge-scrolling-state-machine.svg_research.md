# Research: sources/input/libinput/doc/touchpad-edge-scrolling-state-machine.svg

Source group: `group-022651-a86c6660099d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/doc/button-debouncing-state-machine.svg`

- **Purpose:** Visual specification of libinput’s button debouncing behavior, including normal, delayed, and spurious-event handling paths.
- **Important symbols/configuration:**  
  - Entry states called out explicitly: `DISABLED`, `IS_UP`, `IS_DOWN`.  
  - Core runtime states include `IS_UP_WAITING`, `IS_DOWN_WAITING`, `IS_UP_DELAYING`, `IS_DOWN_DELAYING`, and spurious-specific variants like `IS_UP_DETECTING_SPURIOUS`, `IS_DOWN_DETECTING_SPURIOUS`, `IS_UP_DELAYING_SPURIOUS`, `IS_DOWN_DETECTING_SPURIOUS`.  
  - Transition triggers are labeled as `button press`, `button release`, `other button`, `timeout`, `timeout short`.  
  - Side effects are modeled as action nodes: `notify button press/release`, `set timer`, `set short timer`, `enable spurious`.  
  - A decision node `spurious enabled?` branches behavior.
- **Dependencies:** SVG exported from diagrams.net (`mxfile` metadata embedded). Depends on SVG viewer support for `foreignObject` text rendering.
- **Integration role:** Design/maintenance artifact for developers implementing or validating button debouncing logic in libinput; effectively a behavioral contract for state transitions and emitted button events.
- **Risks:**  
  - No explicit legend for color semantics; interpretation relies on convention.  
  - Complexity is high; drift risk between diagram and real code is non-trivial.  
  - Some text may be truncated in limited SVG renderers.
- **Study notes:**  
  - Best read in three passes: entry states, timer-driven paths, then spurious branches.  
  - The key invariant is separation of physical transitions from emitted (`notify`) transitions.

## `sources/input/libinput/doc/button-debouncing-wave-diagram.txt`

- **Purpose:** WaveDrom source encoding concrete timing scenarios for button debouncing (normal, bounce, spurious).
- **Important symbols/configuration:**  
  - Uses WaveDrom `signal` arrays with `physical button`, `application`, and optional `timeouts`.  
  - Scenario groups: `normal button press and release`, `bounce mode`, `spurious mode`.  
  - `current mode` values (`3`, `4`, `5`) are symbolic mode IDs used for plotting.
- **Dependencies:** WaveDrom syntax; intended for paste into `wavedrom.com/editor.html`.
- **Integration role:** Complements the state-machine SVG with temporal examples; useful for testing expectations about when app-visible events are delayed/suppressed.
- **Risks:**  
  - Mode numeric codes are undocumented in-file; mapping depends on external context.  
  - Can become stale if state-machine logic changes but waveform examples are not updated.
- **Study notes:**  
  - Compare `physical button` vs `application` lines first; `timeouts` explains the gap.  
  - Spurious mode examples show suppression of short false transitions.

## `sources/input/libinput/doc/middle-button-emulation.svg`

- **Purpose:** Full state-machine spec for middle-button emulation from left/right button combinations.
- **Important symbols/configuration:**  
  - States include `IDLE`, `LEFT_DOWN`, `RIGHT_DOWN`, `MIDDLE`, `PASSTHROUGH`, `LUP_PENDING`, `RUP_PENDING`, `IGNORE_L`, `IGNORE_R`, `IGNORE_LR`.  
  - Transition inputs include left/right press/release, `timeout`, and `other button event`.  
  - Output action nodes include `BTN_MIDDLE PRESS/RELEASE`, `BTN_LEFT/RIGHT PRESS/RELEASE`, and generic `BTN* event`.
- **Dependencies:** SVG with heavy `foreignObject` text; diagrams.net-style layout.
- **Integration role:** Canonical behavioral reference for how raw left/right streams are translated into middle-click events or passed through unchanged.
- **Risks:**  
  - Very dense graph; high cognitive load and easy misread of rare branches.  
  - Ambiguity from visual-only encoding (no formal transition table in file).  
  - Viewer limitations may hide labels (`[Not supported by viewer]` fallback text appears in some renderers).
- **Study notes:**  
  - Trace two core paths first: “chorded press => middle” and “non-chorded => passthrough.”  
  - Then inspect pending/ignore states to understand race handling around release ordering and timeouts.

## `sources/input/libinput/doc/touchpad-edge-scrolling-state-machine.svg`

- **Purpose:** Documents edge-scrolling state behavior plus post-event emission logic for touchpads.
- **Important symbols/configuration:**  
  - Left state machine states: `NONE`, `EDGE_NEW`, `AREA`, `EDGE`.  
  - On-entry actions include `edge = none`, `threshold = def`, `edge = get_edge()`, `set_timer()`, `set_pointer()`, and later `threshold = 0.01`.  
  - Right-side red flow (for `tp_edge_scroll_post_events()`): checks `dirty?`, `edge == none/right/bottom`, computes `axis`/`delta`, applies `delta < threshold`, emits `notify_axis(...)`, tracks `last_axis`, posts `scroll_event_posted`.
- **Dependencies:** SVG rendering; cross-references internal function naming (`tp_edge_scroll_post_events`) and event variables (`buttons.state`, `old_state`, `last_axis`, `threshold`).
- **Integration role:** Bridges gesture-state transitions and actual axis event posting logic; useful for debugging scroll start/stop and axis selection behavior.
- **Risks:**  
  - Combines two abstraction levels in one file (state machine + procedural flow), which can blur ownership of logic.  
  - Threshold behavior (`def` vs `0.01`) is critical; undocumented rationale in-file.
- **Study notes:**  
  - Treat left and right halves separately, then connect via `scroll_event_posted`/timeout transitions.  
  - Pay attention to `last_axis != -1` branch, which governs axis-stop notifications.

