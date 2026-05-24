# Research: sources/desktop/qtbase/tests/auto/wayland/primaryselectionv1/tst_primaryselectionv1.cpp

Source group: `group-016684-bb8390f9cc91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/wayland/primaryselectionv1/CMakeLists.txt`

**Purpose**
- Defines one Qt autotest target: `tst_primaryselectionv1` for Wayland primary-selection protocol behavior.

**Important symbols/configuration**
- `qt_internal_add_test(tst_primaryselectionv1 ...)`
- `SOURCES`: `tst_primaryselectionv1.cpp`
- `LIBRARIES`: `SharedClientTest` (test harness dependency)

**Dependencies**
- Qt internal CMake test macros.
- Shared Wayland client/compositor test support via `SharedClientTest`.

**Integration role**
- Build-system entry point that wires this test into QtBase’s Wayland test suite.

**Risks**
- Very low in this file; main risk is hidden coupling to `SharedClientTest` internals and generated project translation (`.pro` -> CMake).

**Study notes**
- This file is purely orchestration; all protocol logic and assertions live in the `.cpp`.


## FILE: `sources/desktop/qtbase/tests/auto/wayland/primaryselectionv1/tst_primaryselectionv1.cpp`

**Purpose**
- End-to-end protocol test for `zwp_primary_selection_unstable_v1` integration between a mock Wayland compositor and Qt clipboard selection (`QClipboard::Selection`), including paste, copy, lifecycle, and seat/device behavior.

**Important symbols/configuration**
- `constexpr int primarySelectionVersion = 1`: protocol version under test.
- Mock protocol/server objects:
  - `PrimarySelectionOfferV1` (`zwp_primary_selection_offer_v1`)
  - `PrimarySelectionSourceV1` (`zwp_primary_selection_source_v1`)
  - `PrimarySelectionDeviceV1` (`zwp_primary_selection_device_v1`)
  - `PrimarySelectionDeviceManagerV1` (`zwp_primary_selection_device_manager_v1`)
- Compositor fixture:
  - `PrimarySelectionCompositor` extends `DefaultCompositor`, enables `autoConfigure`, installs manager global.
- Test class `tst_primaryselectionv1` with cases:
  - `bindsToManager`
  - `createsPrimaryDevice`
  - `createsPrimaryDeviceForNewSeats`
  - `pasteAscii`
  - `pasteUtf8`
  - `destroysPreviousSelection`
  - `destroysSelectionOnLeave`
  - `copy`
- Cleanup invariant:
  - `cleanup()` checks `isClean()`; ensures offers are destroyed (client sends required destroy requests).

**Dependencies**
- Mock compositor framework: `"mockcompositor.h"` and `MockCompositor` types (`Seat`, pointer/keyboard helpers, `QCOMPOSITOR_*` macros).
- Wayland server protocol wrapper header: `qwayland-server-wp-primary-selection-unstable-v1.h`.
- Qt GUI/Core:
  - `QRasterWindow`, `QClipboard`, `QSignalSpy`, `QSocketNotifier`.
  - Unix I/O helpers (`pipe`, `fcntl`, `QT_READ`).
- Linux input constants (`BTN_MIDDLE`) and fd-based transfer semantics.

**Integration role**
- Validates Qt Wayland client behavior against protocol expectations:
  - Keyboard focus required before selection exchange.
  - MIME offer negotiation (`text/plain` vs `text/plain;charset=utf-8`).
  - Offer replacement and destruction semantics.
  - Clearing selection on keyboard leave.
  - Client-originated selection copy path with serial validation.

**Risks**
- Async timing sensitivity (`QTRY_*`, direct event injection) can be flaky under load/CI variance.
- `copy()` assumes single-read completion (`QCOMPOSITOR_TRY_VERIFY(pastedBuf.size())` comment notes assumption); potential partial-read fragility.
- Protocol coverage pinned to version 1; future protocol/version behavior may diverge.
- Cleanup relies on correct client destroy behavior; failures may cascade across tests if state leaks.

**Study notes**
- Resource-lifecycle checks are central: sent offers are tracked in `m_sentSelectionOffers` and must be destroyed by client.
- `sendDataOffer()`/`sendSelection()` model server-to-client offer flow; `set_selection` path captures client-to-server source + input serial.
- Good reference for how Qt maps Wayland primary selection to `QClipboard::Selection`, including UTF-8 MIME preference behavior.

