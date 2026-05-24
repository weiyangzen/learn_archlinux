# Research: sources/desktop/qtbase/src/printsupport/platform/macos/qcocoaprintersupport_p.h

Source group: `group-014682-90f554a6a5a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/cocoa.json`
- **Purpose**: Qt plugin metadata for macOS printer support backend.
- **Important config/symbols**: `Keys: ["cocoaprintersupport"]` is the plugin lookup key used by `QPlatformPrinterSupportPlugin`.
- **Dependencies**: Consumed by Qt plugin loader via `Q_PLUGIN_METADATA(... FILE "cocoa.json")`.
- **Integration role**: Binds runtime key selection to `QCocoaPrinterSupportPlugin`.
- **Risks**: Key mismatch breaks backend discovery entirely.
- **Study notes**: Cross-check this key with `create(const QString &key)` logic in `qcocoaprintersupport.mm`.

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qcocoaprintdevice.mm`
- **Purpose**: Implements macOS printer device abstraction (`QCocoaPrintDevice`) on top of Core Printing + PPD data.
- **Important symbols/configuration**:
  - `QCocoaPrintDevice` constructors initialize `PMPrinter`, `PMPrintSession`, PPD-derived capabilities.
  - `openPpdFile()` loads deprecated CUPS PPD metadata (`ppdOpenFile`) for features missing in native APIs.
  - Lazy loaders: `loadPageSizes`, `loadResolutions`, `loadInputSlots`, `loadOutputBins`, `loadDuplexModes`, `loadColorModes`, `loadMimeTypes`.
  - `macPaper()` caches `PMPaper` and creates custom paper via `PMPaperCreateCustom`.
  - `macToDuplexMode()` maps `PMDuplexMode` to Qt duplex enum.
- **Dependencies**: `ApplicationServices` printing APIs, CUPS PPD (`cups/ppd.h`), Qt print/device abstractions, optional `QMimeDatabase`.
- **Integration role**: Supplies printer capabilities and defaults to higher layers (`QPrintDevice`, `QMacPrintEngine`), including paper/margin/resolution mappings.
- **Risks**:
  - Heavy reliance on deprecated PPD APIs (explicitly acknowledged) can regress on future macOS/CUPS behavior.
  - Capability truth can differ between hardware support and CUPS software emulation (copies/collation comments note this).
  - Manual CoreFoundation/PM retain/release paths are sensitive to leaks/double-release if lifecycle changes.
  - Fallback defaults (e.g., 72 DPI) may produce suboptimal output if metadata missing.
- **Study notes**: Several comments require keeping behavior in sync with CUPS plugin; these are maintenance hotspots for cross-platform consistency.

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qcocoaprintdevice_p.h`
- **Purpose**: Private declaration of `QCocoaPrintDevice` (non-public Qt API).
- **Important symbols/configuration**:
  - Overrides core `QPlatformPrintDevice` queries (default page size, margins, resolution, trays, duplex, color, MIME types).
  - macOS bridge methods: `macPrinter()` and `macPaper()`.
  - State fields: `PMPrinter`, `PMPrintSession`, cached `PMPaper` hash, `ppd_file_t *`, printable/custom margins.
- **Dependencies**: Qt QPA print interfaces, ApplicationServices printing types, CUPS PPD types.
- **Integration role**: Contract surface used by printer support and print engine layers.
- **Risks**: Private header instability across Qt versions; any consumer must track internal changes.
- **Study notes**: Good map of which capabilities are cached lazily vs queried directly.

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qcocoaprintersupport.mm`
- **Purpose**: macOS `QPlatformPrinterSupport` implementation + plugin entry point.
- **Important symbols/configuration**:
  - `createNativePrintEngine()` returns `QMacPrintEngine`.
  - `createPaintEngine()` casts `QMacPrintEngine` to `QPaintEngine` (multiple inheritance path).
  - Device enumeration via `PMServerCreatePrinterList`.
  - Plugin class `QCocoaPrinterSupportPlugin` with metadata from `cocoa.json`.
- **Dependencies**: AppKit/ApplicationServices printing APIs, Qt plugin/QPA print infrastructure, `QMacPrintEngine`, `QCocoaPrintDevice`.
- **Integration role**: Top-level backend factory and printer discovery for macOS.
- **Risks**:
  - Plugin key handling is critical; any compare/metadata mismatch prevents backend activation.
  - Enumeration only uses local print server (`kPMServerLocal`), which may affect visibility expectations.
- **Study notes**: This is the runtime binding point from Qt plugin system into the macOS print stack.

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qcocoaprintersupport_p.h`
- **Purpose**: Private header for `QCocoaPrinterSupport` class.
- **Important symbols/configuration**: Declares overrides for engine creation and printer ID discovery.
- **Dependencies**: `QPlatformPrinterSupport`, Qt print globals.
- **Integration role**: Interface contract used by plugin implementation and backend consumers.
- **Risks**: Internal API only; not stable for external use.
- **Study notes**: Minimal but defines the backend surface at printer-support layer.

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qpaintengine_mac.mm`
- **Purpose**: CoreGraphics-backed paint engine (`QCoreGraphicsPaintEngine`) used by macOS printing/path rendering.
- **Important symbols/configuration**:
  - Feature mask disables perspective and native gradient features (`qt_mac_cg_features`).
  - Utilities for QColor/transform/path conversion (`cgColorForQColor`, `qt_mac_compose_path`, etc.).
  - Full draw pipeline: primitives, pixmaps/images, text (`QCoreTextFontEngine` path), tiled patterns.
  - State update handlers: pen/brush/font/opacity/transform/clip/composition/render hints.
  - Private path drawing logic handles cosmetic pen compensation and anti-aliasing offsets.
- **Dependencies**: CoreGraphics/AppKit, many QtGui internals (`QPaintEnginePrivate`, font engines, painter internals).
- **Integration role**: Rendering workhorse beneath `QMacPrintEngine`; paints into CG contexts supplied by print session.
- **Risks**:
  - Complex manual state stack/clip/transform handling can cause subtle rendering regressions.
  - Some composition mappings rely on legacy/private behavior and nontrivial mode translation.
  - Pattern/bitmap mask paths and pixel-offset heuristics are fragile for precision output.
  - Code comments note architectural gradient limitations and disabled native gradient path.
- **Study notes**: Most behavior-sensitive file in this group; regression testing should focus on clipping, transforms, text AA, and composition modes.

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qpaintengine_mac_p.h`
- **Purpose**: Private declarations/state for CoreGraphics paint engine.
- **Important symbols/configuration**:
  - `QCoreGraphicsPaintEngine` API surface (begin/end, draw/update operations).
  - `QCoreGraphicsPaintEnginePrivate` stores CGContext, shading, transform/clip/pen/brush state, cosmetic-pen mode.
  - Inline `setTransform`, `saveGraphicsState`, `restoreGraphicsState`.
- **Dependencies**: Qt paint engine internals, CoreGraphics opaque refs.
- **Integration role**: Defines shared state machinery used heavily by `qpaintengine_mac.mm` and print engine friendship.
- **Risks**: Tight coupling to Qt private painter internals; changes in state semantics can ripple widely.
- **Study notes**: Useful for understanding invariants (`stackCount`, `orig_xform`, dirty-state interactions).

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qprintengine_mac.mm`
- **Purpose**: macOS print engine (`QMacPrintEngine`) implementing `QPrintEngine` behavior and delegating drawing to CoreGraphics engine.
- **Important symbols/configuration**:
  - Lifecycle: `begin`, `newPage`, `end`, `abort`, print session/page format validation.
  - Private initializer picks resolution strategy from printer capabilities and mode.
  - `setProperty`/`property` implement large `PPK_*` matrix (resolution, duplex, orientation, page size/layout, copies, output file, printer switch, etc.).
  - `newPage_helper()` acquires CGContext from `PMSession`, applies scale/flip/translations to align Qt and Quartz coordinates.
- **Dependencies**: AppKit + ApplicationServices printing APIs, `QCocoaPrintDevice`, `QCoreGraphicsPaintEngine`, Qt print/page layout types.
- **Integration role**: Central orchestration layer between Qt `QPrinter` API and macOS print subsystem.
- **Risks**:
  - Session/context lifecycle is stateful and error-prone (document/page begin/end ordering).
  - Property translation coverage is uneven; several keys are unsupported/TODO and may diverge from other platforms.
  - Printer switching preserves/restores page settings manually; edge cases around unsupported sizes/layout conversions are possible.
- **Study notes**: Property-handling switch is the main behavioral contract; this is where cross-platform compatibility differences are decided.

---

### FILE: `sources/desktop/qtbase/src/printsupport/platform/macos/qprintengine_mac_p.h`
- **Purpose**: Private declarations for `QMacPrintEngine` and its private state container.
- **Important symbols/configuration**:
  - `QMacPrintEngine` dual inheritance (`QPaintEngine`, `QPrintEngine`) and forwarded draw methods.
  - `QMacPrintEnginePrivate` fields: mode/state, `QCocoaPrintDevice`, `QPageLayout`, `NSPrintInfo`, resolution, output/cache flags, embedded-font toggle.
  - Accessors for native PM objects from `NSPrintInfo` (`format`, `session`, `settings`).
- **Dependencies**: Qt print/paint internals, Objective-C `NSPrintInfo`, macOS PM types.
- **Integration role**: Internal ABI between print engine implementation and rest of Qt print stack.
- **Risks**:
  - Include guard trailer comment says `QPRINTENGINE_WIN_P_H`, likely copy/paste artifact; low runtime risk but maintenance confusion.
  - Private API volatility across Qt versions.
- **Study notes**: Good reference for engine state model and where session objects are sourced.

