# Research: sources/desktop/plasma-workspace/libkmpris/autotests/data/tst_MultiplexerModel.qml

Source group: `group-012651-8fb9c43b690e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/libkmpris/autotests/data/tst_Mpris2Model.qml`

### Purpose
QML `QtTest` coverage for `Mpris.Mpris2Model` behavior: model population, current-player selection, and launcher URL → player resolution (including PID-based filtering edge case).

### Important symbols / configuration
- `pragma ComponentBehavior: Bound`: enforces bound component behavior in this QML test.
- `Mpris.Mpris2Model` (`id: mpris`): system under test.
- `Repeater` bound to model: materializes model rows so `count` and role exposure can be asserted.
- `readonly property Mpris.PlayerContainer playerData: mpris.currentPlayer`: explicit type usage to ensure `PlayerContainer` type registration.
- `property DBus.DBusPendingReply pendingReply`: stores async DBus response.
- Test functions:
  - `test_count()`: expects exactly `2` model entries.
  - `test_current()`: expects `currentPlayer` exists, identity `"Audacious"`, `currentIndex == 0`.
  - `test_playerForLauncherUrl()`: async DBus call to `org.kde.mpristest.GetPid`, then validates `playerForLauncherUrl(...)` matching behavior and negative case for unrelated launcher (`dolphin.desktop`).

### Dependencies
- QML modules:
  - `QtQuick`
  - `QtTest`
  - `org.kde.plasma.workspace.dbus` as `DBus`
  - `org.kde.plasma.private.mpris` as `Mpris`
- Runtime test fixture assumptions:
  - DBus test service `org.kde.mpristest` at `/mpristest`.
  - At least one MPRIS player identity `"Audacious"` available through fixture.
  - Model state with two entries expected by this test dataset.

### Integration role
Acts as behavioral regression coverage for libkmpris model logic used by Plasma components. Verifies both core model state (`count`, `currentPlayer`) and launcher association logic, including PID guard (`pid > 0`) implied by comments.

### Risks / fragility
- Highly fixture-dependent hardcoded expectations (`count=2`, `"Audacious"`).
- Async DBus handling relies on `tryVerify(() => root.pendingReply)` timing; potential flake if service startup is delayed.
- Uses `Number(root.pendingReply.value)` without explicit shape checks on reply payload.
- Negative/positive launcher mapping coverage is narrow (specific desktop IDs only).

### Study notes
- `playerForLauncherUrl()` semantics appear to combine launcher URL and PID; PID `0` path is explicitly tested.
- Comment indicates this test specifically guards against unrelated launcher association via KDE PID matching conditions.
- Good entry point for tracing MPRIS-to-launcher resolution behavior in production code.

---

## FILE: `sources/desktop/plasma-workspace/libkmpris/autotests/data/tst_MultiplexerModel.qml`

### Purpose
Minimal QML `QtTest` for `Mpris.MultiplexerModel`, validating that exactly one model item exists and it is flagged as multiplexer.

### Important symbols / configuration
- `pragma ComponentBehavior: Bound`
- `Mpris.MultiplexerModel` (`id: mpris`) inside `Repeater`.
- Delegate declares `required property bool isMultiplexer` to assert role/type exposure from model.
- Test functions:
  - `test_count()`: expects `repeater.count == 1`.
  - `test_isMultiplexer()`: asserts first delegate item has `isMultiplexer == true`.

### Dependencies
- QML modules:
  - `QtQuick`
  - `QtTest`
  - `org.kde.plasma.private.mpris` as `Mpris`
- Requires model role `isMultiplexer` to be exported to QML delegate.

### Integration role
Sanity/regression test that multiplexer abstraction is surfaced as a single synthetic model entry and correctly marked, likely supporting UI code paths that treat multiplexer rows specially.

### Risks / fragility
- Very narrow assertions: checks only count and one boolean role.
- No validation of identity/ordering/interaction with real players.
- Fixture or implementation changes to row count semantics would break this quickly.

### Study notes
- The `required property` pattern is used as an implicit contract test for model role availability.
- Useful as a smoke test; deeper behavior likely covered elsewhere.

