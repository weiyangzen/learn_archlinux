# Research: sources/desktop/qtbase/src/platformsupport/input/tslib/qtslib.cpp

Source group: `group-014511-78db679ce801`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/platformsupport/input/tslib/qtslib.cpp`

**Purpose**
- Implements `QTsLibMouseHandler`, a Qt platform-support input bridge from `tslib` touchscreen samples to Qt mouse events.

**Important symbols / configuration**
- `Q_STATIC_LOGGING_CATEGORY(qLcTsLib, "qt.qpa.input")`: logging channel for plugin diagnostics.
- `QTsLibMouseHandler::QTsLibMouseHandler(...)`
  - Detects raw mode via key comparison to `"TslibRaw"` (case-insensitive).
  - Initializes device with `ts_setup(nullptr, 1)`.
  - Creates `QSocketNotifier` on `ts_fd(m_dev)` and connects to `readMouseData()`.
- `get_sample(...)`: switches between `ts_read_raw` and `ts_read` based on raw mode.
- `readMouseData()`
  - Reads all available samples in a loop.
  - Uses previous coordinates on release (`pressure == 0`) because tslib release coordinates may be garbage.
  - In non-raw mode, filters tiny movement (`<=2 px` in each axis) when pressed state unchanged.
  - Maps pressure transitions to Qt mouse semantics and sends via  
    `QWindowSystemInterface::handleMouseEvent(nullptr, pos, pos, state, button, type)`.
- `#ifdef TSLIB_VERSION_EVENTPATH`: optional debug log for resolved event path (tslib >= feature introduction).

**Dependencies**
- Qt: `QObject`, `QSocketNotifier`, `QPoint`, `QLoggingCategory`, `QWindowSystemInterface`.
- System/lib: `errno.h`, `tslib.h` (`ts_setup`, `ts_fd`, `ts_read[_raw]`, `ts_close`, `ts_get_eventpath`).

**Integration role**
- Sits in Qt’s platformsupport input layer; converts low-level touchscreen data into generic Qt mouse events consumed by higher UI layers.
- Event delivery is notifier-driven (fd readable), fitting Qt event loop model.

**Risks / caveats**
- Constructor early-return on `ts_setup` failure leaves object alive but inactive; callers must tolerate no input.
- `m_dev` in header lacks in-class initialization; safety depends on constructor flow and destructor checks.
- Motion filter is axis-wise (`dx*dx <=4 && dy*dy <=4`), not Euclidean; could suppress some diagonal jitter differently than expected.
- Always emits left-button semantics; no multitouch/gesture richness here.

**Study notes**
- Good reference for legacy single-point touchscreen-to-mouse adaptation in Qt.
- Compare behavior between `"Tslib"` vs `"TslibRaw"` plugin keys when investigating calibration/filtering issues.

---

### FILE: `sources/desktop/qtbase/src/platformsupport/input/tslib/qtslib_p.h`

**Purpose**
- Private header declaring `QTsLibMouseHandler` for Qt’s tslib input backend.

**Important symbols / configuration**
- Private API warning block: explicitly non-stable internal header.
- Forward declarations: `struct tsdev;`, `class QSocketNotifier;`.
- Class members:
  - `QSocketNotifier *m_notify`
  - `tsdev *m_dev`
  - state cache: `m_x`, `m_y`, `m_pressed`
  - `const bool m_rawMode` (constructor-fixed behavior flag).
- Slot: `readMouseData()` for notifier-driven input processing.

**Dependencies**
- Qt core object system: `QObject`, `Q_OBJECT`, private global header `qglobal_p.h`.
- Tslib type reference via forward-declared `tsdev`.

**Integration role**
- Defines the internal contract used by the corresponding `.cpp` implementation and likely plugin entry wiring elsewhere in platformsupport input.

**Risks / caveats**
- `m_dev` has no explicit default initializer in the header; lifecycle correctness depends on constructor assignment paths.
- As a private header, downstream/internal users must expect source-level breakage across Qt versions.

**Study notes**
- Keep this paired with `qtslib.cpp`; behavior is almost entirely implementation-driven.
- If auditing robustness, inspect constructor/destructor invariants around `m_dev` and notifier creation.

