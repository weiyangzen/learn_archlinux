# Research: sources/desktop/qtbase/src/platformsupport/input/vxkeyboard/qvxkeyboard_defaultmap_p.h

Source group: `group-014512-72e367769fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/platformsupport/input/vxkeyboard/qvxkeyboard_defaultmap_p.h`
- **Purpose**: Defines the built-in fallback keyboard map and compose table used by `QVxKeyboardHandler` when no external `.qmap` is loaded.
- **Important symbols/config**
  - `QVxKeyboardHandler::s_keymap_default[]`: large static table mapping Linux/Vx keycodes + modifier states to `(unicode, Qt::Key, flags/special)`.
  - `QVxKeyboardHandler::s_keycompose_default[]`: dead-key/compose pairs to composed Unicode output.
  - Uses `QKeyboardMap::Mapping` / `QKeyboardMap::Composing` format from Qt input support internals.
- **Dependencies**: `qnamespace.h`, `qkeyboardmap_p.h`, `qglobal_p.h`; tightly coupled to `processKeycode()` semantics in handler.
- **Integration role**: Baseline US-style mapping and compose behavior; also encodes system actions (console switching, reboot/zap markers) via `special` values interpreted later.
- **Risks**
  - Very large hand-maintained table: regression-prone for locale/layout changes.
  - Private header/internal ABI: may change across Qt versions without compatibility guarantees.
- **Study notes**
  - Modifier matrix entries (`0x00..0x0f`) repeat across letters; flags distinguish letters/modifiers/dead/system behavior.
  - Compose table contains both diacritics and symbol shortcuts (currency/math/punctuation), not only accents.

---

### `sources/desktop/qtbase/src/platformsupport/input/vxkeyboard/qvxkeyboardhandler.cpp`
- **Purpose**: Runtime keyboard device handler for VxWorks evdev; reads key events, resolves keymap/compose logic, and emits Qt key events.
- **Important symbols/config**
  - `QVxKeyboardHandler::create(...)`: opens device, sets `EV_DEV_KBD_KEYCODE_MODE`, parses spec options.
  - Spec parsing supports: `keymap=`, `disable-zap`, `enable-compose`, `repeat-delay=`, `repeat-rate=`, `grab=`.  
    `repeat-delay/rate/grab` are parsed but not applied here.
  - `readKeycode()`: reads `EV_DEV_EVENT`, filters to `EV_DEV_KEY`, forwards to `processKeycode`.
  - `processKeycode(...)`: core state machine (modifiers, locks, dead/compose, system actions, keypad numlock remap, Shift+Tab→Backtab).
  - `loadKeymap()/unloadKeymap()`: switch between external `.qmap` and built-in defaults.
- **Dependencies**
  - Qt core/gui internals: `QSocketNotifier`, `QWindowSystemInterface`, `QGuiApplicationPrivate`, `QInputDeviceManager`.
  - OS/input: `evdevLib.h`, `ioctl`, `qt_safe_open/read`.
  - Data format: `QKeyboardMap` structs and file magic/version validation.
- **Integration role**
  - Bridges raw evdev keycodes into Qt QPA key events.
  - Emits `QKeycodeAction` side-channel for system-level handling (console switch/reboot/etc.).
- **Risks**
  - Parsed options (`repeat-delay`, `repeat-rate`, `grab`) appear unused, which can mislead configuration users.
  - Linear scan over full keymap for every key event; fine for small maps, but still O(n) hot path.
  - `.qmap` allocation lacks hard size guards (relies on file sanity + stream status).
  - `m_do_compose` is forced true after successful `loadKeymap()`, overriding initial compose setting.
- **Study notes**
  - Caps lock handling toggles effective shift for letter mappings only.
  - `nativecode + 8` is intentionally passed to Qt event pipeline.
  - System/zap keys are consumed (`skip = true`) and not forwarded as regular key events.

---

### `sources/desktop/qtbase/src/platformsupport/input/vxkeyboard/qvxkeyboardhandler_p.h`
- **Purpose**: Private class/interface definition for keyboard handler, plus serialization helpers for keyboard map records.
- **Important symbols/config**
  - `QVxKeyboardHandler` members: device FD, notifier, modifier/lock/dead-key state, active keymap pointers/sizes.
  - `toQtModifiers(quint8)`: translates internal modifier bitmask to `Qt::KeyboardModifiers`.
  - `QVxKeyboardMap` namespace: file magic (`'QMAP'`), mapping/compose structs, flag/system/modifier enums, stream operators.
- **Dependencies**: Qt private input support (`qfdcontainer_p.h`, `qkeyboardmap_p.h`, `qkeycodeaction_p.h`), `QObject`, `QDataStream`.
- **Integration role**: Contract used by manager and implementation; defines lifecycle and key translation API.
- **Risks**
  - Uses both `QVxKeyboardMap` definitions and `QKeyboardMap` types elsewhere; dual schema can cause maintenance drift/confusion.
  - Private header warning applies: no API/ABI stability.
- **Study notes**
  - `m_locks[3]` indexes map to Caps/Num/Scroll lock logic in `.cpp`.
  - `switchLang()` toggles `m_langLock`, used to XOR AltGr behavior during mapping selection.

---

### `sources/desktop/qtbase/src/platformsupport/input/vxkeyboard/qvxkeyboardmanager.cpp`
- **Purpose**: Manages multiple keyboard handlers, device discovery, and runtime keymap/language switching.
- **Important symbols/config**
  - Constructor sources spec from env `QT_QPA_VXEVDEV_KEYBOARD_PARAMETERS`, falling back to plugin specification.
  - Uses `QEvdevUtil::parseSpecification` to split device list + remaining spec.
  - `addKeyboard/removeKeyboard` maintain `DeviceHandlerList`.
  - `loadKeymap(file)`: updates all active handlers; empty string restores built-in or spec-provided keymap.
  - `switchLang()`: propagates language toggle to all handlers.
- **Dependencies**
  - `QDeviceDiscovery` for hotplug detection.
  - `QInputDeviceManagerPrivate` for keyboard count updates.
  - `QVxKeyboardHandler` creation and state APIs.
- **Integration role**
  - Plugin-level orchestrator between device discovery and per-device key event translation.
  - Keeps Qt’s global input device count in sync.
- **Risks**
  - If handler creation fails, behavior is warning-only; no retry/backoff policy.
  - Keymap reload is best-effort per device; partial failure handling is minimal.
- **Study notes**
  - Supports explicit device list and auto-discovery fallback.
  - Env var has precedence over constructor `specification`, useful for runtime override/debug.

---

### `sources/desktop/qtbase/src/platformsupport/input/vxkeyboard/qvxkeyboardmanager_p.h`
- **Purpose**: Private declaration of the manager class coordinating multiple Vx keyboard handlers.
- **Important symbols/config**
  - Core members: `m_spec`, `m_keyboards` (`DeviceHandlerList<QVxKeyboardHandler>`), `m_defaultKeymapFile`.
  - Public control methods: `loadKeymap`, `switchLang`, `addKeyboard`, `removeKeyboard`.
- **Dependencies**: `qvxkeyboardhandler_p.h`, Qt input support device list, Qt device discovery private API.
- **Integration role**: Header contract for the Vx keyboard input plugin manager implementation.
- **Risks**
  - Purely private/internal type; downstream code should not rely on stability.
- **Study notes**
  - `updateDeviceCount()` is private and central for keeping QPA input state accurate after add/remove.

