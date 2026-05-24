# Research: sources/desktop/qtbase/dist/changes-4.3CEsweetandsour

Source group: `group-013388-ff097e4e121a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/dist/changes-4.2.2`
- **Purpose:** Patch-level changelog for Qt 4.2.2; emphasizes source/binary compatibility with 4.2.0 and runtime compatibility with 4.1/4.0 apps.
- **Important symbols/config:** Build/runtime knobs and APIs repeatedly touched include `QT_NO_TOOLTIP`, `QT_NO_STATUSBAR`, `Q_ARG`/`Q_RETURN_ARG`, `QSortFilterProxyModel`, `QGraphics*`, `QPainter`, `QFileDialog`, `QWidget`, `QDBus`, platform-specific printing/event-loop behavior.
- **Dependencies:** Security and stability updates for bundled `libpng` (incl. CVE-2006-5793), plus SQL backends (Oracle/PostgreSQL/MySQL), CUPS, X11/Glib, platform compilers.
- **Integration role:** Baseline “stability hardening” release across core widgets, model/view, painting, tooling (`qmake`, `moc`, `rcc`), and platform layers (X11/Windows/Mac/Qtopia Core).
- **Risks:** Broad surface-area fixes mean hidden behavior shifts in item views, painting pipelines, docking/main-window state restore, and SQL/plugin edge cases.
- **Study notes:** For downstream archaeology, treat as a major bug-fix sweep; prioritize regressions in model/view + rendering + platform printing/input paths.

## FILE: `sources/desktop/qtbase/dist/changes-4.2.3`
- **Purpose:** Follow-up bug-fix release for 4.2.x with compatibility guarantees unchanged.
- **Important symbols/config:** Notable toolchain/parser fixes in `lupdate`, `moc`, `uic`; core runtime fixes in `QGraphicsScene/View`, `QSortFilterProxyModel`, `QProcess`, `QTcpSocket/QUdpSocket`, `QText*`, `QTable/QTree/QList` views.
- **Dependencies:** `libpng` null-deref security fix; platform/compiler support updates (UltraSPARC-T1, OpenBSD, qreal!=double builds).
- **Integration role:** Tightens correctness around model/view signal behavior, socket timing/races, and graphics scene lifecycle management.
- **Risks:** Multiple race-condition and signal-ordering fixes can expose app assumptions, especially around proxy models and async sockets.
- **Study notes:** Compare with 4.2.2 for repeated hot spots: item views, graphics view, sockets, and text layout.

## FILE: `sources/desktop/qtbase/dist/changes-4.2CEping`
- **Purpose:** Qt/CE 4.2.x (“Ping”) feature+fix summary.
- **Important symbols/config:** Adds `QtNetwork`, `QFEATURES` system, CE-specific `configure.exe` changes, single-instance launch behavior, CE6 experimental support.
- **Dependencies:** Windows CE runtime/UI constraints; Visual Studio project generation for THUMB.
- **Integration role:** Early CE branch expansion from base UI stack toward networking and feature-gated builds.
- **Risks:** CE-native UX/launch semantics differ from desktop; feature gating (`QFEATURES`) can create variant behavior across builds.
- **Study notes:** Use as CE branch milestone: networking introduction + footprint-focused style/resource trimming.

## FILE: `sources/desktop/qtbase/dist/changes-4.3.0`
- **Purpose:** Major feature release from 4.2.x to 4.3 with binary compatibility and large API/tooling expansion.
- **Important symbols/config:** New classes/APIs include `QAuthenticator`, `QCryptographicHash`, `QDirIterator`, `QColumnView`, `QMdiArea/QMdiSubWindow`, `QWizard`, SSL stack (`QSsl*`), threading/event additions (`Qt::BlockingQueuedConnection`, posted event priorities, `QThread::idealThreadCount()`), style-sheet expansion.
- **Dependencies:** Upgrades/additions: SQLite 3.3.17, FreeType 2.3.4, libpng 1.2.16, libtiff 3.8.2; broader platform support (MinGW/MSYS, HP-UX Itanium, Mac 64-bit, OpenGL ES/Qtopia changes).
- **Integration role:** Foundational 4.3 baseline; introduces many later-fixed behaviors in 4.3.1+ and redefines UI/network/graphics/tooling capabilities.
- **Risks:** Very high change volume across ABI-stable but behavior-changing paths (graphics view internals, layout semantics, style sheets, SSL/network stack, Qtopia API changes).
- **Study notes:** Treat as anchor release; map later bug-fix files against new APIs/features introduced here.

## FILE: `sources/desktop/qtbase/dist/changes-4.3.1`
- **Purpose:** First stabilization pass for 4.3.0.
- **Important symbols/config:** Regression fixes across `QGraphicsView`, `QMdi*`, `QNetworkProxy`, `QSslSocket`, `QProcess`, print stack, and item/view persistence.
- **Dependencies:** FreeType CVE-2007-2754 fix; SQLite spawn FD inheritance fix; Intel C++ 10 support.
- **Integration role:** Hardens initial 4.3 feature set, especially networking/SSL and Mac unified-toolbar behavior.
- **Risks:** Fixes for regressions imply apps depending on buggy 4.3.0 behavior may observe changes; some items marked as “Important Behavior Changes” (e.g., `QScrollArea` micro-focus behavior).
- **Study notes:** Prioritize if debugging early 4.3 regressions, especially around proxies, OpenGL paint, and modal/tool window stacking.

## FILE: `sources/desktop/qtbase/dist/changes-4.3.2`
- **Purpose:** Continued bug-fix and build/toolchain hardening for 4.3 line.
- **Important symbols/config:** Style-sheet engine fixes (`QStyleSheetStyle` leak/stack overflow), `QHttp` proxy/auth correctness, file dialog robustness, long-path handling (`QDir`/`QDirIterator`), UTF-8 codec safety, GL/graphics fixes.
- **Dependencies:** Compiler note updates (Intel ICC), HP-UX 32-bit Itanium support, qmake/link-order fixes (`QTPLUGIN` ordering), lupdate/lrelease XML parser crash handling.
- **Integration role:** Improves reliability in day-to-day app operations (dialogs, network POST/proxy, model/view interactions, painting precision).
- **Risks:** Behavior shifts in style-sheet and network/proxy paths can alter UI rendering and transport flow in edge deployments.
- **Study notes:** Good checkpoint for “stability before late 4.3”; especially relevant for apps heavy on style sheets and HTTP proxying.

## FILE: `sources/desktop/qtbase/dist/changes-4.3.3`
- **Purpose:** Additional 4.3 bug-fix release with legal/build updates.
- **Important symbols/config:** Build fixes include C++0x `>>` template parsing in `moc`, missing `QSsl` forwarding header; runtime fixes in `QDockWidget`, `QMainWindow`, `QPainterPath`, `QTreeView`, `QProcess`.
- **Dependencies:** Platform-specific corrections for X11/CUPS/HP-UX, Windows GL pixel buffer handling, Mac deploy compatibility.
- **Integration role:** Refines tooling compatibility and high-impact UI/painting correctness after 4.3.2.
- **Risks:** Geometry/state restore and complex painter-path operations remain sensitive integration points.
- **Study notes:** If build breaks involve modern template syntax or SSL includes in 4.3-era code, this file is key.

## FILE: `sources/desktop/qtbase/dist/changes-4.3.4`
- **Purpose:** Bug-fix release with legal update (GPLv3 in OSS editions) and focused runtime regressions.
- **Important symbols/config:** Critical fixes in `QCoreApplication` event ordering, static-build plugin loading (`QApplication`), `QSslSocket` verification/disconnect issues, UNC/file dialog behavior, and Windows raster/OpenGL resource handling.
- **Dependencies:** Build-system dependency escaping improvements for MinGW; Windows/Mac/Qtopia platform fixes.
- **Integration role:** Stabilizes security-sensitive and deployment-sensitive paths (SSL verification, static linking behavior).
- **Risks:** Security fix in `QSslSocket` indicates prior trust-chain risk; static-build plugin autoload bug could crash legacy packaged apps.
- **Study notes:** Mandatory reference when auditing 4.3 SSL behavior or static-Qt deployment crashes.

## FILE: `sources/desktop/qtbase/dist/changes-4.3.5`
- **Purpose:** Final 4.3.x bug-fix snapshot in this set, including tool bootstrap and security updates.
- **Important symbols/config:** Fixes bootstrapped tool crashes/infinite loops (`qmake/moc/uic/rcc`), build-key generation, `QPainter` raster FPE/div-by-zero cases, `QWizard` accessibility/Aero assumptions, widget/MDI stability.
- **Dependencies:** `libpng` CVE-2008-1382 security fix.
- **Integration role:** Late-cycle hardening for both developer toolchain and runtime raster/GUI stability.
- **Risks:** Toolchain fixes suggest potential corrupted generated artifacts in earlier 4.3.x builds; raster math edge cases could be crash-prone in graphics-heavy apps.
- **Study notes:** Use as “end-of-line” patch reference before migrating to 4.4+.

## FILE: `sources/desktop/qtbase/dist/changes-4.3CE-tp1`
- **Purpose:** Qt/CE 4.3 technical preview (“Feierabend”) release notes.
- **Important symbols/config:** Packaging upgrades (precompiled platform tools), CE UI/file-dialog fallback logic, CE6 support in `QSysInfo`, plugin-path fix in `QLibraryInfo`, 16-bit buffer selection in paint engine.
- **Dependencies:** Windows CE SDK capabilities (native dialogs, bit depth, MAX_PATH behavior).
- **Integration role:** Bridges CE branch toward 4.3 feature baseline with practical deployment/tooling fixes.
- **Risks:** Device/SDK variability is high; fallback paths (dialogs, file engine workarounds) may diverge strongly by target.
- **Study notes:** Useful for CE deployment diagnostics, especially plugin path discovery and storage/path quirks.

## FILE: `sources/desktop/qtbase/dist/changes-4.3CEconan`
- **Purpose:** Qt/CE 4.3 “Conan the Librarian” feature release for SQL and tooling maturity.
- **Important symbols/config:** Adds `QtSql`, `QSqlite` plugin, 16-bit painting engine, CE test/deploy options (`cetest -conf/-f`), cross-compilation parameters.
- **Dependencies:** `zlib` build logic, CE-specific filesystem/model/watcher behaviors, minimal `qfeature` configurations.
- **Integration role:** Expands CE from GUI-centric stack to data-driven apps with SQL support and richer deployment automation.
- **Risks:** Feature gating/minimal builds may omit assumptions; SQL plugin addition introduces ABI/config dependency on SQLite packaging.
- **Study notes:** Key CE milestone for DB-capable embedded apps and automated deployment workflows.

## FILE: `sources/desktop/qtbase/dist/changes-4.3CEkicker`
- **Purpose:** Qt/CE 4.3 “Kicker” integration release aligned with Qt 4.3 plus module growth.
- **Important symbols/config:** Adds `QtXml`, `QtSvg`, fuller `QCursor` support (SDK-dependent), temporary `sdkscanner` tool, CE6/network mkspec fixes.
- **Dependencies:** Windows CE SDK cursor/network capabilities; path handling in `QFileIconProvider`/`QFsFileEngine`; WIMMXT support.
- **Integration role:** Broadens CE module parity and improves portability across SDK variants.
- **Risks:** “SDK supports it” qualifiers imply runtime capability variance; configure host/target sanity checks are critical.
- **Study notes:** Track when evaluating CE module availability and cursor/drag-drop behavior by platform SDK.

## FILE: `sources/desktop/qtbase/dist/changes-4.3CEsweetandsour`
- **Purpose:** Qt/CE 4.3 “SweetAndSour” release adding scripting and architecture support.
- **Important symbols/config:** Adds `QtScript`, `cetest/QtRemote`, MIPS/SH4 support; deployment recursion fix in `qmake`; CE6 `DuplicateHandle` support in `QProcess`.
- **Dependencies:** CE5/CE6 runtime differences, `libpng` workaround for CE5 `strtod` issue, POSIX file-size handling in `QFSFileEngine`.
- **Integration role:** Moves CE toward richer runtime (scripting/remote test) and broader CPU portability.
- **Risks:** Cross-arch and CE-version divergence can produce subtle runtime incompatibilities (process handles, file APIs, bitmap/icon paths).
- **Study notes:** Important for CE portability audits across ARM/MIPS/SH4 and CE5 vs CE6 behavior deltas.

