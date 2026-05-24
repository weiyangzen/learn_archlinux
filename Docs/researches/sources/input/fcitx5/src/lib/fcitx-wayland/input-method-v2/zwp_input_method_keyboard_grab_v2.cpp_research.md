# Research: sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_method_keyboard_grab_v2.cpp

Source group: `group-022585-32c4c7bb86ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/CMakeLists.txt`
- **Purpose:** Builds the Wayland Input Method V2 wrapper library and generates client protocol sources from XML specs.
- **Important symbols/configuration:** `ecm_add_wayland_client_protocol`, `WAYLAND_IM_V2_PROTOCOL_SRCS`, `FCITX_WAYLAND_INPUTMETHOD_V2_SOURCES`, static target `Fcitx5WaylandInputMethodV2`, alias `Fcitx5::Wayland::InputMethodV2`, `POSITION_INDEPENDENT_CODE ON`.
- **Dependencies:** Wayland protocol XML files; link deps `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`.
- **Integration role:** Aggregation point for all `zwp_*` wrappers plus generated protocol C stubs/headers.
- **Risks:** Uses unstable protocols; API churn in XML can break generated code. Static lib ownership/lifetime behavior is pushed to consumers.
- **Study notes:** Track generated files in build dir; wrappers are thin RAII adapters over generated C API.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/input-method-unstable-v2.xml`
- **Purpose:** Defines unstable Wayland input method v2 protocol (IME activation, preedit/commit flow, popup, keyboard grab, manager).
- **Important symbols/configuration:** Interfaces `zwp_input_method_v2`, `zwp_input_popup_surface_v2`, `zwp_input_method_keyboard_grab_v2`, `zwp_input_method_manager_v2`; double-buffered state model; `done` and `commit(serial)` sequencing.
- **Dependencies:** References `wl_surface`, `wl_seat`, `wl_keyboard` enums, `zwp_text_input_v3` enums.
- **Integration role:** Source of generated client protocol APIs consumed by C++ wrappers.
- **Risks:** Explicitly experimental/unstable; strict ordering/serial semantics can cause ignored state if mismatched; message text size caps (4000 bytes).
- **Study notes:** Understand two buffering domains: compositor->IME (`done`) vs IME->text-input (`commit`); seat uniqueness constraints matter.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/virtual-keyboard-unstable-v1.xml`
- **Purpose:** Defines virtual keyboard protocol for emulating physical key input.
- **Important symbols/configuration:** `zwp_virtual_keyboard_v1`, `zwp_virtual_keyboard_manager_v1`; requests `keymap`, `key`, `modifiers`, `create_virtual_keyboard`; errors `no_keymap`, `unauthorized`.
- **Dependencies:** `wl_seat` and keyboard state/keymap conventions.
- **Integration role:** Generated API used by virtual keyboard wrapper classes.
- **Risks:** Security/authorization concerns handled by compositor; keymap must be set before key/modifier requests.
- **Study notes:** Complements input-method protocol for IMEs that inject low-level key events.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_method_keyboard_grab_v2.cpp`
- **Purpose:** Implements event listener plumbing for keyboard-grab wrapper.
- **Important symbols/configuration:** Static `listener` dispatches `keymap`, `key`, `modifiers`, `repeat_info` into `fcitx::Signal`s; constructor sets user data and listener; `destructor` chooses `release` for v1+.
- **Dependencies:** Generated `wayland-input-method-unstable-v2-client-protocol.h`; `assert`.
- **Integration role:** Converts raw Wayland callback API to signal-based C++ API.
- **Risks:** Callback `assert(*obj == wldata)` only active in debug; consumers must handle FD from `keymap` correctly.
- **Study notes:** `release` vs `destroy` branch is version-aware lifetime management.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_method_keyboard_grab_v2.h`
- **Purpose:** Declares RAII wrapper for `zwp_input_method_keyboard_grab_v2`.
- **Important symbols/configuration:** `UniqueCPtr<..., &destructor>`, interface metadata constants, signal accessors `keymap/key/modifiers/repeatInfo`, `rawPointer`.
- **Dependencies:** `fcitx-utils/misc.h`, `fcitx-utils/signals.h`, Wayland client/util headers, generated protocol header.
- **Integration role:** Public typed surface used by higher-level input method logic.
- **Risks:** Move disabled; ownership returned from factory methods is raw pointer, so caller must eventually delete wrapper.
- **Study notes:** Wrapper exposes both generic `userData` and typed signals, following pattern across this directory.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_method_manager_v2.cpp`
- **Purpose:** Implements manager wrapper constructor/destructor and `getInputMethod`.
- **Important symbols/configuration:** `getInputMethod(WlSeat*)` allocates `new ZwpInputMethodV2(...)`; destructor calls `zwp_input_method_manager_v2_destroy` for v1+.
- **Dependencies:** `wl_seat.h`, `zwp_input_method_v2.h`, generated protocol header.
- **Integration role:** Entry point from seat to IME object creation.
- **Risks:** Heap allocation returned as raw pointer; no guard for null seat/raw pointer.
- **Study notes:** Version branch currently trivial because protocol version constant is 1.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_method_manager_v2.h`
- **Purpose:** Declares input method manager RAII wrapper.
- **Important symbols/configuration:** Interface constants, `getInputMethod`, `UniqueCPtr`, `userData`, `rawPointer`.
- **Dependencies:** Generated input-method protocol header, Wayland headers.
- **Integration role:** Consumed by registry/global binding layer to spawn per-seat IME wrappers.
- **Risks:** Non-copy/non-movable design enforces single owner but shifts lifecycle coordination to pointers around it.
- **Study notes:** API shape mirrors other `zwp_*_manager_*` wrappers in fcitx-wayland.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_method_v2.cpp`
- **Purpose:** Implements core IME wrapper: event callbacks and protocol requests.
- **Important symbols/configuration:** Listener for `activate/deactivate/surrounding_text/text_change_cause/content_type/done/unavailable`; request methods `commitString`, `setPreeditString`, `deleteSurroundingText`, `commit`; factories `getInputPopupSurface`, `grabKeyboard`.
- **Dependencies:** Generated protocol header, `wl_surface.h`, popup/keyboard wrapper headers, `assert`.
- **Integration role:** Central bridge between compositor text-input state and fcitx IME behavior.
- **Risks:** Serial correctness for `commit` is caller responsibility; object factories allocate raw pointers; callback validity relies on object lifetime.
- **Study notes:** This file maps almost 1:1 to XML protocol semantics, so protocol doc is the behavior source of truth.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_method_v2.h`
- **Purpose:** Declares core input-method-v2 wrapper API.
- **Important symbols/configuration:** Request methods and signal accessors; interface constants; `UniqueCPtr`; `rawPointer`.
- **Dependencies:** `fcitx-utils/signals.h`, generated protocol header, Wayland headers.
- **Integration role:** Main class higher layers subscribe to for IME activation/context updates and use to send preedit/commit operations.
- **Risks:** Methods accept raw C strings and primitive ints; validation (length/encoding/serial) not enforced here.
- **Study notes:** Event-signal naming closely matches protocol event names, easing cross-reference to XML.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_popup_surface_v2.cpp`
- **Purpose:** Implements popup-surface listener wiring.
- **Important symbols/configuration:** Listener handles `text_input_rectangle`; constructor registers listener; destructor destroys object for v1+.
- **Dependencies:** Generated input-method protocol header, `assert`.
- **Integration role:** Supplies IME UI placement hints from compositor.
- **Risks:** Coordinates are hints; no policy/validation here for geometry sanity.
- **Study notes:** Minimal wrapper, single event surface-role interface.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_input_popup_surface_v2.h`
- **Purpose:** Declares popup-surface RAII wrapper.
- **Important symbols/configuration:** `textInputRectangle()` signal, interface constants, `UniqueCPtr`, `rawPointer`.
- **Dependencies:** `fcitx-utils/signals.h`, generated protocol header, Wayland headers.
- **Integration role:** Exposes popup anchor rectangle updates to IME candidate window logic.
- **Risks:** No explicit sync helpers; consumers must coordinate with frame/lifecycle externally.
- **Study notes:** Same wrapper pattern as other classes: userData + signal + unique C handle.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_virtual_keyboard_manager_v1.cpp`
- **Purpose:** Implements virtual keyboard manager wrapper and keyboard creation.
- **Important symbols/configuration:** `createVirtualKeyboard(WlSeat*)` allocates `new ZwpVirtualKeyboardV1`; destructor unconditionally calls destroy.
- **Dependencies:** `wl_seat.h`, `zwp_virtual_keyboard_v1.h`.
- **Integration role:** Factory path for sending synthetic key events via compositor.
- **Risks:** Raw-pointer ownership; no authorization/error handling at wrapper level (protocol may reject unauthorized clients).
- **Study notes:** Destructor has extra block/`return` style but behavior is straightforward.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_virtual_keyboard_manager_v1.h`
- **Purpose:** Declares virtual keyboard manager wrapper.
- **Important symbols/configuration:** interface constants, `createVirtualKeyboard`, `UniqueCPtr`, `rawPointer`.
- **Dependencies:** `fcitx-utils/signals.h` (included but not used directly here), generated virtual-keyboard protocol header.
- **Integration role:** Manager object bound from compositor global to create per-seat virtual keyboards.
- **Risks:** Include guard lacks `_H_` suffix consistency with other files; stylistic inconsistency may affect maintainability, not runtime.
- **Study notes:** Uses `typedef` instead of `using`; mixed style vs other wrappers.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_virtual_keyboard_v1.cpp`
- **Purpose:** Implements virtual keyboard request wrappers.
- **Important symbols/configuration:** Methods `keymap`, `key`, `modifiers`; destructor destroys for v1+.
- **Dependencies:** Generated virtual-keyboard protocol header via class header.
- **Integration role:** Outbound event sender for low-level keyboard emulation.
- **Risks:** Caller must send keymap first and manage FD lifecycle/timestamps; wrapper does not enforce sequencing.
- **Study notes:** Thin pass-through methods intentionally keep protocol behavior unabstracted.

### `sources/input/fcitx5/src/lib/fcitx-wayland/input-method-v2/zwp_virtual_keyboard_v1.h`
- **Purpose:** Declares RAII wrapper for `zwp_virtual_keyboard_v1`.
- **Important symbols/configuration:** Request methods; interface constants; `UniqueCPtr`; `rawPointer`; userData accessors.
- **Dependencies:** Wayland client headers, generated virtual-keyboard protocol header, `fcitx-utils/signals.h` (not directly used).
- **Integration role:** Object used by IME or related components to emit virtual keyboard events.
- **Risks:** API exposes only raw protocol primitives; misuse can trigger compositor protocol errors.
- **Study notes:** Similar lifetime/ownership pattern as other wrappers, but no event listener since interface is request-only here.

