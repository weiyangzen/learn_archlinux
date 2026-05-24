# Research: sources/desktop/qtbase/src/platformsupport/input/evdevkeyboard/qevdevkeyboard_defaultmap_p.h

Source group: `group-014504-1be1ab975f1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevkeyboard/qevdevkeyboard_defaultmap_p.h`

**Purpose**
- Private built-in fallback keymap/composition data for evdev keyboards when no external `.qmap` is loaded.
- Defines two static arrays used by `QEvdevKeyboardHandler`: `s_keymap_default` and `s_keycompose_default`.

**Important symbols/configuration**
- `QEvdevKeyboardHandler::s_keymap_default[]`:
  - Maps Linux/FreeBSD evdev keycodes to `(unicode, Qt::Key, modifier-combo, flags, special-action)`.
  - Includes alphanumerics, function keys, keypad, lock keys, media keys, TV remote-like keys (`KEY_RED`, `KEY_CHANNELUP`, etc.).
- `QEvdevKeyboardHandler::s_keycompose_default[]`:
  - Dead-key / Compose sequences: `(first, second) -> result unicode`.
- Platform include switch:
  - `#ifdef Q_OS_FREEBSD` uses `<dev/evdev/input.h>`, else `<linux/input.h>` for `KEY_*` constants.

**Dependencies**
- `qkeyboardmap_p.h` for `QKeyboardMap::Mapping`/`Composing`.
- `qnamespace.h` and Qt key enums (`Qt::Key_*`).

**Integration role**
- Included directly inside `qevdevkeyboardhandler.cpp` (not namespaced in this header by design).
- Activated by `unloadKeymap()` as the default runtime mapping.

**Risks**
- Large static table is hard to audit; mistakes in one tuple silently alter behavior.
- Locale/layout bias: fallback is effectively US-centric with limited compose coverage.
- Numeric magic values in tuples are non-self-describing and maintenance-heavy.

**Study notes**
- Field meanings are confirmed by handler usage: `keycode`, `unicode`, `qtcode`, `modifiers`, `flags`, `special`.
- Good anchor for understanding lock/modifier behavior and system-action keys in `processKeycode()`.

---

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevkeyboard/qevdevkeyboardhandler.cpp`

**Purpose**
- Core evdev keyboard runtime: open device, read `input_event`s, map keycodes, track modifier/lock/compose state, emit Qt key events.

**Important symbols/configuration**
- Logging categories: `qLcEvdevKey`, `qLcEvdevKeyMap`.
- `create(device, specification, defaultKeymapFile)` parses `specification` options:
  - `keymap=...`, `disable-zap`, `enable-compose`, `repeat-delay=`, `repeat-rate=`, `grab=`.
- Device setup:
  - `qt_safe_open(... O_RDWR/O_RDONLY | O_NDELAY)`, optional `EVIOCGRAB`, `EVIOCSREP`.
- Event loop:
  - `readKeycode()` reads batched `input_event[32]`, filters `EV_KEY`, dispatches to `processKeycode()`.
- Mapping/logic:
  - `processKeycode()` resolves plain+modifier mapping, handles:
    - modifiers (`IsModifier`)
    - locks (caps/num/scroll)
    - system actions (`SystemZap`, console switching, reboot action)
    - compose/dead keys
    - numpad remap when NumLock off
    - `Shift+Tab -> Backtab`
  - Emits through `QWindowSystemInterface::handleExtendedKeyEvent(...)`.

**Dependencies**
- Qt core/gui internals: `QGuiApplicationPrivate`, `QInputDeviceManager`, `QWindowSystemInterface`.
- Input support internals: `QKeyboardMap`, `QKeycodeAction`, `QFdContainer`.
- OS input ABI: `linux/input.h` or `dev/evdev/input.h`, ioctl constants (`EVIOCGRAB`, `EVIOCGLED`, etc.).
- Optional webOS output mapping (`QOutputMapping`) behind `#ifdef Q_OS_WEBOS`.

**Integration role**
- Per-device worker used by `QEvdevKeyboardManager`.
- Converts low-level evdev stream into Qt QPA key events and lock LED side effects.

**Risks**
- Per-event linear scan over full keymap (`O(n)`): acceptable for small maps but inefficient for huge custom maps.
- `.qmap` loading trusts file-declared sizes for allocations; malformed large files could cause memory pressure.
- Hardcoded keypad keycode range/remap logic is Linux-evdev-specific and brittle if nonstandard devices diverge.
- Device disconnect handling only special-cases `ENODEV`; other recurring errors can still be noisy.

**Study notes**
- State model is central: `m_modifiers`, `m_locks[3]`, `m_composing`, `m_dead_unicode`, `m_langLock`.
- `unloadKeymap()` also re-syncs lock state from LED bits, then resets compose/modifier state.
- External `.qmap` load forces `m_do_compose = true`, even if compose was initially disabled.

---

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevkeyboard/qevdevkeyboardhandler_p.h`

**Purpose**
- Private class declaration for evdev keyboard handler implementation.

**Important symbols/configuration**
- Class `QEvdevKeyboardHandler`:
  - Lifecycle: constructor/destructor, static `create(...)`.
  - Keymap API: `loadKeymap()`, `unloadKeymap()`.
  - Input processing: `readKeycode()`, `processKeycode()`.
  - Language toggle: `switchLang()`.
- Internal state members for fd/notifier, modifier/lock/compose tracking, keymap pointers/sizes.
- Static defaults declared: `s_keymap_default[]`, `s_keycompose_default[]`.
- Declares logging category `qLcEvdevKey`.

**Dependencies**
- Private QtInputSupport headers (`qfdcontainer_p.h`, `qkeyboardmap_p.h`, `qkeycodeaction_p.h`).
- Qt object/logging primitives.

**Integration role**
- Contract used by manager and this module’s `.cpp`; not public Qt API.

**Risks**
- Raw pointer ownership for dynamically loaded maps requires strict `unloadKeymap()` discipline.
- Private header means ABI/API instability is expected between Qt versions.

**Study notes**
- Good quick map of runtime state variables before diving into `.cpp` logic.

---

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevkeyboard/qevdevkeyboardmanager.cpp`

**Purpose**
- Manages multiple keyboard handlers, including explicit devices and hotplug discovery.

**Important symbols/configuration**
- Constructor:
  - Reads env override `QT_QPA_EVDEV_KEYBOARD_PARAMETERS`; falls back to plugin specification.
  - Uses `QEvdevUtil::parseSpecification()` to split spec and device list.
  - If no explicit devices: starts `QDeviceDiscovery` for keyboards, scans existing, subscribes to add/remove signals.
- `addKeyboard()` / `removeKeyboard()` maintain `m_keyboards`.
- `updateDeviceCount()` updates Qt input device manager count.
- `loadKeymap(file)`:
  - Sets runtime default keymap file and applies to all active handlers.
  - If empty file: restores built-in or spec-provided keymap.
- `switchLang()` forwards to all handlers.

**Dependencies**
- `QEvdevKeyboardHandler`, `QEvdevUtil`, `QDeviceDiscovery`, `DeviceHandlerList`.
- Qt GUI private device manager APIs.

**Integration role**
- Module-level orchestrator: bridges discovery/spec parsing and per-device handler instances.

**Risks**
- Hotplug callback timing/races depend on `DeviceHandlerList` behavior (not shown here).
- `loadKeymap()` ignores per-handler load failures (no aggregated error reporting).

**Study notes**
- Behavior precedence is clear: env var overrides plugin spec at manager creation time.
- Keymap changes are broadcast to currently tracked devices only.

---

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevkeyboard/qevdevkeyboardmanager_p.h`

**Purpose**
- Private declaration for evdev keyboard manager.

**Important symbols/configuration**
- Class `QEvdevKeyboardManager` public methods:
  - `loadKeymap`, `switchLang`, `addKeyboard`, `removeKeyboard`.
- Private members:
  - `m_spec` (parsed spec string), `m_keyboards` (`DeviceHandlerList<QEvdevKeyboardHandler>`), `m_defaultKeymapFile`.
- `updateDeviceCount()` internal helper.

**Dependencies**
- Handler header, `devicehandlerlist_p.h`, `qdevicediscovery_p.h`, Qt core object types.

**Integration role**
- Defines the manager API consumed by platform plugin internals.

**Risks**
- As private API, downstream code must not assume stability.
- Lifetime/ownership semantics of `m_keyboards` are abstracted; misuse elsewhere could cause stale device state.

**Study notes**
- Header is thin; real behavior is in `qevdevkeyboardmanager.cpp`.

