# Research: sources/desktop/qtbase/tests/auto/wayland/datadevicev1/tst_datadevicev1.cpp

Source group: `group-016678-6db0e6618fb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/datadevicev1/CMakeLists.txt`

**Purpose**
- Declares and builds the Wayland auto-test `tst_datadevicev1`.

**Important symbols/configuration**
- `qt_internal_add_test(tst_datadevicev1 ...)`: registers Qt test target.
- `SOURCES`: only `tst_datadevicev1.cpp`.
- `LIBRARIES`: links `SharedClientTest` (test infrastructure/shared mock client utilities).

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- Test support library `SharedClientTest`.

**Integration role**
- Connects this test into QtBase’s Wayland test suite so it runs with the standard CI/autotest pipeline.

**Risks / notes**
- Minimal build logic; primary failure modes are missing `SharedClientTest` or upstream test infra changes.


### FILE: `sources/desktop/qtbase/tests/auto/wayland/datadevicev1/tst_datadevicev1.cpp`

**Purpose**
- Validates Wayland data-device v1 behavior in Qt client code: clipboard selection transfer, MIME handling, offer lifecycle, focus/leave semantics, and drag robustness without focus (QTBUG-76368).

**Important symbols/configuration**
- `constexpr int dataDeviceVersion = 3`: protocol version asserted in `initTestCase`.
- `DataDeviceCompositor : DefaultCompositor`: test compositor setup with `DataDeviceManager`.
- `dataDevice()`: resolves per-seat `DataDevice`.
- `cleanup()`: enforces compositor state cleanliness after each test.
- Test cases:
  - `pasteAscii`, `pasteUtf8`: text selection transfer and encoding preference.
  - `pasteMozUrl`, `pasteSingleUtf8MozUrl`: `text/x-moz-url` parsing for multi/single URL payloads.
  - `destroysPreviousSelection`, `destroysSelectionWithSurface`, `destroysSelectionOnLeave`: verifies data-offer destruction and clipboard invalidation on focus/surface lifecycle events.
  - `dragWithoutFocus`: regression test for non-crash drag start without input focus.

**Dependencies**
- Mock Wayland compositor framework via `mockcompositor.h` and `MockCompositor::*` classes (`DataDeviceManager`, `DataOffer`, `Seat`, pointer/keyboard senders).
- Qt GUI stack: `QRasterWindow`, `QClipboard`, `QDrag`, `QMimeData`, `QSignalSpy`, `QFile`.
- Linux input constant usage (`BTN_LEFT`) via compositor test environment.

**Integration role**
- Exercises Qt Wayland client behavior against controlled compositor-side protocol events (`sendDataOffer`, `sendSelection`, `sendEnter/Leave`, pointer button/frame sequencing).
- Confirms client compliance with wl_data_device expectations (destroy superseded offers, clear selection on focus loss).

**Risks**
- Timing/event-order sensitivity: relies on async macros (`QTRY_*`, `QCOMPOSITOR_TRY_*`) and explicit ping/pong in one test to avoid race conditions.
- Encoding assumptions:
  - `text/x-moz-url` UTF-16 path writes raw `QString` bytes (`content.size() * 2`), implicitly tied to Qt internal UTF-16 representation/endianness expectations in this test context.
- Protocol-version pin (`3`) may need updates if compositor/client behavior changes in newer protocol/test infra.

**Study notes**
- Good reference for how Qt’s Wayland tests synthesize compositor events and verify clipboard-side effects.
- `keyboard()->sendEnter(...)` before selection usage is intentional protocol precondition.
- `m_sentSelectionOffers` is a key internal probe for client offer-destruction behavior.

