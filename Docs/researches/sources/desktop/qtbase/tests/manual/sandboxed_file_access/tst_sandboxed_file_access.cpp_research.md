# Research: sources/desktop/qtbase/tests/manual/sandboxed_file_access/tst_sandboxed_file_access.cpp

Source group: `group-017321-a93ece38fef9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/sandboxed_file_access/CMakeLists.txt`
- Purpose: builds a **manual Qt test app** (`tst_manual_sandboxed_file_access`) for Apple sandboxed file-access behavior.
- Important configuration:
  - Standalone-test bootstrap via `Qt6BuildInternals` when not in full Qt build.
  - Links `Qt::CorePrivate`, `Qt::Widgets`, `Qt::Test`.
  - Forces `tst_sandboxed_file_access.cpp` to `OBJCXX` to allow Objective-C++ + Foundation usage.
  - On macOS: bundle app, attach `app.entitlements`, configure code-sign entitlements, embed `libqcocoa.dylib` into `PlugIns/platforms`, and enable `QTEST_THROW_ON_FAIL`/`QTEST_THROW_ON_SKIP`.
  - Selects `Info.plist.ios` vs `Info.plist.macos` and sets as bundle plist.
  - Installs target and generates deploy script with `qt_generate_deploy_app_script`.
- Dependencies: Apple bundle/signing flow, Qt deployment tooling, Cocoa platform plugin path (`${QT6_INSTALL_PREFIX}/${QT6_INSTALL_PLUGINS}/platforms/libqcocoa.dylib`).
- Integration role: packaging glue so the manual test runs as a properly signed sandboxed bundle (critical for security-scoped access tests).
- Risks:
  - Hard dependency on install-time plugin path may break in atypical build/install layouts.
  - Non-Xcode generator path relies on `RESOURCE` workaround; packaging drift is possible.
  - Requires Apple-specific toolchain/signing behavior; cross-platform expectations do not apply.
- Study notes: verify that deployment/install artifact actually contains entitlements + Cocoa plugin, or sandbox behavior tests can fail for packaging reasons rather than Qt logic.

---

### FILE: `sources/desktop/qtbase/tests/manual/sandboxed_file_access/Info.plist.ios`
- Purpose: iOS bundle metadata for the manual sandbox test app.
- Important keys:
  - App identity/version (`CFBundleIdentifier`, `CFBundleExecutable`, versions).
  - Platform/runtime constraints (`LSRequiresIPhoneOS`, `MinimumOSVersion=17`, `UIRequiredDeviceCapabilities=arm64`).
  - Document integration: `CFBundleDocumentTypes` with `public.text`.
  - `UISupportsDocumentBrowser=true` to participate in Files/document workflows.
  - Orientation/device family coverage includes iPhone + iPad.
- Dependencies: iOS document browser / “Open With” flow, launch storyboard (`LaunchScreen`).
- Integration role: enables file handoff/user-selected document flows needed by sandbox/security-scoped manual scenarios.
- Risks:
  - Generated toolchain metadata (`DT*`, build numbers) is environment-specific and can stale.
  - Broad document type (`public.text`) may expose the app widely in share/open targets.
- Study notes: confirm document/browser keys align with `fileOpenEvent()` test expectations.

---

### FILE: `sources/desktop/qtbase/tests/manual/sandboxed_file_access/Info.plist.macos`
- Purpose: macOS bundle metadata for the same manual sandbox test app.
- Important keys:
  - App identity (`CFBundleIdentifier=io.qt.dev...`, executable/name/version).
  - Platform constraints (`CFBundleSupportedPlatforms=MacOSX`, `LSMinimumSystemVersion=13`).
  - App class (`NSPrincipalClass=NSApplication`) and graphics switching support.
  - Document handling via `CFBundleDocumentTypes` (`public.text`, role `Editor`).
- Dependencies: Finder “Open With” / file-association behavior on macOS.
- Integration role: declares app as a document-opening target so file-open event and scoped access paths are testable.
- Risks:
  - Like iOS plist, `DT*` fields are generated build metadata and not portable signals.
  - Document-type registration can affect local app association behavior during manual testing.
- Study notes: macOS identifier matches CMake bundle identifier path; keep aligned with signing/entitlement identity.

---

### FILE: `sources/desktop/qtbase/tests/manual/sandboxed_file_access/app.entitlements`
- Purpose: minimal sandbox entitlements for macOS app sandbox testing.
- Important keys:
  - `com.apple.security.app-sandbox=true`
  - `com.apple.security.files.user-selected.read-write=true`
- Dependencies: Apple code signing + sandbox enforcement.
- Integration role: foundational permission model for all “user-selected file access” scenarios in the test.
- Risks:
  - Intentionally narrow entitlement set; operations outside user-selected scope should fail by design.
  - If entitlements are missing at sign/package time, test outcomes become invalid.
- Study notes: this file is central to interpreting pass/fail of non-container path operations.

---

### FILE: `sources/desktop/qtbase/tests/manual/sandboxed_file_access/tst_sandboxed_file_access.cpp`
- Purpose: interactive/manual QtTest suite validating sandboxed file access, persistence, directory access, and file-open integration on macOS/iOS.
- Important symbols/flows:
  - Class `tst_SandboxedFileAccess` with slots covering read/write/remove/trash, standard paths, restart persistence, directory and file-open event behavior.
  - Helpers: `writeFile`, `readFile`, `getFileName`, `sandboxPath`, `bundlePath`.
  - `initTestCase()` shows a widget and waits for exposure; `main()` runs `QTest::qExec` via queued invocation while `QApplication` event loop is active.
  - `cleanupTestCase()` edits `SecurityScopedBookmarks.plist` in app support and preserves only paths recorded in `m_persistedFileNames`.
  - `QSettings` used to alternate behavior across restarts (`savedFile`, `savedDirectory`) to test persisted access.
  - macOS internal hook: `qt_mac_ensureResponsible` under `Q_OS_MACOS && QT_BUILD_INTERNAL`.
- Dependencies:
  - QtCore/Widgets/Test, Objective-C Foundation (`NSURL`, NSDictionary plist I/O), Apple file-open events.
  - Requires user interaction: dialogs, drag/drop or Open With, repeated launches.
- Integration role: end-to-end behavioral validation of Qt + Apple sandbox + security-scoped bookmark lifecycle in a real bundle app, not a pure unit test.
- Risks:
  - Manual/interactive nature makes it non-deterministic in CI.
  - Many paths rely on user selection; cancellation can produce empty path and immediate assertion failures.
  - Cleanup mutates bookmark persistence data; behavior depends on prior runs and app state.
  - `QEXPECT_FAIL` documents known iOS HomeLocation writability mismatch.
  - 30s timeout in `fileOpenEvent()` can fail under slow/manual operation.
- Study notes:
  - Pay special attention to canonical vs non-canonical path checks; they probe sandbox scope handling.
  - Restart-dependent tests (`readFileAfterRestart`, `directoryAccess`) require at least two runs to validate full cycle.
  - If debugging failures, separate packaging/signing issues from runtime Qt file API behavior first.

