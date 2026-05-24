# Research: sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/PreviewSelectAction.cpp

Source group: `group-012577-028484de67a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/CMakeLists.txt`
- **Purpose:** Builds and installs the `kfontviewpart` KDE Part plugin plus its XMLGUI resource file.
- **Important symbols/configuration:** `kfontviewpart_PART_SRCS`, `add_library(... MODULE ...)`, link targets `KF6::Archive`, `KF6::Parts`, `KF6::XmlGui`, `KF6::WindowSystem`, local libs `kfontinstui`/`kfontinst`; install paths under `${KDE_INSTALL_PLUGINDIR}/kf6/parts` and `${KDE_INSTALL_KXMLGUIDIR}`.
- **Dependencies:** KDE Frameworks 6 modules and internal kfontinst libraries/sources (`libkfontinstview_SRCS`, `libkfontinstdbusiface_SRCS`).
- **Integration role:** Declares plugin artifact consumed by KParts host apps (e.g., file/font preview embedding).
- **Risks:** Relies on parent-scope source variables; if not populated, build breaks silently at configure/link stage. Uses directory-wide `include_directories` (less scoped than modern target includes).
- **Study notes:** Trace where `libkfontinstview_SRCS` and `libkfontinstdbusiface_SRCS` are defined to understand full compilation unit boundaries.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/COPYING.UNICODE`
- **Purpose:** Ships Unicode Inc. Terms of Use for Unicode data/software redistribution.
- **Important symbols/configuration:** Requires preserving copyright + permission notice, marking modifications, and forbids implied warranty.
- **Dependencies:** Legal dependency for generated Unicode tables used in this component.
- **Integration role:** Compliance artifact for bundled/generated Unicode metadata headers.
- **Risks:** If generated Unicode files are modified without required notice propagation, licensing compliance risk.
- **Study notes:** Verify generated table scripts/docs include this notice path in packaging/install process.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/CharTip.cpp`
- **Purpose:** Implements tooltip popup showing per-glyph metadata (Unicode category, UCS-4/UTF-16/UTF-8, XML entity) and a rendered glyph preview image.
- **Important symbols/configuration:** `getCategory()`, `toStr()`, `CCharTip::setItem/showTip/hideTip/reposition/eventFilter`; timers: 300ms delayed show, 15s auto-hide; uses `Qt::ToolTip` window flags.
- **Dependencies:** `CFontPreview`, `CFcEngine`, generated `UnicodeCategories.h`, Qt Widgets/events/screen APIs, KDE i18n strings.
- **Integration role:** UX layer attached to `CFontPreview` mouse-hover behavior.
- **Risks:** `QApplication::screenAt(...)` can be null in edge display states; category lookup is linear scan over static ranges; tooltip HTML assembly is manual.
- **Study notes:** Check `CFcEngine::TChar` geometry semantics to confirm `reposition()` assumptions and hover hit-testing alignment.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/CharTip.h`
- **Purpose:** Declares `CCharTip` tooltip widget API and event/timer hooks.
- **Important symbols/configuration:** `setItem(const CFcEngine::TChar&)`, private slots `showTip()/hideTip()`, overridden `resizeEvent` and `eventFilter`.
- **Dependencies:** `FcEngine.h` for `TChar`, forward declarations for Qt widgets/events and `CFontPreview`.
- **Integration role:** Friendless helper class owned/created by `CFontPreview`.
- **Risks:** Raw pointer ownership assumptions (`m_parent`, labels, timer) depend on QObject parenting and caller lifecycle correctness.
- **Study notes:** Pair with `CharTip.cpp` for lifecycle timing behavior and filter installation/removal correctness.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/FontPreview.cpp`
- **Purpose:** Renders font preview image, handles zoom, Unicode range filtering, and hover character detection for tooltips.
- **Important symbols/configuration:** `constBorder=4`, `constStepSize=16`; `showFont(...)` overloads; `zoomIn/zoomOut`; `paintEvent` redraw threshold logic; `mouseMoveEvent` char hit-test and lazy `CCharTip` creation.
- **Dependencies:** `CFcEngine` rendering backend, `CCharTip`, Qt painting/mouse/wheel events.
- **Integration role:** Core preview widget embedded by `CFontViewPart`.
- **Risks:** Manual `new/delete` for `m_engine` and `m_tip`; redraw triggers on size delta heuristic may cause extra renders or stale image in corner cases.
- **Study notes:** Inspect `CFcEngine::draw` contract (DPI/device pixel ratio/indexing) to validate quality/perf behavior.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/FontPreview.h`
- **Purpose:** Defines `CFontPreview` widget interface, signals, and state for rendered preview + interaction.
- **Important symbols/configuration:** Signals `status`, `atMax`, `atMin`; slots `setUnicodeRange`, `zoomIn`, `zoomOut`; `engine()` accessor; friend class `CCharTip`.
- **Dependencies:** Qt widget primitives, `FcEngine.h`, `KfiConstants.h`.
- **Integration role:** Public contract consumed by `CFontViewPart` actions and status wiring.
- **Risks:** Exposes mutable raw engine pointer via `engine()`, increasing coupling and potential misuse from callers.
- **Study notes:** Track consumers of `engine()` to map side effects (config reads/writes, preview string, font index queries).

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/FontViewPart.cpp`
- **Purpose:** Implements KParts read-only font viewer part: open font URLs/files/packages, render preview, select face/range, install and print integration.
- **Important symbols/configuration:** `K_PLUGIN_CLASS_WITH_JSON`; `openUrl/openFile/timeout`; `previewStatus`; `install` with Wayland/X11 embedding branch; DBus callbacks `dbusStatus/fontStat`; actions `changeText`, preview type selector, zoom actions.
- **Dependencies:** KParts, KIO, KJobWidgets, KMessageBox, KWaylandExtras, KWindowSystem, KZip, QTemporaryDir, fontinst DBus interface/types, Fontconfig reinit.
- **Integration role:** Top-level orchestrator between UI widgets (`CFontPreview`), system services (fontinst DBus/executables), and KParts host lifecycle.
- **Risks:** Complex async flow (`QTimer::singleShot`, DBus, process callbacks) can create state races; extraction of font package entries trusts archive contents broadly; function name typo `installlStatus` suggests legacy/maintainability debt.
- **Study notes:** Review `timeout()` path matrix (fonts:/, FC-encoded URL, local file, package) and service-start path in `checkInstallable()` for failure handling.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/FontViewPart.h`
- **Purpose:** Declares `CFontViewPart` and nested `BrowserExtension` API for viewing, installation checks, and print action plumbing.
- **Important symbols/configuration:** Slots matching async callbacks (`timeout`, `install`, `dbusStatus`, `fontStat`, `displayType`); private `checkInstallable`; `BrowserExtension::enablePrint/print`.
- **Dependencies:** KParts, `FontPreview`, `Family`, `Misc`, Qt widgets/process/url/config types.
- **Integration role:** Interface boundary for plugin instantiation and host action exposure.
- **Risks:** Contains member `int m_face;` not evidently used in provided implementation; potential stale state/cleanup candidate.
- **Study notes:** Validate header/implementation parity for unused fields and naming consistency (`installlStatus`).

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/PreviewSelectAction.cpp`
- **Purpose:** Provides selectable preview scopes (standard/all/unicode blocks/scripts) and emits corresponding Unicode ranges.
- **Important symbols/configuration:** `Mode` handling in `setMode`; `m_numUnicodeBlocks` offset bookkeeping; `selected(int)` maps UI index to `QList<CFcEngine::TRange>`.
- **Dependencies:** `KSelectAction`, generated `UnicodeBlocks.h` and `UnicodeScripts.h`, `CFcEngine::TRange`.
- **Integration role:** Action used by `CFontViewPart` to filter `CFontPreview` content.
- **Risks:** Index arithmetic is fragile if item ordering changes; script-mode label localization differs (`ScriptsOnly` uses raw `toString()` without `i18n` wrapper unlike block/script mode prefixes).
- **Study notes:** Confirm generated script tables remain in sync with expected `scriptIndex` ordering.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/PreviewSelectAction.h`
- **Purpose:** Declares selectable preview action class and `range(...)` signal contract.
- **Important symbols/configuration:** `enum Mode { Basic, BlocksAndScripts, ScriptsOnly }`, methods `setStd`, `setMode`, slot `selected`.
- **Dependencies:** `FcEngine.h` and KDE action framework.
- **Integration role:** Reusable UI action component for any font-preview consumer needing Unicode-range presets.
- **Risks:** Internal state (`m_numUnicodeBlocks`) couples directly to generated table traversal behavior.
- **Study notes:** Keep this header aligned with generated data format expectations from Unicode headers.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/viewpart/UnicodeBlocks.h`
- **Purpose:** Generated static Unicode block table mapping codepoint ranges to localized block names.
- **Important symbols/configuration:** `struct TUnicodeBlock { quint32 start, end; KLazyLocalizedString blockName; }`; sentinel terminator `{0x0,0x0,{}}`; generated from UCD version 5.0.
- **Dependencies:** KDE localization types (`KLazyLocalizedString`, `kli18n`) and consumers like `PreviewSelectAction`.
- **Integration role:** Data source for Unicode block filtering/menu construction in preview UI.
- **Risks:** Unicode data is old (UCD 5.0), so newer blocks/scripts are absent; generated file is overwrite-prone by design.
- **Study notes:** If modern Unicode coverage is needed, update generation pipeline and validate licensing/translation impacts.

