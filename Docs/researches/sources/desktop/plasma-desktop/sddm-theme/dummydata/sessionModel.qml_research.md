# Research: sources/desktop/plasma-desktop/sddm-theme/dummydata/sessionModel.qml

Source group: `group-012395-1f738c25d8d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/sddm-theme/dummydata/config.qml`
- **Purpose:** Minimal mock config object for SDDM theme testing (especially color/background/font-related bindings).
- **Important symbols/config:**  
  - `type: "color"`  
  - `color: "#1d99f3"` (Plasma blue)  
  - `background: ""`  
  - `fontSize: 12`
- **Dependencies:** `import QtQuick`; uses `QtObject` only.
- **Integration role:** Supplies a stable `config`-like object so UI components can bind to expected theme settings without real backend/config plumbing.
- **Risks:** Very small schema; real runtime config may include more fields/types, so bindings can pass in dummy mode but fail in real SDDM integration.
- **Study notes:** Treat this as a contract stub; verify actual theme code only depends on these keys when running preview/tests.

### `sources/desktop/plasma-desktop/sddm-theme/dummydata/keyboard.qml`
- **Purpose:** Mock keyboard layout model for UI state and layout-switch rendering.
- **Important symbols/config:**  
  - `currentLayout: 0`  
  - `layouts`: array with `shortName`/`longName` entries (`US/English`, `CZ/Czech`)
- **Dependencies:** `import QtQuick`; `QtObject` with JS array/object literals.
- **Integration role:** Emulates the keyboard-switch data shape expected by login UI controls.
- **Risks:** Static, tiny layout list; no runtime switching logic/events; could hide issues with dynamic layout updates or larger locale sets.
- **Study notes:** Check how consumers interpret `currentLayout` (index vs id) and whether they assume signals on layout changes.

### `sources/desktop/plasma-desktop/sddm-theme/dummydata/screenModel.qml`
- **Purpose:** Dummy multi-monitor model for basic layout testing.
- **Important symbols/config:**  
  - `ListModel` with `primary: 0`  
  - `Component.onCompleted` appends 2 screens with `name` and `geometry` object  
  - `function geometry()` returns `Qt.rect(800, 0, 800, 400)` (documented as primary monitor size)
- **Dependencies:** `import QtQuick`; uses `ListModel`, `Component.onCompleted`, `Qt.rect`.
- **Integration role:** Provides monitor metadata where theme needs per-screen placement logic.
- **Risks:**  
  - `geometry()` return value is inconsistent with appended screen sizes (1600x900 entries).  
  - `primary` is defined but not used in `geometry()`.  
  - Mock-only workaround for object-in-`ListModel` can diverge from real screen model behavior.
- **Study notes:** Validate which API consumers actually call: row data (`geometry` field) vs model-level `geometry()` function.

### `sources/desktop/plasma-desktop/sddm-theme/dummydata/sddm.qml`
- **Purpose:** Mock SDDM controller object for power/session actions and login flow testing.
- **Important symbols/config:**  
  - Signals: `loginFailed()`, `loginSucceeded()`  
  - Action methods: `powerOff`, `reboot`, `suspend`, `hibernate`, `hybridSleep` (console logs only)  
  - `login(user, password, sessionIndex)` with hardcoded `success = false`  
  - `Timer tryLogin` (`interval: 1000`) triggers `loginFailed()`  
  - Capability flags: `canPowerOff`, `canReboot`, `canSuspend`, `canHibernate`, `canHybridSleep`  
  - `hostname: "MyHostname"`
- **Dependencies:** `import QtQuick`; `Item` + `Timer`.
- **Integration role:** Replaces real SDDM backend so UI can exercise login failure handling and action button enablement.
- **Risks:**  
  - Always-fail login path unless manually edited.  
  - Logs plaintext password in console (`console.log(...password...)`).  
  - No async/backend error variety beyond one delayed failure path.
- **Study notes:** Good for deterministic negative-path UI checks; add toggles if success-path regression coverage is needed.

### `sources/desktop/plasma-desktop/sddm-theme/dummydata/sessionModel.qml`
- **Purpose:** Minimal session list for session-picker UI.
- **Important symbols/config:**  
  - `lastIndex: 1`  
  - Two `ListElement` entries: `"KDE"`, `"Gnome"`
- **Dependencies:** `import QtQuick`; `ListModel`.
- **Integration role:** Supplies session names and previous selection index.
- **Risks:** `lastIndex` is static and can drift if list changes; tiny dataset may not expose long-name/overflow behavior.
- **Study notes:** Verify consumers handle `lastIndex` bounds and empty/missing session cases.

### `sources/desktop/plasma-desktop/sddm-theme/dummydata/userModel.qml`
- **Purpose:** Mock user account model for login chooser/avatar/name rendering edge cases.
- **Important symbols/config:**  
  - Model-level: `lastIndex: 1`, `lastUser: "someperson"`, `disableAvatarsThreshold: 10`  
  - User elements include: `name`, `realName`, `icon`, `homeDir`  
  - Includes edge-case entries: missing `realName`/`icon`, long `realName`, empty `homeDir`.
- **Dependencies:** `import QtQuick`; `ListModel` + `ListElement`.
- **Integration role:** Provides varied user records to test display fallback logic (avatar fallback, long text, missing fields).
- **Risks:**  
  - Hardcoded absolute icon path (`/home/david/.face.icon`) is host-specific.  
  - Relative icon path (`../face1.jpeg`) depends on launch cwd/resource resolution.  
  - `lastUser`/`lastIndex` may not align with list edits.
- **Study notes:** Useful fixture for UI robustness; validate path handling and fallback rendering in both preview and packaged runtime.

