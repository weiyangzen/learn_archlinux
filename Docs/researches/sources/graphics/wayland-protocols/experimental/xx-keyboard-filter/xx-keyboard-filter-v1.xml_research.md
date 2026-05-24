# Research: sources/graphics/wayland-protocols/experimental/xx-keyboard-filter/xx-keyboard-filter-v1.xml

Source group: `group-022180-a1a89aedc3c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/experimental/xx-keyboard-filter/README`
- **Purpose:** Minimal protocol stub naming this as the “Keyboard filter protocol” and declaring maintainer contact.
- **Important symbols/configuration:** No protocol symbols here; only maintainer metadata (`Dorota Czaplejewicz`).
- **Dependencies:** None stated in this file.
- **Integration role:** Acts as entry metadata for the experimental protocol directory; useful for ownership/escalation.
- **Risks:** Very low technical content; implementers must not rely on README for behavior details.
- **Study notes:** Treat this as pointer metadata; all normative behavior is in the XML spec.

## `sources/graphics/wayland-protocols/experimental/xx-keyboard-filter/xx-keyboard-filter-v1.xml`
- **Purpose:** Defines experimental Wayland protocol `keyboard_filter_experimental_v1` to let an input-method-side client intercept selected keyboard events and either consume or pass them through to the focused text-input surface.
- **Important symbols/configuration:**  
  - Interfaces: `xx_keyboard_filter_v1`, `xx_keyboard_filter_manager_v1`.  
  - Manager request: `bind_to_input_method(keyboard, input_method, surface) -> xx_keyboard_filter_v1`.  
  - Filter requests: `filter(serial, action)`, `unbind`, `destroy`.  
  - Enums/errors:  
    - `xx_keyboard_filter_v1.error.invalid_serial`  
    - `filter_action.consume` / `filter_action.passthrough`  
    - `xx_keyboard_filter_manager_v1.error.already_bound`, `wrong_seat`  
  - Versioning/phase: protocol and interfaces are v1 and explicitly **experimental**; incompatible major changes expected.
- **Dependencies:**  
  - Core Wayland objects: `wl_keyboard`, `wl_surface`.  
  - External protocol object: `xx_input_method_v1`.  
  - Behavioral coupling with text input enablement and input method activation/deactivation semantics.  
  - Notes mention best behavior with compositor-side key repeat (`wl_seat` v10 context).
- **Integration role:**  
  - Compositor binds a specific `wl_keyboard` to an input method and reroutes keyboard events intended for focused text-input surfaces.  
  - Compositor queues intercepted events; client acknowledges oldest pending event via `filter(serial, action)` to enforce in-order decisioning.  
  - `surface` argument is substitution target for `wl_keyboard.enter/leave` on bound keyboard (can be dummy but must outlive input method).
- **Risks:**  
  - **Ordering/serial correctness:** oldest-event processing is mandatory; bad serial handling can desync pipeline.  
  - **Lifecycle hazards:** destruction of bound objects disables filter instance; requests must be ignored except allowed destructor path.  
  - **Seat mismatch/binding conflicts:** must raise `wrong_seat`/`already_bound` correctly.  
  - **Partial filterability:** only events with serial and (currently) `wl_keyboard.key` are filterable; others must effectively passthrough.  
  - **Version-interoperability complexity:** focused client keyboards may be on different protocol versions; compositor must preserve normal per-version behavior.
- **Study notes:**  
  - Model this as a strict FIFO gate in front of text-input keyboard delivery.  
  - Verify three state gates before interception: focused surface, enabled text input, active input method.  
  - Treat `unbind` as immediate stop with unresolved queued events defaulting to passthrough.  
  - Keep explicit tests for repeated serial acceptance, unknown serial erroring, and non-oldest serial ignore behavior.

