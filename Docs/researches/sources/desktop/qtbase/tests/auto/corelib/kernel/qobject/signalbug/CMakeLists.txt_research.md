# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/signalbug/CMakeLists.txt

Source group: `group-015291-5c85844fa8c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/signalbug/CMakeLists.txt`

**Purpose**
- Declares a Qt internal test helper executable named `signalbug_helper` for the `qobject/signalbug` test case.

**Important symbols/configuration**
- `qt_internal_add_test_helper(signalbug_helper ...)`: Qt test infra macro for helper binaries.
- Sources included: `signalbug.cpp`, `signalbug.h`.

**Dependencies**
- Depends on Qt’s CMake test infrastructure (`qt_internal_add_test_helper`), not plain CMake alone.

**Integration role**
- Builds a standalone helper binary used by the surrounding Qt auto-test suite (likely invoked by another test driver).

**Risks**
- Minimal in this file; main risk is build-system coupling to Qt internal macros (non-portable outside Qt’s build environment).

**Study notes**
- This file is purely registration/wiring; behavior is entirely in `signalbug.cpp/.h`.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/signalbug/signalbug.cpp`

**Purpose**
- Reproduces/guards a QObject signal/slot ordering/disconnection edge case by asserting strict execution steps during nested signal emission and mid-flight connection changes.

**Important symbols/configuration**
- Global state:
  - `static int Step = 0;` drives strict sequence assertions.
  - `Sender RandomSender(0, 0);` used to reconnect `Disconnector` to a different sender during processing.
- `TRACE(int, const char*)`: debug trace to `stderr`.
- `Receiver::received()`:
  - Valid only at steps `2` or `4`.
  - On step `2`, recursively triggers `s->fire()` (nested emission).
- `Disconnector::received()`:
  - Valid only at steps `5` or `6`.
  - On step `5`, `disconnect(s, fired, s->d, received)` and reconnects `s->d` to `RandomSender`.
- `Sender::fire()`:
  - Valid only at steps `1` or `3`.
  - Emits `fired()`.
- `main()`:
  - Creates `QCoreApplication`, wires `Receiver`/`Disconnector` to `Sender`, sets back-pointers, runs one `s.fire()`.

**Dependencies**
- Qt Core: `QObject`, signal/slot runtime, `QCoreApplication`, `QString`/`objectName`, `metaObject`.
- C stdio for trace output (`fprintf`).
- Qt fatal termination via `qFatal`.

**Integration role**
- Acts as an executable behavioral probe for Qt signal machinery, specifically reentrancy + dynamic disconnect/reconnect during active emissions.

**Risks**
- Heavy reliance on global mutable state (`Step`, `RandomSender`) and exact ordering; sensitive to behavioral/runtime changes.
- Uses old macro-based `SIGNAL`/`SLOT` syntax (string-based, weaker compile-time checks).
- Raw pointers (`Sender *s`) assume setup is correct before slot invocation.
- No event loop usage despite `QCoreApplication`; test is direct-call based.

**Study notes**
- Key expected progression from one `s.fire()` call:  
  `Sender fire(1) -> Receiver(2) -> nested Sender fire(3) -> Receiver(4) -> Disconnector(5) -> Disconnector(6)`  
  with disconnect/reconnect happening at step `5`.
- Primary invariant under test: slot delivery and sender identity behavior remain correct even when connections mutate mid-sequence.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/signalbug/signalbug.h`

**Purpose**
- Declares three QObject-derived classes (`Receiver`, `Disconnector`, `Sender`) used by the signalbug helper scenario.

**Important symbols/configuration**
- `Q_OBJECT` in all classes enables Qt meta-object features/signals/slots.
- Slots:
  - `Receiver::received()`
  - `Disconnector::received()`
- Signal:
  - `Sender::fired()`
- `Sender::fire()` is the manual trigger wrapper around emitting `fired()`.
- Cross-links via public raw pointers:
  - `Receiver::s`, `Disconnector::s`
  - `Sender::r`, `Sender::d`

**Dependencies**
- `#include <QObject>` only; relies on MOC generation due to `Q_OBJECT`.

**Integration role**
- Provides the minimal object graph and APIs needed by `signalbug.cpp` to exercise connection/disconnection behavior.

**Risks**
- Public raw pointers and no ownership model/documentation; correctness depends on construction order in `main()`.
- Virtual destructors are trivial and non-owning; safe here but easy to misuse if expanded.

**Study notes**
- Header is intentionally minimal and test-focused; behavior and assertions are fully implemented in the `.cpp`.

