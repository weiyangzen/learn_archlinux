# Research: sources/desktop/qtbase/src/plugins/generic/bsdkeyboard/qbsdkeyboard_defaultmap.h

Source group: `group-014519-d86c850440b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdkeyboard/bsdkeyboard.json`

- **Purpose**: Qt plugin metadata declaring the generic plugin key list.
- **Important config/symbols**: `"Keys": ["BsdKeyboard"]` is the lookup key used by Qt’s generic plugin factory.
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA(... FILE "bsdkeyboard.json")` in `main.cpp`.
- **Integration role**: Enables runtime discovery/instantiation of this backend when `"BsdKeyboard"` is requested.
- **Risks**: Key string drift between JSON and code would make plugin creation fail silently (`nullptr` from factory path).
- **Study notes**: Treat this as contract data; verify key strings first when plugin loading issues appear.

---

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdkeyboard/main.cpp`

- **Purpose**: Factory entry point for the BSD keyboard generic plugin.
- **Important symbols/configuration**:
  - `QBsdKeyboardPlugin : QGenericPlugin`
  - `Q_PLUGIN_METADATA(IID "...QGenericPluginFactoryInterface" FILE "bsdkeyboard.json")`
  - `create(const QString &key, const QString &specification)`
- **Dependencies**: Qt generic plugin system (`QGenericPlugin`), handler implementation (`QBsdKeyboardHandler`).
- **Integration role**: Bridges Qt plugin loader to concrete keyboard handler creation.
- **Risks**: Only accepts `"BsdKeyboard"` key (case-insensitive). Any mismatched key/spec means no handler.
- **Study notes**: `specification` is forwarded unchanged; device-path semantics are implemented in the handler, not here.

---

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdkeyboard/qbsdkeyboard.cpp`

- **Purpose**: Implements low-level BSD keyboard input handling, keymap translation, lock LED sync, and Qt event injection.
- **Important symbols/configuration**:
  - Raw input bit protocol:
    - `Bsd_KeyCodeMask = 0x7f`
    - `Bsd_KeyPressedMask = 0x80` (bit set => release)
  - Device init path:
    - Uses `specification` if starts with `/dev/`, else falls back to `STDIN`
    - `ioctl(KDGKBMODE)` save mode, `ioctl(KDSKBMODE, K_CODE)` raw code mode
    - `termios` switched to non-canonical raw-like mode
    - `fcntl(..., O_NONBLOCK)` for nonblocking reads
  - Event flow:
    - `readKeyboardData()` reads bytes via `qt_safe_read`
    - `processKeycode()` resolves mapping + modifier/lock state
    - `processKeyEvent()` calls `QWindowSystemInterface::handleExtendedKeyEvent(...)`
  - Lock handling:
    - Toggles Caps/Num/Scroll on first press only
    - Syncs keyboard LEDs via `KDGETLED/KDSETLED`
  - Keymap bootstrap:
    - `resetKeymap()` loads `keymapDefault` array.
- **Dependencies**:
  - Qt private platform internals: `qwindowsysteminterface.h`, `qguiapplication_p.h`, `qinputdevicemanager_p_p.h`, `qcore_unix_p.h`
  - BSD/Unix APIs: `ioctl`, `termios`, `fcntl`, `unistd`, `sys/kbio.h`
  - Compile-time map include: `qbsdkeyboard_defaultmap.h`
- **Integration role**: Core backend translating BSD console keyboard scan codes into Qt key events and reporting keyboard device presence.
- **Risks**:
  - `QT_OPEN` error check uses `if (!m_fd)`; POSIX failure is `-1`, while fd `0` is valid. Could mis-handle valid descriptor 0.
  - `fcntl(F_SETFL, O_NONBLOCK)` overwrites flags instead of OR-ing existing flags (`F_GETFL` + `| O_NONBLOCK`), potentially clobbering state.
  - Uses Qt private headers/internal APIs, so higher upgrade fragility across Qt versions.
  - Hardwired default map only; no runtime layout loading shown here.
- **Study notes**:
  - Debugging path is `QT_BSD_KEYBOARD_DEBUG`.
  - NumLock-off keypad remap logic is explicit and worth testing for navigation behavior regressions.
  - `revertTTYSettings()` is critical safety cleanup path; verify it runs on all init failure branches.

---

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdkeyboard/qbsdkeyboard.h`

- **Purpose**: Declares keyboard map format and `QBsdKeyboardHandler` class/state.
- **Important symbols/configuration**:
  - `QBsdKeyboardMap::Mapping` fields: `keycode`, `unicode`, `qtcode`, `modifiers`, `flags`, `special`
  - Flag enums: `IsLetter`, `IsModifier`
  - Modifier bitmask enums: `ModShift`, `ModAltGr`, `ModControl`, `ModAlt`, left/right variants
  - `FileMagic = 0x514d4150 ('QMAP')` and stream operator for `Mapping`
  - `toQtModifiers(quint8)` conversion helper
- **Dependencies**: QtCore/QtGui types (`QObject`, `QDataStream`, `Qt::KeyboardModifiers`), forward-declared `termios`, `QSocketNotifier`.
- **Integration role**: Defines the translation/state model used by runtime processing in `qbsdkeyboard.cpp`.
- **Risks**:
  - `FileMagic` and deserialization operator exist, but current cpp path shown does not load external map files; potential dead/legacy interface.
  - `m_spec` is declared but unused in shown implementation.
- **Study notes**: This header is the best reference for map semantics; use it when validating map-generation tooling.

---

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdkeyboard/qbsdkeyboard_defaultmap.h`

- **Purpose**: Built-in static keymap table from BSD keycodes to Unicode + Qt key/modifier outputs.
- **Important symbols/configuration**:
  - Internal-only warning banner (non-public API, unstable)
  - Macros:
    - `QCTRL(x)`, `QALT(x)`, `QKEYPAD(x)` annotate `qtcode` with modifier bits
  - `keymapDefault[]` dense mapping entries, including:
    - Plain/Shift/AltGr/Control combinations
    - Modifier keys with `IsModifier` + `special` bits
    - Function keys, keypad keys, navigation keys, lock keys
- **Dependencies**: Included from `qbsdkeyboard.cpp`; relies on `QBsdKeyboardMap` namespace and `Qt::Key` enums.
- **Integration role**: Primary translation dataset loaded by `resetKeymap()`; directly drives emitted Qt key events.
- **Risks**:
  - Large manual table is high-maintenance; subtle wrong entries can produce hard-to-diagnose input bugs.
  - Layout appears effectively fixed; non-default keyboard layouts/locales may not map as users expect.
  - Header uses `using namespace QBsdKeyboardMap;` in internal include context; safe here but broad namespace import pattern can be fragile.
- **Study notes**:
  - For behavior diffs, inspect specific keycode rows and modifier variants before changing processing logic.
  - Lock/letter behavior also depends on runtime `capsLock` XOR logic in `processKeycode()`, not only this table.

