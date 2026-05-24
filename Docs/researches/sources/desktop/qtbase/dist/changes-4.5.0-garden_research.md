# Research: sources/desktop/qtbase/dist/changes-4.5.0-garden

Source group: `group-013389-2cd1099ad127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/dist/changes-4.4.0`
- **Purpose:** Major release note for Qt 4.4.0; records new modules/classes, broad API additions, platform/toolchain changes, and compatibility/behavior changes from 4.3.x.
- **Important symbols/configuration:** `Q_EMIT`, `QAtomicInt/QAtomicPointer`, `QFile::map/unmap`, `QPrinterInfo`, `QPlainTextEdit`, `QFormLayout`, `QSystemSemaphore`, `QSharedMemory`, `QLocalServer/QLocalSocket`; build/config flags like `-reduce-exports`, `-qtlibinfix`, `-qtnamespace`; env vars like `QT_NO_THREADED_GLIB`.
- **Dependencies:** Third-party bumps/additions are central: SQLite 3.5.4, libpng 1.2.25, CLucene, WebKit, Phonon, OpenSSL runtime loading changes.
- **Integration role:** Acts as the baseline contract for 4.4.x behavior and migration, including explicit “Important Behavior Changes” (event filter thread affinity, `QPixmap` GUI-thread requirement, `QReadWriteLock` recursion defaults, `QDateTime::fromString` locale behavior, platform-specific binary caveats).
- **Risks:** Very high regression surface due to large cross-module touch (painting, model/view, networking, SSL, printing, platform backends); subtle runtime breaks likely if code depended on previous defaults.
- **Study notes:** Treat this as the canonical 4.3→4.4 migration map; prioritize behavior-change section and security/network/printing/threading entries before feature-level deltas.

## FILE: `sources/desktop/qtbase/dist/changes-4.4.1`
- **Purpose:** Bug-fix release notes for 4.4.1, source/binary compatible with 4.4.0.
- **Important symbols/configuration:** Security/network fixes around `QSslSocket`, `QHttp`, `QNetworkAccessManager`; rendering stability in `QPainter`, `QOpenGLPaintEngine`, `QGLContext`; Unix behavior change: `qFatal`/`Q_ASSERT` now always trigger `SIGABRT`.
- **Dependencies:** libpng updated to 1.2.29; many QtWebKit fixes indicate active dependency stabilization.
- **Integration role:** Stabilization patch level that hardens 4.4.0 regressions (model/view, graphics view, SSL cert/default CA handling, platform-specific crashes).
- **Risks:** Behavioral shift in assert/fatal handling can affect crash/reporting workflows; SSL/HTTP fixes imply previous security-sensitive edge cases.
- **Study notes:** For incident triage on 4.4.x, check this file first for known regressions in WebKit, networking, painter pipeline, and platform event handling.

## FILE: `sources/desktop/qtbase/dist/changes-4.4.2`
- **Purpose:** Bug-fix release notes for 4.4.2, compatible with 4.4.1/4.4.0.
- **Important symbols/configuration:** Core fixes in `QFlags::testFlag`, `QThreadPool` shutdown semantics via app destructor wait, many `QPainter/QPixmap/QImage` correctness fixes, network proxy/HTTP handling, `QHelp` indexing updates.
- **Dependencies:** Strong platform-driver maintenance (DirectFB/LinuxFB/VNC/S60/Windows CE); no major new third-party version callouts.
- **Integration role:** Consolidates correctness/perf fixes after 4.4.1, especially around painting, model/view stability, threading shutdown, and cross-platform printing/input behavior.
- **Risks:** Threadpool shutdown change can alter teardown timing; broad paint/pixmap changes can expose latent assumptions in custom rendering code.
- **Study notes:** Useful as the “stability floor” for 4.4.x deployments; compare with 4.4.0 behavior changes to separate intended change vs regression fix.

## FILE: `sources/desktop/qtbase/dist/changes-4.4.3`
- **Purpose:** Rebranding-only release note; explicitly same code as 4.4.2.
- **Important symbols/configuration:** No API/ABI/runtime changes; branding and legal ownership metadata update.
- **Dependencies:** None changed technically.
- **Integration role:** Administrative release marker in version history.
- **Risks:** Minimal technical risk; possible compliance/documentation implications due to copyright transfer.
- **Study notes:** Treat as equivalent to 4.4.2 for engineering behavior.

## FILE: `sources/desktop/qtbase/dist/changes-4.4.4-temple`
- **Purpose:** Qt for S60-specific release notes (“Temple”); explicitly no compatibility guarantee with other versions.
- **Important symbols/configuration:** Heavy `qmake`/Symbian packaging changes (`no_icon`, `MMP_RULES`, `stdbinary`, `.pkg` dependency model, EPOCROOT handling), S60 ports of `QSharedMemory/QSystemSemaphore/QtXml/QtScript/QtSvg`, SSL support in QtNetwork.
- **Dependencies:** Symbian toolchain/environment coupling, package signing/capability tooling (`createpackage`, `patch_capabilities.pl`), UID handling for libs/plugins.
- **Integration role:** Platform porting milestone; extends S60 module coverage and build/deployment mechanics rather than mainline desktop Qt evolution.
- **Risks:** Explicit source/binary incompatibility warning; high migration risk for existing S60 builds and packaging scripts.
- **Study notes:** Read alongside S60 mkspec/qmake rules; this file is primarily operational for Symbian build/release engineering.

## FILE: `sources/desktop/qtbase/dist/changes-4.5.0`
- **Purpose:** Major release note for Qt 4.5.0 over 4.4.x; introduces substantial features plus optimizer and behavior updates.
- **Important symbols/configuration:** New capabilities include HTTP disk caching (`QAbstractNetworkCache`, `QNetworkDiskCache`), `QSharedPointer/QWeakPointer`, `QScriptTools`, `QTextDocumentWriter`, translucent windows (`Qt::WA_TranslucentBackground`), `QT4_IM_MODULE`, new window hints, richer graphics/item APIs.
- **Dependencies:** SQLite updated to 3.5.9; QtWebKit/QtXmlPatterns/Phonon/network stack remain prominent ecosystem components.
- **Integration role:** Defines new 4.5 feature surface while keeping 4.4 binary compatibility; also formalizes behavior shifts (native dialogs usage on Mac in instance APIs, tab handling in graphics text/view, locale/palette propagation rules).
- **Risks:** Behavior changes in dialogs, focus/tab propagation, palette/font precedence, and `WA_PaintOnScreen` semantics may silently alter UI behavior.
- **Study notes:** For 4.4→4.5 migration, pair “New features” with “Important Behavior Changes”; many regressions will come from changed defaults, not missing APIs.

## FILE: `sources/desktop/qtbase/dist/changes-4.5.0-garden`
- **Purpose:** Qt for S60 “Garden” pre-release notes based on 4.5; focused on native S60 GUI integration and port maturity.
- **Important symbols/configuration:** New `qtmain` static lib replacing direct `libcrt0` path for many apps; `QS60Style`; input method integration via `QInputMethodEvent` + `WA_InputMethodEnabled`; qmake additions (`QMAKE_EXTRA_TARGETS`, `ICON`, `RSS_RULES`, `BLD_INF_RULES`).
- **Dependencies:** Deep Symbian native stack integration (`CCoeControl`, Avkon loop, S60 FEP); optional STL support via `-stl`.
- **Integration role:** Bridges Qt 4.5 core with S60-native lifecycle/event/presentation behavior; adds deployment/build-system conventions for emulator/hardware.
- **Risks:** Pre-release nature and non-public internals imply unstable APIs/behavior; build and runtime tightly tied to Symbian environment details.
- **Study notes:** Use as S60 porting progress artifact, not as general Qt baseline; cross-check with mainstream 4.5.0 changes for non-S60 behavior.

## FILE: `sources/desktop/qtbase/dist/changes-4.5.1`
- **Purpose:** Bug-fix release notes for 4.5.1, compatible with 4.5.0.
- **Important symbols/configuration:** Broad fixes across threading (`QAbstractEventDispatcher`, `QThread` docs), networking (`QAbstractSocket`, `QAuthenticator`, `QLocalSocket`), model/view, rendering, platform backends; Cocoa build-key change noted (plugin compatibility impact).
- **Dependencies:** Ongoing QtWebKit and DB driver fixes; Phonon/GStreamer platform notes; macdeployqt improvements.
- **Integration role:** First stabilization pass for 4.5.0 feature set, with emphasis on regressions in graphics view, file dialogs, stylesheets, platform-specific behavior, and tooling (Designer/Linguist/uic/qmake).
- **Risks:** Cocoa plugin build-key change can break binary plugin interoperability with 4.5.0-built Cocoa plugins; many fixes indicate high churn areas.
- **Study notes:** If targeting early 4.5 deployments, this file is essential for patch-level acceptance criteria, especially on Mac/Cocoa and graphics/model-view heavy apps.

