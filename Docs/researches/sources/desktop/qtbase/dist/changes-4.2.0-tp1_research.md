# Research: sources/desktop/qtbase/dist/changes-4.2.0-tp1

Source group: `group-013387-a399a6435e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [changes-3.3.0-b1](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.0-b1)
- **Purpose:** Major Qt 3.3 baseline change log (feature release, not just fixes) and compatibility statement vs 3.2.x.
- **Important symbols/configuration:** `QLocale` introduction; IPv6 APIs in `QSocketDevice`, `QHostAddress`, `QDns`; widget state APIs (`QWidget::setWindowState`, `windowState`, opacity APIs); qmake PCH via `PRECOMPH`; configure flags like `-dlopen-opengl`, `-qt-sql-sqlite`, `-plugin-sql-sqlite`.
- **Dependencies:** Adds/expands SQL drivers (SQLite bundled, InterBase/Firebird support), ActiveQt/.NET interop paths (COM, managed C++).
- **Integration role:** Establishes many APIs later patched in 3.3.1+; important migration anchor for 3.2-era apps.
- **Risks:** ActiveQt serialization/version changes may break existing storage; obsoleted event/types (`Show*` replaced by `WindowStateChange`); compiler/platform support churn.
- **Study notes:** Track first appearance of APIs that later get behavioral bugfixes (`setWindowState`, locale conversions, IPv6/socket stack, ActiveQt marshalling).

## [changes-3.3.1](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.1)
- **Purpose:** First Qt 3.3 bugfix release with explicit forward/backward source+binary compatibility.
- **Important symbols/configuration:** Fixes around `setWindowState`, `windowOpacity`, `QString::sprintf` UTF-8 behavior, `QHttp` header parsing, and PCH/Platform SDK include handling.
- **Dependencies:** SQLite build fix on Solaris; Windows header dependency reduction (`winsock2.h` issue).
- **Integration role:** Stabilizes major 3.3.0 features across Windows/Mac/X11/Embedded without API expansion.
- **Risks:** Behavior corrections (especially text encoding and window state) can change runtime results compared with 3.3.0.
- **Study notes:** Compare 3.3.0 vs 3.3.1 specifically for encoding, modal DnD/dialog behavior, and layout/fullscreen edge cases.

## [changes-3.3.2](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.2)
- **Purpose:** Broad bugfix release for 3.3.x with many correctness and stability fixes.
- **Important symbols/configuration:** Adds `QT_QLOCALE_USES_FCVT` compile macro for non-IEEE FP systems; extensive fixes in `QString`, `QSocket`, `QSql`, `QWidget` window-state path, and platform event handling.
- **Dependencies:** SQLite updated to `2.8.13`; numerous compiler/build portability fixes (AIX/Tru64/HP-UX/Intel/MinGW).
- **Integration role:** Hardening release for production across desktop and embedded targets.
- **Risks:** Locale-number conversion semantics changed to current locale; network/socket bugfixes may alter edge-case timing and error signaling.
- **Study notes:** If reproducing old bugs, check this release first for `QSql` encoding corruption, `QSocket` multi-connect issues, and X11 font stack behavior.

## [changes-3.3.3](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.3)
- **Purpose:** Continued stabilization release with many UI/input/font/rendering fixes.
- **Important symbols/configuration:** `moc` parser improvement (`const` substring in classnames); fixes across `QImage`, `QFontDatabase`, `QThread`, DnD, and widget/window state handling.
- **Dependencies:** Includes libPNG overflow fix; broad platform/toolchain maintenance.
- **Integration role:** Reduces crash/leak surface in core widgets, text engines, and platform style implementations.
- **Risks:** Security and parser fixes can affect behavior of malformed images/files that previously “worked”.
- **Study notes:** Good reference for font/rendering regressions and platform-specific DnD/window-manager interoperability.

## [changes-3.3.5](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.5)
- **Purpose:** Large bugfix rollup release with security and toolchain updates.
- **Important symbols/configuration:** Adds support statements for Mac OS X Tiger, VS2005, GCC4; many qmake/Designer/Linguist/Assistant fixes.
- **Dependencies:** Security patches for zlib (`CAN-2005-1849`, `CAN-2005-2096`); FreeType upgraded `2.0.9 -> 2.1.9`.
- **Integration role:** Important “safe baseline” for late Qt 3.3 deployments, especially on newer compilers.
- **Risks:** Build-key/compiler transitions may require plugin rebuilds; many behavior fixes in SQL drivers can surface latent app assumptions.
- **Study notes:** Prioritize this file for security posture and for diagnosing gcc4/VS2005 era build mismatches.

## [changes-3.3.6](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.6)
- **Purpose:** Small bugfix/portability release.
- **Important symbols/configuration:** Intel Mac build support (manual universal build via `lipo`); gcc 4.x build key change note.
- **Dependencies:** Translation updates contributed by Novell.
- **Integration role:** Transitional release for PPC->Intel Mac era packaging.
- **Risks:** Plugin ABI/build-key mismatch unless plugins are rebuilt or configure behavior is altered.
- **Study notes:** Treat as build/distribution guidance more than runtime API change.

## [changes-3.3.7](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.7)
- **Purpose:** Minimal security bugfix release.
- **Important symbols/configuration:** `QImage` transformation hardening for untrusted sources.
- **Dependencies:** None newly introduced in note.
- **Integration role:** Security patch checkpoint in 3.3 line.
- **Risks:** None noted beyond image-processing behavioral change for malformed inputs.
- **Study notes:** Include in any vulnerability timeline for Qt3 image pipeline.

## [changes-3.3.8](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-3.3.8)
- **Purpose:** Final 3.3.x-era bugfix/security maintenance release.
- **Important symbols/configuration:** Fixes in `QHttp`, `QTextEdit`, `QTable`, `QFileDialog`, SQL plugins, and platform regressions.
- **Dependencies:** Multiple libpng/freetype CVE fixes (`CVE-2006-3334`, `CVE-2006-5793`, `CVE-2006-0747`, `CVE-2006-1861`, `CVE-2006-2661`), plus memory leak/security hardening.
- **Integration role:** Security-critical update level for legacy Qt 3.3 deployments.
- **Risks:** Third-party library behavior changes may alter decoding tolerance of malformed assets.
- **Study notes:** Strong source for SBOM/security mapping of bundled third-party code in late Qt3.

## [changes-4.0.1](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.0.1)
- **Purpose:** Early Qt4 corrective release with an explicit meta-object safety notice.
- **Important symbols/configuration:** Signal/slot type names must be fully qualified in declarations/connections (e.g., `QAbstractSocket::SocketError`).
- **Dependencies:** Exports `QX11EmbedContainer`/`QX11EmbedWidget`; SGI Altix support added.
- **Integration role:** Critical compatibility/pitfall note for Qt3->Qt4 migration correctness.
- **Risks:** Source changes required for older 4.0.0 style connects; some apps built against 4.0.1 cannot link against 4.0.0 due to exported symbol changes.
- **Study notes:** Pair with moc/porting-tool updates when auditing early Qt4 migration bugs.

## [changes-4.1.0](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.1.0)
- **Purpose:** Major feature release for Qt4 line, binary-compatible with 4.0.x.
- **Important symbols/configuration:** Adds/expands QtSvg, PDF backend, QTestLib, proxy/network enhancements, many new classes and properties; `QT_NO_KEYWORDS`/`Q_SIGNALS`/`Q_SLOTS`; `CONFIG += no_keywords`; static plugin linking; `FORMS3`.
- **Dependencies:** Third-party upgrades (`zlib 1.2.3`, `FreeType 2.1.10`, `SQLite 3.2.7`).
- **Integration role:** Establishes the 4.1 API surface used by later 4.1.x bugfix/optimization releases.
- **Risks:** Large behavioral deltas despite binary compatibility; migration-sensitive areas include model/view, painter/text, and plugin/export semantics.
- **Study notes:** Use as authoritative “what landed in 4.1” baseline before reading 4.1.1/4.1.3/4.1.4 deltas.

## [changes-4.1.0-rc1](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.1.0-rc1)
- **Purpose:** 4.1 pre-release candidate snapshot of major features.
- **Important symbols/configuration:** Lists precursor names/structures (`QSortingProxyModel`, `QFilteringProxyModel`, `QtForm`/`QForm::Loader`) that differ from final 4.1 naming in places.
- **Dependencies:** Same broad third-party upgrade intent as final 4.1.0.
- **Integration role:** Historical staging document; useful for tracking rename/API churn between RC and final.
- **Risks:** Do not treat as final API contract; some class/tool names changed by release.
- **Study notes:** Compare against `changes-4.1.0` to identify finalized nomenclature and behavior.

## [changes-4.1.1](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.1.1)
- **Purpose:** First 4.1 bugfix release with compatibility guarantees.
- **Important symbols/configuration:** Fixes in moc parsing/generation, configure switches (`-no-sql-mysql`, `-no-qt3support`), Designer/uic/lupdate, and many core classes (`QFileDialog`, `QAbstractItemView`, `QTextEdit`, `QProcess`, etc.).
- **Dependencies:** Adds translation pack notes (e.g., Simplified Chinese).
- **Integration role:** Stabilizes the large 4.1.0 feature surface for production.
- **Risks:** Behavioral corrections in model/view, I/O, and signals can affect tests that relied on pre-fix quirks.
- **Study notes:** Good regression index for “4.1.0 worked oddly” reports.

## [changes-4.1.11](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.1.11)
- **Purpose:** Optimization-focused refresh of 4.1.4 (not feature-heavy).
- **Important symbols/configuration:** Performance tweaks in `QByteArray`, `QFSFileEngine`, `QSettings`, `QString`; `QDateTimeEdit` UX tweak.
- **Dependencies:** SQLite driver updated to `3.3.5`.
- **Integration role:** Performance maintenance point for long-lived 4.1 branches.
- **Risks:** Low API risk; mostly runtime/perf behavior changes.
- **Study notes:** Useful when analyzing 4.1 perf-only backports.

## [changes-4.1.3](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.1.3)
- **Purpose:** Broad 4.1 bugfix release across tools, Qt3Support, and core libraries.
- **Important symbols/configuration:** Many fixes in Designer/uic/uic3/qt3to4; heavy model/view, text, SQL, and platform reliability updates.
- **Dependencies:** No major third-party bump called out; mostly framework fixes.
- **Integration role:** Mid-cycle stabilization release before 4.1.4/4.1.5.
- **Risks:** Some interaction behavior changed (selection, editing triggers, modal handling).
- **Study notes:** Strong reference for legacy Qt3Support migration edge cases.

## [changes-4.1.4](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.1.4)
- **Purpose:** Bugfix release with compiler/config coverage and rendering stability fixes.
- **Important symbols/configuration:** Configure fixes for `-no-qt3support`, icc/tru64/MySQL/ODBC builds; painter and model/view crash/assert fixes.
- **Dependencies:** Platform-specific tuning (Windows/X11/Qtopia Core), no major third-party bump listed.
- **Integration role:** Hardening step for toolchain breadth and runtime stability.
- **Risks:** Build-path changes can alter CI outcomes across older compilers.
- **Study notes:** Check when triaging toolchain-specific regressions in 4.1 branches.

## [changes-4.1.5](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.1.5)
- **Purpose:** Minimal security patch release.
- **Important symbols/configuration:** `QImage` transform fix for untrusted sources.
- **Dependencies:** None noted.
- **Integration role:** Security-only patch point in 4.1 line.
- **Risks:** Potential behavior change on malformed image inputs.
- **Study notes:** Include in vulnerability remediation matrix with 3.3.7/4.2.1 analogs.

## [changes-4.2.0](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.2.0)
- **Purpose:** Major feature release (binary-compatible with 4.1.x for Qt; Qtopia device API has explicit incompatible areas).
- **Important symbols/configuration:** Introduces major frameworks/features (`QGraphicsView`, stylesheets, `QSystemTrayIcon`, `QCompleter`, `QDataWidgetMapper`, `QFileSystemWatcher`, `QtDBus`, undo framework, `QCalendarWidget`, etc.); extensive model/view and text APIs; build options (`-system-sqlite`, `Q_REQUIRED_RESULT`, populated build key).
- **Dependencies:** Drops MySQL 3 support; updates SQLite `3.3.6`, FreeType `2.2.1`, libpng `1.2.10`.
- **Integration role:** Key transition release for modern Qt4 application architecture and tooling.
- **Risks:** Very large behavioral surface change; Qtopia graphics/device APIs require recompilation.
- **Study notes:** Treat as a migration epic: style sheets, Graphics View, model/view behavior, and printing stack are high-impact areas.

## [changes-4.2.0-tp1](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.2.0-tp1)
- **Purpose:** Tech preview notice for upcoming 4.2 features.
- **Important symbols/configuration:** No detailed API list; points users to provide feedback via preview mailing list.
- **Dependencies:** Not detailed in this file.
- **Integration role:** Historical milestone marker, not a reliable implementation reference.
- **Risks:** Insufficient detail for engineering decisions.
- **Study notes:** Use only as timeline context; rely on final `changes-4.2.0` for actionable details.

## [changes-4.2.1](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/dist/changes-4.2.1)
- **Purpose:** Minimal 4.2 bugfix/security release.
- **Important symbols/configuration:** `QImage` untrusted transform security fix.
- **Dependencies:** None listed.
- **Integration role:** Immediate post-4.2.0 security patch point.
- **Risks:** Potential behavior change when handling malformed/hostile image transforms.
- **Study notes:** Same security theme as `3.3.7` and `4.1.5`; useful for cross-branch patch lineage.

