# Research: sources/desktop/plasma-workspace/kioworkers/desktop/tests/kio_desktop_test.cpp

Source group: `group-012619-8d9797e3fb0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kioworkers/desktop/tests/CMakeLists.txt`

**Purpose**
- Defines and registers the `testdesktop` executable for the `kio_desktop` worker test suite.

**Important Symbols / Configuration**
- `add_executable(testdesktop kio_desktop_test.cpp)`: builds the single test binary.
- `target_link_libraries(...)`: links KDE Frameworks and Qt test/runtime pieces required for KIO jobs and DBus signal checks.
- `ecm_mark_as_test(testdesktop)` and `add_test(NAME testdesktop COMMAND testdesktop)`: integrates with CTest/ECM test discovery and execution.

**Dependencies**
- KDE Frameworks: `KF6::KIOWidgets`, `KF6::Solid`.
- Qt: `Qt::Test`, `Qt::DBus`.
- Implies runtime reliance on DBus session bus and KIO/KDED components used by the test code.

**Integration Role**
- This is the test entrypoint wiring for desktop KIO worker behavior verification; without it, CI/build system won’t compile or run `kio_desktop_test.cpp`.

**Risks**
- Minimal build-script complexity; main risk is hidden runtime assumptions from linked modules (DBus/session services availability) rather than CMake logic itself.

**Study Notes**
- Useful as a map of required modules when reproducing tests locally or porting to another build setup.
- No per-platform guards are present here; environment handling is done in the C++ test.

---

## `sources/desktop/plasma-workspace/kioworkers/desktop/tests/kio_desktop_test.cpp`

**Purpose**
- End-to-end integration test for the `desktop:/` KIO worker, validating copy, local URL resolution, symlink behavior, rename notifications/cache updates, and trash+undo flow.

**Important Symbols / Configuration**
- `qputenv("KIOWORKER_ENABLE_TESTMODE", "1")` and `QStandardPaths::setTestModeEnabled(true)`: puts KIO/paths in test mode.
- `m_desktopPath = QStandardPaths::writableLocation(QStandardPaths::DesktopLocation)`: still points to real user desktop (explicit warning in code).
- `m_kded` (`QProcess`) launching `kded6`: ensures desktop-related services/signals are active during test.
- `doUndo()`: helper waiting on `KIO::FileUndoManager::undoJobFinished`.
- Core tests:
  - `testCopyToDesktop()`: `KIO::file_copy` to `desktop:/...`.
  - `testMostLocalUrl()`: `KIO::mostLocalUrl` mapping from `desktop:/` to local path.
  - `testCreateSymlink()`: overwrite/non-overwrite symlink semantics and error `KIO::ERR_FILE_ALREADY_EXIST`.
  - `testRename_data()` / `testRename()`: matrix with/without `KDirLister` cache; verifies filesystem change + DBus notifications (`FilesAdded`, `FileRenamed`, `FileRenamedWithLocalPath`) and lister refresh behavior.
  - `testTrashAndUndo()`: trash via KIO job, manual undo recording, then undo restore.
- `QTEST_GUILESS_MAIN(TestDesktop)`: non-GUI Qt test harness.

**Dependencies**
- KIO job APIs: `file_copy`, `symlink`, `rename`, `trash`, `mostLocalUrl`.
- Undo stack: `KIO::FileUndoManager`.
- Directory/list cache: `KDirLister`.
- DBus notifier contract: `org::kde::KDirNotify` signals.
- Qt test/event infra: `QSignalSpy`, `QTRY_VERIFY`, event loop, temp files, process handling.

**Integration Role**
- Validates behavioral contract between `kio_desktop` worker, desktop local filesystem mapping, DBus change notifications, and consumer cache/list components (`KDirLister`).
- Acts as regression coverage for referenced bugs (`#218719`, `#382341`, comment about bug `360487` overwrite symlink path).

**Risks**
- Test mutates real desktop directory despite test mode; accidental user-environment interference is possible.
- Order coupling: several tests assume prior state (“relies on testCopyToDesktop being run before”).
- External-service fragility: depends on `kded6` startup and session DBus availability.
- Signal assertions are tolerant (`>= 1`) due to known duplicate emission; may mask exact-notification regressions.
- Cleanup uses fixed filenames; collisions are possible if parallel runs share same desktop path/account.

**Study Notes**
- Good reference for expected `desktop:/` semantics versus local path behavior.
- Rename test highlights subtle cache behavior: `KDirLister::targetUrl()` may lag outside list jobs; verify with `findByUrl(...).localPath()`.
- Undo flow requires explicit `recordJob(...)` in test before `exec()` to make undo observable; useful when building similar KIO undo tests.

