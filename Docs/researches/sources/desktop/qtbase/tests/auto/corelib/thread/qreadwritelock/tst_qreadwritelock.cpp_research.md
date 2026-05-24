# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qreadwritelock/tst_qreadwritelock.cpp

Source group: `group-016017-3612c8b27b36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qreadwritelock/.gitignore`

**Purpose**
- Ignores the built test executable `tst_qreadwritelock` in this test directory.

**Important symbols/config**
- Single ignore entry: `tst_qreadwritelock`.

**Dependencies**
- None (Git metadata behavior only).

**Integration role**
- Keeps build artifacts out of version control for this specific auto-test target.

**Risks**
- Minimal; if target name changes, ignore rule may become stale and new binary could appear as untracked.

**Study notes**
- Confirms expected test target naming aligns with CMake target name.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qreadwritelock/CMakeLists.txt`

**Purpose**
- Defines and wires the `tst_qreadwritelock` Qt auto-test build target.

**Important symbols/configuration**
- Standalone guard:
  - If not building in full Qt tree, sets `cmake_minimum_required(3.16)`, project, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qreadwritelock ...)`.
- Sources:
  - `tst_qreadwritelock.cpp`.
- Linked private libs:
  - `Qt::CorePrivate`, `Qt::TestPrivate`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- Private Qt modules, indicating internal API usage in tests.

**Integration role**
- Connects this test into Qt’s CI/test harness and supports both in-tree and standalone test execution modes.

**Risks**
- Reliance on private Qt targets can break with internal refactors.
- Standalone mode depends on `Qt6BuildInternals` availability.

**Study notes**
- Private-library linkage is expected for low-level thread/TSAN-oriented behavior checks.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qreadwritelock/tst_qreadwritelock.cpp`

**Purpose**
- Comprehensive concurrency test suite for `QReadWriteLock` covering basic semantics, timed try-lock behavior, contention patterns, recursive mode, heavy-load races, and a deletion race regression scenario.

**Important symbols/configuration**
- Test class: `tst_QReadWriteLock` with grouped slots:
  - Single-thread: construct/lock/unlock loops.
  - Multi-thread: blocking/release behavior, reader/writer mixes, stress and race tests.
  - Performance-ish: `uncontendedLocks()` (diagnostic output).
  - Recursive mode: `recursiveReadLock()`, `recursiveWriteLock()`.
- Global coordination primitives:
  - `QSemaphore testsTurn`, `threadsTurn` for deterministic handshakes.
  - `QAtomicInt lockCount`, `release`; `threadDone` flag.
- Platform-specific spin sleep macro:
  - `RWTESTSLEEP` uses `usleep(10)` on Solaris, else `usleep(1)`.
- Stress helper threads:
  - `ReadLockLoopThread`, `WriteLockLoopThread`, count-checking threads, and `HeavyLoadLockThread`.
- TSAN-specific branch in `HeavyLoadLockThread`:
  - Uses `fetchAndStoreOrdered(0)` before delete to avoid false-positive race reports when freeing.
- Known flaky environment guard:
  - Skips `multipleReadersLoop()` under `QTestPrivate::isRunningArmOnX86()` (QEMU; QTBUG-96103).

**Dependencies**
- Public Qt APIs: `QReadWriteLock`, `QThread`, `QSemaphore`, `QElapsedTimer`, `QWaitCondition`, `QMutex`, `QAtomicInt`.
- Private headers: `qemulationdetector_p.h`, `qvolatile_p.h`, plus private test support (`Qt::TestPrivate`).
- Unix-only `unistd.h` for micro-sleeps.

**Integration role**
- Acts as a regression and behavior contract test for Qt Core locking internals, especially cross-thread ordering and race-sensitive edge cases.
- Provides CI signal for lock correctness under contention and sanitizer configurations.

**Risks**
- Timing-based concurrency tests can be flaky across slow/virtualized platforms.
- Global static state (`testsTurn`, `threadsTurn`, `release`, `threadDone`, `count`) increases coupling between tests if not fully reset.
- `limitedReaders()` is empty, so any intended coverage for reader limits is currently absent.
- `uncontendedLocks()` prints metrics but does not assert thresholds, so it is informational, not pass/fail performance enforcement.
- Deletion race test intentionally racy (`deleteOnUnlock`) may be environment-sensitive but is valuable for regression coverage.

**Study notes**
- Good examples of deterministic thread choreography with semaphores rather than pure sleep-based sequencing.
- Recursive-mode tests verify both reentrancy and behavior with queued opposite-mode waiters.
- `heavyLoadLocks()` pattern is useful for studying safe upgrade from read to write lock path when lazily initializing shared slots.

