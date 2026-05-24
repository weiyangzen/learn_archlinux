# Research: sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_method_context_v1.cpp

Source group: `group-022584-25e1ce5f5b1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/CMakeLists.txt`
- **Purpose:** Builds the Wayland input-method wrapper library for fcitx5.
- **Important symbols/config:** `ecm_add_wayland_client_protocol(...)` generates client bindings from `input-method-unstable-v1.xml`; `Fcitx5WaylandInputMethod` is a `STATIC` lib with `POSITION_INDEPENDENT_CODE ON`; exported alias `Fcitx5::Wayland::InputMethod`.
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, and KDE ECM codegen tooling.
- **Integration role:** Central build unit packaging generated protocol code plus handwritten wrappers (`zwp_input_method_*`, `zwp_input_panel_*`) for upstream use.
- **Risks:** Relies on unstable protocol XML path/version (`unstable/...-v1`); build portability depends on correct `WAYLAND_PROTOCOLS_PKGDATADIR`.
- **Study notes:** Check consumers of `Fcitx5::Wayland::InputMethod` to confirm static-link expectations and ABI boundaries.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_method_context_v1.cpp`
- **Purpose:** Implements runtime behavior of `ZwpInputMethodContextV1`, including event listener wiring and protocol request forwarding.
- **Important symbols/config:** Static `listener` maps Wayland callbacks (`surrounding_text`, `reset`, `content_type`, etc.) to `fcitx::Signal` emitters; constructor sets Wayland `user_data` and adds listener.
- **Dependencies:** Generated protocol C API, `WlKeyboard` wrapper (`grabKeyboard()`), assertions for wrapper/raw object identity checks.
- **Integration role:** Main per-focus input context bridge between compositor events and fcitx-side handlers; also sends commit/preedit/key/modifier/language requests back to compositor.
- **Risks:** `grabKeyboard()` returns heap object via raw pointer (ownership must be handled externally); callback path assumes valid `user_data`; destructor version branch is effectively always `>=1` for this interface version.
- **Study notes:** Trace who owns/deletes context and grabbed keyboard objects; verify signal subscribers enforce serial/state ordering.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_method_context_v1.h`
- **Purpose:** Declares RAII-style C++ wrapper for `zwp_input_method_context_v1`.
- **Important symbols/config:** `UniqueCPtr<zwp_input_method_context_v1, &destructor> data_`; fixed `version = 1`; signal accessors (`surroundingText`, `reset`, `contentType`, `invokeAction`, `commitState`, `preferredLanguage`); `rawPointer(...)` helper.
- **Dependencies:** Wayland client/util headers, generated protocol header, `fcitx-utils` (`misc.h`, `signals.h`), forward-declared `WlKeyboard`.
- **Integration role:** Type-safe boundary object used by higher-level fcitx Wayland code to avoid direct C API handling.
- **Risks:** Move disabled; APIs expose raw pointers and `void *userData_`, so lifecycle/type safety is external responsibility.
- **Study notes:** Compare wrapper conventions with other fcitx-wayland classes for consistent ownership and signal connection patterns.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_method_v1.cpp`
- **Purpose:** Implements top-level input-method object wrapper event handling.
- **Important symbols/config:** Listener handles `activate`/`deactivate`; `activate` allocates `new ZwpInputMethodContextV1(id)` and emits; `deactivate` fetches wrapper from Wayland `user_data`.
- **Dependencies:** Generated protocol API, `ZwpInputMethodContextV1` wrapper.
- **Integration role:** Entry point for session/context lifecycle from compositor into fcitx.
- **Risks:** Ownership of newly allocated context is not resolved here; `deactivate` depends on previously set context `user_data` being intact.
- **Study notes:** Inspect downstream signal handlers to confirm who frees `ZwpInputMethodContextV1` and when.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_method_v1.h`
- **Purpose:** Declares wrapper for `zwp_input_method_v1`.
- **Important symbols/config:** Signals `activate` and `deactivate` with `ZwpInputMethodContextV1 *`; RAII `UniqueCPtr`; `rawPointer(...)`.
- **Dependencies:** Wayland headers, generated protocol header, fcitx utils/signals.
- **Integration role:** Represents compositor-provided input-method global and dispatches context lifecycle to application code.
- **Risks:** Raw pointer signal payloads require strict lifetime discipline across subscribers.
- **Study notes:** Validate if signal subscribers may retain context pointers past deactivation.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_panel_surface_v1.cpp`
- **Purpose:** Implements operations for input panel surface positioning/mode.
- **Important symbols/config:** `setToplevel(WlOutput*, position)` and `setOverlayPanel()` directly forward to protocol requests.
- **Dependencies:** Generated protocol API, `WlOutput` wrapper.
- **Integration role:** Controls IME panel placement behavior relative to outputs/compositor policy.
- **Risks:** No local validation of `output` or `position`; behavior correctness depends on caller/compositor contract.
- **Study notes:** Check protocol enum expectations for `position` at call sites.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_panel_surface_v1.h`
- **Purpose:** Declares wrapper for `zwp_input_panel_surface_v1`.
- **Important symbols/config:** RAII `UniqueCPtr`, fixed protocol version constant, methods `setToplevel`/`setOverlayPanel`, `rawPointer(...)`.
- **Dependencies:** Wayland + generated input-method protocol headers, `fcitx-utils/misc.h`, forward-declared `WlOutput`.
- **Integration role:** Thin typed wrapper used by panel manager code to configure visual surface behavior.
- **Risks:** Minimal abstraction; misuse of parameters is not guarded.
- **Study notes:** Confirm whether higher layers abstract `position` constants to avoid magic numbers.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_panel_v1.cpp`
- **Purpose:** Implements input panel global wrapper methods.
- **Important symbols/config:** `getInputPanelSurface(WlSurface*)` returns `new ZwpInputPanelSurfaceV1(...)`.
- **Dependencies:** Generated protocol API, `WlSurface` and `ZwpInputPanelSurfaceV1` wrappers.
- **Integration role:** Factory bridge from generic Wayland surface to input-panel-specific surface object.
- **Risks:** Returned raw pointer implies manual ownership; null/invalid `surface` handling is delegated to protocol/caller.
- **Study notes:** Trace deletion path for created `ZwpInputPanelSurfaceV1` objects.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method/zwp_input_panel_v1.h`
- **Purpose:** Declares wrapper for `zwp_input_panel_v1`.
- **Important symbols/config:** Single creation API `getInputPanelSurface`; RAII handle via `UniqueCPtr`; `rawPointer(...)`.
- **Dependencies:** Wayland headers, generated protocol header, forward declarations for `WlSurface` and `ZwpInputPanelSurfaceV1`.
- **Integration role:** Lightweight object representing compositor input-panel interface and surface specialization entrypoint.
- **Risks:** API exposes raw pointers without ownership annotation.
- **Study notes:** Cross-check with coding conventions elsewhere in repo for ownership docs (`std::unique_ptr` vs raw pointer patterns).

