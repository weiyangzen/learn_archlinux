# Research: sources/desktop/plasma-workspace/appiumtests/applets/clipboardtest/bug497735_simultaneous_clipboard_requests.py

Source group: `group-012410-fe38cbb26d02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/appiumtests/applets/clipboardtest/bug497735_simultaneous_clipboard_requests.py`

**Purpose**
- Minimal GUI helper for clipboard Appium tests, focused on image clipboard writes and app lifecycle timing.
- Likely targets regression behavior around clipboard request timing (bug `497735`), using a fullscreen window and button-triggered copy.

**Important symbols / configuration**
- `MainWindow(width, height)`: parses CLI width/height and prebuilds `QImage` payloads.
- `self.images`: currently contains a single solid red image (`QColor(255, 0, 0)`).
- `on_button_clicked()`: writes one image to clipboard, increments `pressed_count`, then hides window and quits after `QTimer.singleShot(1000, ...)`.
- CLI options:
  - `-w/--width` default `1000`
  - `-h/--height` default `1000`
- Emits stderr markers: `"window resized"` and `"copied"` for test synchronization/logging.

**Dependencies**
- PySide6 Qt modules: `QApplication`, `QMainWindow`, `QPushButton`, `QImage`, `QPainter`, `QMimeData`, `QCommandLineParser`, `QTimer`.
- Uses system clipboard via `QApplication.clipboard()`.

**Integration role**
- Acts as an external test fixture app used by Plasma clipboard Appium scenarios.
- Provides deterministic clipboard image data and controlled shutdown to let automation assert clipboard-manager behavior.

**Risks**
- `self.images` has length 1; despite filename implying “simultaneous requests,” this fixture currently performs one copy per run.
- No validation for non-integer CLI values; `int(width/height)` can throw.
- `resizeEvent` does not call superclass; acceptable for logging-only test helpers but non-idiomatic.

**Study notes**
- Confirm in surrounding tests whether “simultaneous” is orchestrated externally (multiple fixture instances) rather than within this script.
- stderr strings are likely contract points for Appium waits; avoid changing them casually.

---

### `sources/desktop/plasma-workspace/appiumtests/applets/clipboardtest/copysecret.py`

**Purpose**
- Test helper that writes clipboard text with KDE-specific secrecy hint metadata, then overwrites it with a public variant.
- Designed to validate how clipboard history/consumers treat `x-kde-passwordManagerHint`.

**Important symbols / configuration**
- `ClipboardHelperWindow.copy_secret()` performs two immediate `setMimeData()` calls:
  1. text `"123456789test"` + hint `b"secret"`
  2. text `"123456789"` + hint `b"public"`
- Hides window after writes to return focus to test host (`plasmawindowed` comment).
- `resizeEvent` prints `"button resized"` to stderr.

**Dependencies**
- PySide6: `QApplication`, `QMainWindow`, `QPushButton`, `QMimeData`.
- Relies on KDE convention MIME key: `"x-kde-passwordManagerHint"`.

**Integration role**
- Fixture for clipboard applet tests that need secret/public transition semantics and metadata-aware assertions.

**Risks**
- Back-to-back clipboard writes may race with observers depending on event-loop timing; tests must account for last-write-wins behavior.
- MIME key is convention-specific; behavior may differ outside KDE stack.
- No explicit quit call; depends on test harness/window lifecycle control.

**Study notes**
- Useful to inspect test expectations on whether first (`secret`) write should be visible at all, or only affect filtering logic.
- Preserve exact hint bytes (`b"secret"`, `b"public"`) since consumers may string-match.

---

### `sources/desktop/plasma-workspace/appiumtests/applets/clipboardtest/deadlocktestwindow.py`

**Purpose**
- Interactive diagnostic app to observe and stress synchronization between:
  - regular Qt clipboard (`QApplication.clipboard()`)
  - KDE system clipboard wrapper (`KSystemClipboard.instance()`)
- Explicitly documented as deadlock validation tool (references KGuiAddons MR 191).

**Important symbols / configuration**
- `ClipboardTestWindow` builds two side-by-side group panels with:
  - read-only clipboard view (`QTextEdit`)
  - editable input field
  - submit button (`Submit1` for normal, `Submit2` for system)
- Signal handlers:
  - `on_normal_clipboard_changed(mode)`
  - `on_system_clipboard_changed(mode)`
  - both gate on `QClipboard.Mode.Clipboard` only.
- Submit methods create fresh `QMimeData` and set clipboard text for clipboard mode.

**Dependencies**
- KDE Frameworks: `KGuiAddons.KSystemClipboard`.
- PySide6: Qt Widgets, `QClipboard`, `QMimeData`, `Slot`.
- Runtime requires KDE/Qt environment where `KSystemClipboard` is available.

**Integration role**
- Serves as manual and automation-support utility for reproducing/confirming clipboard deadlock fixes across clipboard abstractions.
- Also a reference implementation of dual-clipboard signal/update wiring.

**Risks**
- Potential event feedback loops are mitigated only indirectly (text updates on `changed`); if backend emits aggressively, UI churn possible.
- No throttling/debouncing for rapid clipboard changes.
- Tool validates text path only; non-text MIME deadlock paths are not covered.

**Study notes**
- Compare semantics of `QApplication.clipboard()` vs `KSystemClipboard` in platform backends (Wayland/X11) when interpreting results.
- Good candidate fixture for regression tests that assert “no hang” under repeated alternating writes.

