# Research: sources/desktop/qtbase/dist/changes-3.0.0-beta6

Source group: `group-013386-32b7f6a7b4e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.0-beta1`
- Purpose: First major Qt 3.0 change log; defines the architectural jump from 2.x.
- Important symbols/configuration: New SQL stack (`QSql*`, `QDataTable`, `QDataBrowser`), plugin/component loading (`QLibrary`, `QPluginManager`, `QStyleFactory*`, codec/SQL/style plugin interfaces), docking (`QDockArea`, `QDockWindow`), settings/process (`QSettings`, `QProcess`), rich text/unicode/regex upgrades, new tools (`qmake`, Qt Designer/Linguist/Assistant), large API rename/obsolete lists.
- Dependencies: DB drivers (Oracle/PostgreSQL/MySQL/ODBC), platform-specific behavior (X11/Windows), plugin search paths (`QApplication` library paths), Unicode/BiDi shaping internals.
- Integration role: Canonical baseline for Qt3 migration rules (added/removed classes, renamed containers, macro renames, obsolete APIs).
- Risks: Very high migration risk from Qt 2.x because of broad API churn, removed macros, behavioral event changes, and pending TODO/unstable areas (e.g., accessibility API not in beta1).
- Study notes: Treat as primary “Qt3 porting checklist seed”; pair with later beta files to track reversals and finalization.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.0-beta2`
- Purpose: Beta1→Beta2 delta; explicitly not binary compatible with Beta1.
- Important symbols/configuration: Rewritten `QStyle` API, new `QTabletEvent`/tablet support, `QObject::deferredDelete()`, `QPainter::ClipMode`, SQL driver/plugin updates, process identifier/env support in `QProcess`.
- Dependencies: Wacom drivers (Irix/Windows), SQL plugin source relocation, OpenGL colormap class (`QGLColormap`), OS-specific dir/file behavior.
- Integration role: Records first post-beta redesigns (especially style engine and deferred deletion/event model).
- Risks: ABI break + style API rewrite means custom styles/widgets can break hard.
- Study notes: Compare with beta3/beta4 where style and deletion semantics continue changing.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.0-beta3`
- Purpose: Beta2→Beta3 delta; not binary compatible with Beta2.
- Important symbols/configuration: More style coverage, Designer `.ui.h` split for custom slot code, new `QSound` API direction, `QSqlDriver::hasFeature()` replacing multiple capability methods.
- Dependencies: Toolchain behavior around `uic` and Designer codegen flow, sound backend abstraction changes.
- Integration role: Important for code-generation workflow migration (from inline `.ui` code toward `.ui.h` adjunct files).
- Risks: Build/maintenance risk if project tooling assumes old `.ui` or old SQL capability functions.
- Study notes: This is where Designer source-ownership model becomes much closer to later Qt practice.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.0-beta4`
- Purpose: Beta3→Beta4 delta; not binary compatible.
- Important symbols/configuration: `QStyle` API changed again (`QStyleOption` direction), painter enum rename (`ClipMode`→`CoordinateMode`), many widget behavior/slot promotions, SQL metadata classes (`QSqlFieldInfo`, `QSqlRecordInfo`), `QString::section()` addition and `similarityWith()` removal.
- Dependencies: Plugin compatibility checks in `QLibrary`, printer and rendering behavior across Win/X11.
- Integration role: Stabilization pass of style/rendering contracts and SQL metadata surface.
- Risks: Repeated style API churn; custom painting code may silently misbehave due enum/semantic renames.
- Study notes: Track enum/slot renames carefully in port scripts.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.0-beta5`
- Purpose: Beta4→Beta5 delta; not binary compatible.
- Important symbols/configuration: `QDateTimeEdit` moved out of SQL module to core widgets, class renames in component interfaces, `Qt::Dock*` enum rename precursor noted (`Qt::Top/Bottom/...` renamed), `QProcess` communication APIs.
- Dependencies: UI tool updates (`lupdate`/Designer `.ui.h` handling), printer/env behavior, platform rendering fixes.
- Integration role: Module-boundary cleanup (date/time widgets generalized beyond SQL).
- Risks: Namespace/enum/class rename fallout and generated code drift.
- Study notes: Useful for identifying temporary API names that disappear by release.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.0-beta6`
- Purpose: Final beta-stage cleanup before 3.0 release; not binary compatible with Beta5.
- Important symbols/configuration: QCom withdrawn from 3.0; `QObject::deferredDelete()` renamed `deleteLater()`, plugin model simplified around `QLibrary`.
- Dependencies: Plugin loading remains; COM-like framework intentionally deferred.
- Integration role: Critical historical decision point: component strategy narrowed from QCom to plugin/QLibrary primitives.
- Risks: Any beta code using QCom or `deferredDelete()` must be rewritten.
- Study notes: Treat as authoritative for “what did not ship in 3.0”.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.1`
- Purpose: First 3.0 bugfix release; forward/backward source+binary compatible with 3.0.0.
- Important symbols/configuration: Windows XP style/plugin requirements, major style/RTL polish, many platform-specific bugfixes, tool fixes (`moc`, `uic`, `lupdate`).
- Dependencies: MS Platform SDK for XP style plugin, X11/Xft/multihead specifics, platform IME/printing stacks.
- Integration role: Early stabilization reference for production Qt 3.0 deployments.
- Risks: Behavior changes in style/layout/IME may expose application assumptions despite ABI compatibility.
- Study notes: Good baseline for “minimum safe Qt 3.0 patchlevel”.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.2`
- Purpose: Bugfix release; compatible with 3.0.1.
- Important symbols/configuration: Build portability fixes, BiDi key behavior made configurable via `QSettings` key `qt/useRtlExtensions`, many widget/render/sql fixes.
- Dependencies: Compiler/platform compatibility matrix (SCO, Sun, MIPSpro, VC++.NET).
- Integration role: Adds operational tunability (RTL key handling) and broad runtime stability fixes.
- Risks: Configuration-dependent RTL behavior can change UX if defaults assumed.
- Study notes: Capture `qt/useRtlExtensions` for regression triage in internationalized apps.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.4`
- Purpose: Bugfix release; compatible with 3.0.3.
- Important symbols/configuration: NIS-related printing/config fixes, `QProcess` signal emission reliability, many widget/platform crash and behavior fixes.
- Dependencies: Unix NIS environments, Windows network path handling, Mac DnD edge cases.
- Integration role: Mid-series hardening for enterprise/networked desktop scenarios.
- Risks: Subtle behavior changes in dialogs/destructive close (`deleteLater`) and SQL/UI integration.
- Study notes: Useful for tracking printing/network path regressions.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.7`
- Purpose: Late 3.0.x bugfix release; compatible with 3.0.6.
- Important symbols/configuration: libpng upgrade, major fix density in event/input/menu/process/text rendering paths, extended platform polish.
- Dependencies: X11 IM/filter chain behavior, Windows process/clipboard/debug APIs, SQL driver quality.
- Integration role: “Mature 3.0 line” stabilization snapshot before 3.1 adoption.
- Risks: Lots of low-level behavior tweaks; potential app-visible differences without API changes.
- Study notes: Strong candidate baseline if staying on 3.0 family.

## FILE: `sources/desktop/qtbase/dist/changes-3.1.0`
- Purpose: Major release overview (3.0.x→3.1), binary compatible with 3.0.x.
- Important symbols/configuration: QSA readiness, new Motif module, ActiveQt, Assistant custom docs + `QAssistantClient`, `QSyntaxHighlighter`, `QMutexLocker`, richer `QHttp/QFtp`, large file support internals, SQL prepared/bound queries.
- Dependencies: New modules/extensions (ActiveQt/Motif), build improvements (no required `QTDIR` for configure), multi-thread build modes.
- Integration role: Strategic expansion release; keeps ABI while broadening toolkit role (scripting/help/interop/network/sql).
- Risks: Functional behavior shifts (event loop integration, encoding, SQL execution model) can require retesting.
- Study notes: Treat as migration waypoint from “Qt3 core GUI” to “platform + tooling ecosystem”.

## FILE: `sources/desktop/qtbase/dist/changes-3.1.0-b1`
- Purpose: 3.1 beta1 feature inventory versus 3.0.5.
- Important symbols/configuration: New classes (`QEventLoop`, `QIconFactory`, `QSyntaxHighlighter`, etc.), API additions across `QClipboard`, `QSettings`, SQL binding, Unicode/script/font/X11 helpers.
- Dependencies: Large-file internals, event-loop pluggability, extended network/sql stack.
- Integration role: Preview of 3.1 surface area before beta2 compatibility correction.
- Risks: Beta-only API details and naming inconsistencies; not final behavior.
- Study notes: Use only as historical context; validate against final `changes-3.1.0`.

## FILE: `sources/desktop/qtbase/dist/changes-3.1.0-b2`
- Purpose: 3.1 beta2 delta from beta1; fixes beta1 binary incompatibilities.
- Important symbols/configuration: `QEventLoop` API rename (`processEvents`/`WaitForMore`), safer `QObject::sender()`, many platform-specific correctness fixes.
- Dependencies: Windows/Mac/X11 event loop implementations, plugin/file dialog behaviors.
- Integration role: Transitional stabilization before 3.1 final.
- Risks: Beta API renames mean automation/scripts targeting beta1 may break.
- Study notes: Key for understanding why some 3.1 docs/examples differ from early beta notes.

## FILE: `sources/desktop/qtbase/dist/changes-3.1.1`
- Purpose: Bugfix release; compatible with 3.1.0.
- Important symbols/configuration: Build/install fixes, Xft2 detection, broad widget/input/network/sql fixes, ActiveQt robustness improvements.
- Dependencies: Platform-specific IME, plugin loading paths, ODBC/OCI behavior.
- Integration role: First stabilization patch for 3.1 production use.
- Risks: Mostly low risk, but behavior-level changes in focus/menu/event handling may affect tests.
- Study notes: Pair with 3.1.2 for full 3.1-line maturity.

## FILE: `sources/desktop/qtbase/dist/changes-3.1.2`
- Purpose: Bugfix release; compatible with 3.1.1.
- Important symbols/configuration: Large volume of cross-platform fixes; `QSettings` scoping/Ini completion; event loop, DnD, input methods, SQL, text/layout stability.
- Dependencies: Heavy platform branches (Windows/Mac/X11/Unix), IME stacks, font/render engines.
- Integration role: Consolidates many regressions and correctness issues from 3.1.0/3.1.1.
- Risks: Runtime behavior shifts in focus/selection/dialog/popup semantics can surface UX differences.
- Study notes: Good “reference patch” for legacy 3.1 behavior expectations.

## FILE: `sources/desktop/qtbase/dist/changes-3.2.0`
- Purpose: Major 3.2 release overview; binary compatible with 3.1.x.
- Important symbols/configuration: New classes (`QSplashScreen`, `QToolBox`, `QThreadStorage`), stronger SQL (DB2, stored procedures, connection parameters, `QSqlSelectCursor`), `QLineEdit` input masks, Indic/Syriac unicode support, improved print options, `WNoAutoErase`.
- Dependencies: Expanded DB backend support, thread/local storage semantics, Designer/Assistant profile model changes, compiler policy notes.
- Integration role: Feature expansion while preserving ABI, especially in SQL/input/text rendering.
- Risks: Feature-level adoption risk (new SQL semantics, masks, Unicode shaping expectations).
- Study notes: Final release removes beta-only `QWidgetContainerPlugin` interface (explicitly noted).

## FILE: `sources/desktop/qtbase/dist/changes-3.2.0-b1`
- Purpose: 3.2 beta1 preview from 3.1.2.
- Important symbols/configuration: Introduces most 3.2 headline APIs including new widgets/tools, SQL upgrades, input masks, `QWidgetContainerPlugin` (later removed in final).
- Dependencies: ActiveQt/Designer integration for container widgets.
- Integration role: Early API map for 3.2, but not definitive.
- Risks: Contains at least one feature later dropped (`QWidgetContainerPlugin`).
- Study notes: Use with caution; reconcile with final 3.2.0 notes.

## FILE: `sources/desktop/qtbase/dist/changes-3.2.0-b2`
- Purpose: 3.2 beta2 adjustments.
- Important symbols/configuration: Platform fix pass; adds/clarifies `QLineEdit::selectionStart()`, LogText `QTextEdit::insertAt()`, style/name corrections.
- Dependencies: Win/X11/Mac rendering and layout behavior.
- Integration role: Pre-release hardening snapshot.
- Risks: Beta state; still not final feature contract.
- Study notes: Useful for tracing regressions introduced between beta1 and final.

## FILE: `sources/desktop/qtbase/dist/changes-3.2.1`
- Purpose: Bugfix release; compatible with 3.2.0.
- Important symbols/configuration: Compiler fixes, Qt Motif extension safety fixes, many platform-specific crashes/races and rendering corrections.
- Dependencies: Motif interop, platform thread primitives, XP style resources.
- Integration role: First maintenance release for 3.2.
- Risks: Low API risk, medium behavior risk in printing, DnD, threading.
- Study notes: Pay attention to Qt Motif fixes if mixed toolkit apps exist.

## FILE: `sources/desktop/qtbase/dist/changes-3.2.2`
- Purpose: Bugfix release; compatible with 3.2.1.
- Important symbols/configuration: Safer `moc` signal codegen (pointer-to-pointer), fixes in text/layout/sql/process/printer and platform alpha/GL paths.
- Dependencies: Compiler/runtime quirks (Borland + Win9x), platform graphics stacks.
- Integration role: Stability and correctness refinement.
- Risks: Behavior changes in rendering/input may alter edge-case UI behavior.
- Study notes: Include when auditing legacy text rendering and printer issues.

## FILE: `sources/desktop/qtbase/dist/changes-3.2.3`
- Purpose: Bugfix release; compatible with 3.2.2.
- Important symbols/configuration: Static-link/compiler workarounds, numerous runtime fixes (`QPainter`, `QTextEdit`, `QWheelEvent`, `QMovie`, platform-specific printer/UI issues).
- Dependencies: Solaris/AIX/HP-UX static linking, Panther-era Mac behavior, X11 WM/printing.
- Integration role: Late 3.2 maintenance hardening.
- Risks: Mostly low; still possible behavior deltas in wheel-routing and toolbar/layout details.
- Study notes: Helpful for cross-platform bug archaeology in mature Qt3 apps.

## FILE: `sources/desktop/qtbase/dist/changes-3.3.0`
- Purpose: Major 3.3 release overview; binary compatible with 3.2.x.
- Important symbols/configuration: IPv6 (`QHostAddress`, `QSocketDevice`, `QDns`), new `QLocale`, precompiled headers support, SQLite/InterBase drivers, top-level opacity/window state APIs, .NET interop guidance, ActiveQt expansion, semi-transparency on Win2000+/Mac.
- Dependencies: Compiler/runtime expansion (Itanium, FreeBSD, MinGW, Intel C++), platform WM/Xft/OpenGL behaviors, ActiveQt deployment model changes.
- Integration role: Broad platform and interoperability expansion while preserving ABI.
- Risks: Environment/tooling assumptions may break (new compiler matrix, protocol/path behaviors, ActiveQt semantics).
- Study notes: Key boundary where Qt3 gains modernized networking/localization/interoperability capabilities.

