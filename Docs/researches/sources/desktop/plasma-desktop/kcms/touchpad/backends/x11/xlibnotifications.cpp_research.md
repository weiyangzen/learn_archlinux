# Research: sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xlibnotifications.cpp

Source group: `group-011922-d358b8838d27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/c_ptr.h`
- **Purpose:** Tiny RAII deleter (`CDeleter`) for memory that must be released with `free()`, used with smart pointers around C/XCB replies.
- **Important symbols/config:** `CDeleter::operator()(T *ptr)` calls `free(ptr)` if non-null.
- **Dependencies:** C allocator semantics (`free`); no Qt/X11 coupling here.
- **Integration role:** Shared utility for X11/XCB code paths that receive heap buffers from C APIs.
- **Risks:** Type-generic deleter can be misused on non-`malloc` memory if called in the wrong context.
- **Study notes:** Contrast with `XDeleter` (`XFree`) to track which API allocates which buffer.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/libinputtouchpad.cpp`
- **Purpose:** Implements X11/libinput-backed touchpad model: capability discovery, load/save/defaults, dirty-checking, and property IO via `XlibTouchpad`.
- **Important symbols/config:**
  - `libinputProperties[]`: central mapping from logical setting names to XI/libinput property atoms, type, bounds, bit/offset.
  - `maskBtns(...)`: maps XI button labels to `Qt::MouseButtons`.
  - `valueLoader`/`valueWriter`: bridge runtime X11 property values with per-device config (`touchpadxlibinputrc`).
  - Constructor eagerly loads “supports/default” values for constant-like Q_PROPERTY exposure.
- **Dependencies:** Qt (`QVariant`, `QSet`, logging), KDE config (`KSharedConfig`), XInput2 (`XIQueryDevice`, class parsing), libinput/xserver property names.
- **Integration role:** Concrete touchpad backend object selected by `XlibBackend`; exposes state consumed by KCM/UI and writes to both live XI properties and persistent config.
- **Risks:**
  - `defaults()` has `m_lrmTapButtonMap.set(m_lrmTapButtonMap);` which appears self-referential (likely intended default member).
  - `save()` logs aggregated write failures but still calls `flush()`, so partial failures may still push other changes.
  - Finger-count fallback is heuristic when device reports no touch class.
- **Study notes:** `enabled` is inverted relative to UI semantics (`isEnabled`/`setEnabled` in header), and many “supports*” are derived from property availability or specific bit offsets.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/libinputtouchpad.h`
- **Purpose:** Declares `LibinputTouchpad` as dual-inheritance adapter (`LibinputCommon` + `XlibTouchpad`) and exposes capability/state APIs expected by higher layers.
- **Important symbols/config:**
  - Overrides for lifecycle (`load/save/defaults/isSaveNeeded`) and state accessors.
  - Inverted enabled semantics: `isEnabled()` returns `!m_enabled.val`, `setEnabled(bool)` stores negated value.
  - `setLmrTapButtonMap(bool)` toggles paired map props (`lrm` vs `lmr`).
- **Dependencies:** `libinputcommon` property wrappers (`Prop<T>`), X11 property backend, KConfig.
- **Integration role:** Public contract boundary between backend internals and generic touchpad backend interface.
- **Risks:** Inline logic embeds non-obvious inversions/two-prop coupling; callers must not assume direct bool mapping.
- **Study notes:** Capability methods use either `.val` or `.avail`; this distinction matters for unavailable properties vs false values.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/listdevices.cpp`
- **Purpose:** Standalone debug utility printing XInput device name/type/use.
- **Important symbols/config:** `XListInputDevices`, `XGetAtomName`, switch over `devices[i].use`.
- **Dependencies:** Xlib + XInput (legacy XI1 API), C++ iostream.
- **Integration role:** Not runtime backend code; diagnostic helper for manual environment inspection.
- **Risks:** No null-check for `XOpenDisplay`; can crash/fail noisily if no display.
- **Study notes:** Useful to confirm device classification before debugging `findTouchpad()` behavior.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/propertyinfo.cpp`
- **Purpose:** Wraps XI2 property fetch/mutate and typed view decoding (byte/int/float) for a device property.
- **Important symbols/config:**
  - `XDeleter` + `std::shared_ptr<unsigned char>` own XI property buffer (`XFree`).
  - Constructor calls `XIGetProperty` and sets one or more typed pointers (`b`, `i`, `f`) based on `format`/`type`.
  - `value(offset)` returns `QVariant` from current typed view.
  - `set()` writes whole property back via `XIChangeProperty`.
- **Dependencies:** XInput2, X atoms (`XA_INTEGER`, `XA_CARDINAL`), Qt `QVariant`.
- **Integration role:** Core low-level property representation used by `XlibTouchpad::getDevProperty`, `getParameter`, `setParameter`.
- **Risks:** Assumes format/type combinations match expected casts; whole-buffer replacement on `set()` can overwrite concurrent external changes.
- **Study notes:** `value()` sequentially checks `b/i/f`; only one is expected to be set in valid cases.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/propertyinfo.h`
- **Purpose:** Declares `PropertyInfo` data structure and API for typed XI property access.
- **Important symbols/config:** raw metadata (`type`, `format`, `nitems`), decoded pointers (`f/i/b`), and device/property identifiers (`display`, `device`, `prop`).
- **Dependencies:** Qt X11 extras private header, X11 atom types, C++ memory.
- **Integration role:** Shared type between touchpad property cache and X11 read/write routines.
- **Risks:** Holds raw typed pointers into shared-owned `data`; lifetime is safe only while `data` remains alive.
- **Study notes:** `XDeleter` is declared here and defined in `.cpp`, separate from `CDeleter`.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xcbatom.cpp`
- **Purpose:** Lazy wrapper around XCB atom interning and reply ownership.
- **Important symbols/config:**
  - `intern(...)` stores cookie from `xcb_intern_atom`.
  - `atom()` resolves cookie once (`m_fetched`), caches `xcb_intern_atom_reply_t*`.
  - Destructor frees reply with `std::free`.
- **Dependencies:** XCB atom APIs, C stdlib/string.
- **Integration role:** Used broadly to avoid repeated atom lookup and to delay blocking reply fetch until needed.
- **Risks:** Re-calling `intern()` after fetch does not reset old reply/fetched state here; usage must avoid stale state patterns.
- **Study notes:** Conversion operator allows implicit use where `xcb_atom_t` is required.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xcbatom.h`
- **Purpose:** Interface for the atom wrapper class.
- **Important symbols/config:** `atom()`, `intern(...)`, implicit `operator xcb_atom_t()`.
- **Dependencies:** XCB headers only.
- **Integration role:** Utility abstraction consumed by backend/device/event code for atom management.
- **Risks:** Copy disabled via private copy ctor/assignment (pre-C++11 style); avoid accidental value copying assumptions.
- **Study notes:** Default `onlyIfExists=true` biases lookups toward existing atoms.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xlibbackend.cpp`
- **Purpose:** Top-level X11 touchpad backend orchestration: X connection, touchpad discovery, mode selection, lifecycle forwarding, and hotplug/property event reactions.
- **Important symbols/config:**
  - `initialize()` factory returns null if display unavailable.
  - `findTouchpad()` scans XI devices of type `XI_TOUCHPAD`, then checks for libinput-identifying property; sets mode `XLibinput`.
  - Error strings localized via `i18n(...)`.
  - Event handlers: `propertyChanged`, `touchpadDetached`, `devicePlugged`.
- **Dependencies:** Qt/KDE, Xlib/XInput/XInput2/XCB bridge, compile-time `HAVE_XORGLIBINPUT`.
- **Integration role:** Entry point implementing `TouchpadBackend` contract; owns one `LibinputTouchpad` and optional `XlibNotifications`.
- **Risks:**
  - Single-device model (`deviceCount` max 1) may not represent multi-touchpad setups.
  - Commented workaround indicates missed notification edge (`touchpadStateChanged` emitted manually after suspend toggle).
- **Study notes:** Atom matching strategy combines device type atom and property presence to identify libinput touchpads.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xlibbackend.h`
- **Purpose:** Declares backend class API and ownership model.
- **Important symbols/config:** unique_ptr-managed `Display`, current device, notifications, and cached atoms (`m_enabledAtom`, `m_touchpadAtom`, `m_libinputIdentifierAtom`).
- **Dependencies:** Qt object/signals, XCB/X11 types, backend base classes.
- **Integration role:** Contract surface used by KCM/controller code for load/save/defaults/state watch.
- **Risks:** API implies one active touchpad; future extension would require interface changes.
- **Study notes:** `watchForEvents()` is explicit; caller timing affects whether runtime changes are observed.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xlibnotifications.cpp`
- **Purpose:** Event bridge from XInput2/XCB socket activity to Qt signals for property changes and device hierarchy changes.
- **Important symbols/config:**
  - Builds `QSocketNotifier` from `xcb_get_file_descriptor`.
  - Queries XI extension opcode and sets XI masks (`XI_PropertyEvent` for target device, `XI_HierarchyChanged` for all devices).
  - `processEvent(...)` decodes `XGenericEventCookie` data with RAII helper `XEventDataDeleter`.
- **Dependencies:** Xlib/XCB interop, XI2 protocol structs, Qt signal/slot.
- **Integration role:** Drives backend reactivity (touchpad detach/replug/state-change notifications).
- **Risks:** If XI extension query fails, object remains partially initialized and silent; constructor returns early without explicit error path.
- **Study notes:** Hierarchy handling emits `devicePlugged` for enabled/disabled slave pointers, not just newly added hardware.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xlibnotifications.h`
- **Purpose:** Declares notification object and emitted signals.
- **Important symbols/config:** signals `propertyChanged(xcb_atom_t)`, `devicePlugged(int)`, `touchpadDetached()`.
- **Dependencies:** Qt core/gui headers, X11/XCB types.
- **Integration role:** Observer component consumed by `XlibBackend::watchForEvents`.
- **Risks:** Stores raw `Display*`/connection; assumes display lifetime exceeds notifier lifetime.
- **Study notes:** Slot `processEvents()` drains X event queue (`XPending` loop in implementation).

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xlibtouchpad.cpp`
- **Purpose:** Generic Xlib/XInput property backend for touchpad settings: property discovery/caching, typed get/set, batched flush, suspend toggling.
- **Important symbols/config:**
  - `loadSupportedProperties(...)` pre-interns atoms from `Parameter[]`.
  - `getDevProperty(...)` caches `PropertyInfo` by atom name and validates typed representation.
  - `setParameter(...)` converts QVariant by property backing type and marks property dirty in `m_changed`.
  - `flush()` writes all changed properties and `XFlush`.
- **Dependencies:** Qt containers/types, Xlib-XCB bridge, XI/Xserver property conventions, `PropertyInfo` and `XcbAtom`.
- **Integration role:** Shared mechanics used by `LibinputTouchpad` for all concrete setting reads/writes.
- **Risks:**
  - Cached `PropertyInfo` can become stale if external tools mutate property layout/value between loads.
  - `setSuspended(...)` logic is non-obvious (`if enabled.b && *(enabled.b) == suspend`) and easy to misread/maintain incorrectly.
- **Study notes:** `findParameter` linear scan over sentinel-terminated array; parameter table order and names are authoritative.

### `sources/desktop/plasma-desktop/kcms/touchpad/backends/x11/xlibtouchpad.h`
- **Purpose:** Defines shared parameter schema and abstract Xlib touchpad base class.
- **Important symbols/config:**
  - `ParaType` and `Parameter` describe logical name, allowed range, XI property atom name, data format, and offset.
  - Virtual lifecycle methods are default-false stubs; concrete classes override.
  - Holds atom cache (`m_atoms`), property cache (`m_props`), changed-set (`m_changed`), and parameter list pointer (`m_paramList`).
- **Dependencies:** Qt core types, XCB/X11, local property/atom helpers.
- **Integration role:** Base layer separating generic X11 property handling from libinput-specific policy.
- **Risks:** `m_paramList`/prop-name coupling is runtime-driven; bad table entries fail at runtime, not compile time.
- **Study notes:** `touchpadOffAtom()` is pure virtual to let concrete class define which property represents enabled/disabled state.

