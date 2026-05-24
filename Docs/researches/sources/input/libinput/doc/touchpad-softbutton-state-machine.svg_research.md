# Research: sources/input/libinput/doc/touchpad-softbutton-state-machine.svg

Source group: `group-022652-8e1e23661c08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/doc/touchpad-gestures-state-machine.svg`

- **Purpose:** High-level state machine for libinput touchpad gesture recognition, from initial contact (`NONE`) through hold, pointer motion, scroll, swipe, pinch, and return/reset paths.
- **Important symbols/configuration:**  
  - Core states/events: `NONE`, `UNKNOWN`, `HOLD`, `HOLD_AND_MOTION`, `POINTER_MOTION`, `SCROLL`, `SWIPE`, `PINCH`, plus `*_BEGIN`, `*_UPDATE`, `*_END`, `HOLD_TIMEOUT`, `RESET`.  
  - Decision nodes include `Gestures enabled?`, `Finger up?`, `Motion detected?`, `Number of fingers?`, `Gesture type?`, `Was pinch?`, motion vs hold threshold checks.  
  - Explicit timers: **hold timer** and **debounce timer**.
- **Dependencies:** SVG output from diagrams.net (`mxfile` metadata embedded), heavy use of `foreignObject` text blocks, and SVG viewer support for those elements.
- **Integration role:** Serves as behavioral contract/documentation for touchpad gesture logic in libinput (gesture classification, transitions, cancellation, debounce behavior, and emitted logical events like axis/pointer/gesture begin-end).
- **Risks:**  
  - Diagram/code drift risk (complex branching and special cases).  
  - Rendering portability risk (`foreignObject` text may fail; file itself includes fallback warning).  
  - One visible encoded-text artifact in labels suggests export corruption/noise, making some paths harder to read.
- **Study notes:**  
  - There is a dedicated **debounce finger logic** subgraph: finger-count changes can be ignored temporarily or cancel the current gesture.  
  - Scroll can transition into pinch (explicit note about initial misclassification tolerance).  
  - Reset-to-`NONE` is widely reachable, so cancellation/end semantics are central.

## `sources/input/libinput/doc/touchpad-softbutton-state-machine.svg`

- **Purpose:** Documents clickpad softbutton touch-state transitions and button-resolution flow, including top/software button behavior and click pending handling.
- **Important symbols/configuration:**  
  - Touch states: `NONE`, `BOTTOM`, `AREA`, `TOP_NEW`, `TOP`, `IGNORE`, `TOP_TO_IGNORE`.  
  - Triggers/conditions: `finger in top/bottom/area`, `finger up`, `enter timeout`, `leave timeout`, `phys button press`, zone checks.  
  - Button resolution symbols: `BTN_LEFT`, `BTN_RIGHT`, `BTN_MIDDLE`, `buttons.click_pend`, `buttons.active`, `buttons.active_is_top`, `BUTTON_PRESSED`, `BUTTON_RELEASED`.  
  - Function flow explicitly labeled for `tp_post_softbutton_buttons()` and `tp_notify_softbutton(button, is_top, state)`.
- **Dependencies:** Plain SVG primitives with embedded text; logically depends on runtime touch classification (touch zones and per-touch states) and button bookkeeping fields.
- **Integration role:** Bridges per-touch zone state machine with final button event emission; determines which logical button is active and when press/release notifications are sent.
- **Risks:**  
  - Multiple concurrent-touch predicates and pending-click gates are easy to misread/implement incorrectly.  
  - Timeout-driven transitions (`TOP_NEW`, `TOP_TO_IGNORE`, `IGNORE`) can cause subtle race/ordering bugs if implementation diverges.  
  - `current/old` bitmask gate (`& 0x01`) is compact but opaque without surrounding code context.
- **Study notes:**  
  - The red subgraph is effectively a post-processing pipeline after touch-state updates.  
  - `click_pend` acts as a guard against premature state emission.  
  - Top-area handling is intentionally conservative (enter/leave timeouts) to avoid accidental button-role switches.

