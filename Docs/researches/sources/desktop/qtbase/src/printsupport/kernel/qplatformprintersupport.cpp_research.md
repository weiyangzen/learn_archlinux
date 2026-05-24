# Research: sources/desktop/qtbase/src/printsupport/kernel/qplatformprintersupport.cpp

Source group: `group-014681-af30ffac1edf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/printsupport/kernel/qcups.cpp`
- **Purpose:** Implements `QCUPSSupport` helpers that translate Qt print settings into CUPS option key/value pairs on `QPrinter`.
- **Important symbols/config:** `PPK_CupsOptions` list storage; option setters/clearers; enum-string mappers for `job-hold-until`, `job-sheets`, `page-set`, `number-up`, `page-ranges`; `findPpdOption()` scans `ppd_file_t`.
- **Dependencies:** `QPrinter`, `QPrintEngine` property API, `QPrintDevice` custom properties, CUPS PPD structs (`ppd_file_t`, `ppd_option_t`), Qt date/time conversion.
- **Integration role:** Bridge layer used by dialogs/print backends to persist CUPS-specific behaviors through generic Qt engine properties.
- **Risks/study notes:** Options stored as flat alternating string list (fragile if malformed); `clearCupsOption()` assumes value follows key; time conversion for `SpecificTime` depends on current date/DST boundary handling.

## `sources/desktop/qtbase/src/printsupport/kernel/qcups_p.h`
- **Purpose:** Internal declaration of `QCUPSSupport` API and CUPS-related custom property keys.
- **Important symbols/config:** `PPK_CupsOptions`; `PDPK_*` custom `QPrintDevice` keys; enums (`JobHoldUntil`, `BannerPage`, `PageSet`, `PagesPerSheet*`); parse/set static methods.
- **Dependencies:** `QPrinter`, `QPrintDevice`, private print headers, `QT_REQUIRE_CONFIG(cups)`.
- **Integration role:** Shared internal contract between print dialogs/core and CUPS plugin behaviors.
- **Risks/study notes:** Explicit “temporary hack” notes indicate coupling debt; key values must stay stable across users of these internal properties.

## `sources/desktop/qtbase/src/printsupport/kernel/qpaintengine_alpha.cpp`
- **Purpose:** Two-pass alpha-emulation paint engine logic for printing paths/pixmaps/text where target engine lacks full alpha/projective support.
- **Important symbols/config:** `QAlphaPaintEngine::flushAndInit()`, `m_pass` pass control, `m_alphargn`/`m_cliprgn`, `m_dirtyRects`, `drawAlphaImage()` tile replay (2048 tile size), capability filtering (`gccaps`).
- **Dependencies:** `QPaintEngine`, `QPainter`, `QPicture`, transforms, stroker, DPI utilities.
- **Integration role:** Records drawing into `QPicture`, replays, and rasterizes alpha-affected regions only, reducing fallback cost.
- **Risks/study notes:** Complex state sync between real painter and picture painter; region growth and tile loops can be expensive on large pages/high DPI; projective transform emulation path is subtle.

## `sources/desktop/qtbase/src/printsupport/kernel/qpaintengine_alpha_p.h`
- **Purpose:** Private class definitions for alpha paint engine and its runtime state.
- **Important symbols/config:** `QAlphaPaintEngine` overrides; `QAlphaPaintEnginePrivate` fields for pass tracking, picture recorder, alpha flags, transform/pen cache, dirty region cache.
- **Dependencies:** private `qpaintengine_p.h`, `QT_NO_PRINTER` guard.
- **Integration role:** Internal API for printer backends that subclass/use alpha fallback engine.
- **Risks/study notes:** Many mutable cached members; correctness depends on strict lifecycle (`begin/end`, `cleanUp`, `resetState`).

## `sources/desktop/qtbase/src/printsupport/kernel/qpaintengine_preview.cpp`
- **Purpose:** Implements preview paint engine that records each printed page as `QPicture`.
- **Important symbols/config:** `QPreviewPaintEnginePrivate::pages`, `newPage()` creates new `QPicture`; `setProxyEngines()` forwards print properties/metrics to real engines.
- **Dependencies:** `QPainter`, `QPicture`, `QPrintEngine`, private painter/engine state access.
- **Integration role:** Powers print preview mode by capturing draw commands while preserving printer property behavior via proxy.
- **Risks/study notes:** Uses internal painter state copying; lifetime/memory proportional to page complexity and page count.

## `sources/desktop/qtbase/src/printsupport/kernel/qpaintengine_preview_p.h`
- **Purpose:** Private declaration of preview engine implementing both `QPaintEngine` and `QPrintEngine`.
- **Important symbols/config:** dual inheritance; `pages()`, `setProxyEngines()`, `printerState()`; `QT_REQUIRE_CONFIG(printpreviewwidget)`.
- **Dependencies:** Qt GUI paint engine and print engine interfaces.
- **Integration role:** Internal hook for `QPrinterPrivate` preview mode switch.
- **Risks/study notes:** Must keep paint and print interface semantics coherent; only built when preview widget feature enabled.

## `sources/desktop/qtbase/src/printsupport/kernel/qplatformprintdevice.cpp`
- **Purpose:** Base platform print-device implementation with mostly default/empty behavior and lazy-loaded capability lists.
- **Important symbols/config:** lazy flags (`m_havePageSizes`, etc.), matching helpers (`supportedPageSize*`), default slot/bin/mode values, `isValidPageLayout()` margin validation.
- **Dependencies:** `QPageSize`, `QPageLayout`, `QCoreApplication` translations, `QPrint` enums.
- **Integration role:** Abstract backend contract; platform plugins subclass and populate real capabilities.
- **Risks/study notes:** Base returns invalid/default placeholders; callers must use `isValid()` and backend overrides; fuzzy page-size matching can mask naming differences.

## `sources/desktop/qtbase/src/printsupport/kernel/qplatformprintdevice.h`
- **Purpose:** Internal virtual interface for a concrete printer device backend.
- **Important symbols/config:** virtual getters/setters, load hooks (`loadPageSizes`, etc.), custom feature/property APIs, mutable cached members.
- **Dependencies:** private print structs, `QPageLayout`, optional MIME support.
- **Integration role:** Core abstraction wrapped by `QPrintDevice`; implemented by platform printer plugins.
- **Risks/study notes:** Mutable caches in const methods require careful thread assumptions; extension keys rely on shared key-space discipline.

## `sources/desktop/qtbase/src/printsupport/kernel/qplatformprintersupport.cpp`
- **Purpose:** Default no-op implementation of platform printer support factory/service.
- **Important symbols/config:** `createNativePrintEngine()`, `createPaintEngine()` return `nullptr`; device enumeration returns empty.
- **Dependencies:** `QPlatformPrintDevice`, `QPrintDevice`, `QPageSize`.
- **Integration role:** Base class for platform plugins; safe fallback when no plugin.
- **Risks/study notes:** If plugin load fails, printing degrades to limited behavior (typically PDF fallback at higher layers).

## `sources/desktop/qtbase/src/printsupport/kernel/qplatformprintersupport.h`
- **Purpose:** QPA-facing abstract interface for creating print/paint engines and enumerating devices.
- **Important symbols/config:** factory methods, protected helpers `createPrintDevice(QPlatformPrintDevice*)`, `createPageSize()`.
- **Dependencies:** `QPrinter`, `QPaintEngine`, `QPrintEngine`, Qt containers.
- **Integration role:** Central seam between QtPrintSupport core and platform-specific print plugin implementations.
- **Risks/study notes:** API is intentionally unstable/internal; plugin implementers must track Qt private API changes.

## `sources/desktop/qtbase/src/printsupport/kernel/qplatformprintplugin.cpp`
- **Purpose:** Plugin loader/singleton bootstrap for `QPlatformPrinterSupport`.
- **Important symbols/config:** global `QFactoryLoader` on `/printsupport`; optional `QT_PRINTER_MODULE` override; singleton `printerSupport` with post-routine cleanup.
- **Dependencies:** plugin system (`qLoadPlugin`, `QFactoryLoader`), env vars, platform static imports on macOS/Windows.
- **Integration role:** Runtime discovery and instantiation of platform print backend.
- **Risks/study notes:** Global singleton state and environment-controlled module selection can affect determinism/debugging.

## `sources/desktop/qtbase/src/printsupport/kernel/qplatformprintplugin.h`
- **Purpose:** Plugin interface declaration for printer support factories.
- **Important symbols/config:** IID `org.qt-project.QPlatformPrinterSupportFactoryInterface.5.1`; pure virtual `create(const QString &key)`; static `get()`.
- **Dependencies:** Qt plugin/factory headers.
- **Integration role:** Contract implemented by backend plugins and consumed by loader.
- **Risks/study notes:** IID/version coupling must match plugin metadata.

## `sources/desktop/qtbase/src/printsupport/kernel/qprint.cpp`
- **Purpose:** Shared print utility mappings between Qt enums, Windows IDs, and PPD/CUPS choice values.
- **Important symbols/config:** `inputSlotMap`, `outputBinMap`; conversion functions in `QPrintUtils`; CUPS/mac helpers (`ppdChoiceToInputSlot`, `parsePpdResolution`, `ppdChoiceToDuplexMode`).
- **Dependencies:** `QPrinter` enums, optional CUPS PPD structs.
- **Integration role:** Normalizes paper source/output bin/duplex semantics across backends.
- **Risks/study notes:** Table ordering assumptions (“custom must be last”); unknown keys map to custom defaults.

## `sources/desktop/qtbase/src/printsupport/kernel/qprint_p.h`
- **Purpose:** Internal print enums/structs and utility API declarations.
- **Important symbols/config:** Windows `DMBIN_*` constants; `QPrint::{DeviceState, DuplexMode, ColorMode, InputSlot, OutputBin}`; `QPrintUtils` exported helpers.
- **Dependencies:** `QPrinter`, optional CUPS headers (`ppd.h`) for types.
- **Integration role:** Shared internal vocabulary used by print devices/plugins/core wrappers.
- **Risks/study notes:** “Keep in sync” notes with public `QPrinter` enums are maintenance-critical.

## `sources/desktop/qtbase/src/printsupport/kernel/qprintdevice.cpp`
- **Purpose:** Public/internal wrapper object delegating printer capability queries to `QPlatformPrintDevice`.
- **Important symbols/config:** shared-pointer ownership, validity checks before delegation, debug formatting operator.
- **Dependencies:** `QPlatformPrintDevice`, `QPrint` types, optional MIME support.
- **Integration role:** Stable value-type-like handle used throughout Qt print APIs (`QPrinterInfo`, etc.).
- **Risks/study notes:** Invalid device silently yields defaults; equality based on device id when both valid.

## `sources/desktop/qtbase/src/printsupport/kernel/qprintdevice_p.h`
- **Purpose:** Internal declaration of `QPrintDevice` API and extension property key base.
- **Important symbols/config:** `PrintDevicePropertyKey::PDPK_CustomBase = 0xff00`; friend access for platform support.
- **Dependencies:** `QSharedPointer`, `QPageLayout`, `qprint_p.h`.
- **Integration role:** Bridge type between public-facing info objects and backend implementations.
- **Risks/study notes:** Include guard name/comment mismatch (`QPRINTDEVICE_H` vs end comment) is cosmetic but easy to misread.

## `sources/desktop/qtbase/src/printsupport/kernel/qprintengine.cpp`
- **Purpose:** Defines virtual destructor for `QPrintEngine`.
- **Important symbols/config:** defaulted destructor under `QT_NO_PRINTER` guard.
- **Dependencies:** `qprintengine.h`.
- **Integration role:** ABI anchor TU for interface class.
- **Risks/study notes:** Minimal file; primary interest is linkage/ODR correctness.

## `sources/desktop/qtbase/src/printsupport/kernel/qprintengine.h`
- **Purpose:** Core print-engine interface used by `QPrinter` to manipulate backend properties and page/job control.
- **Important symbols/config:** `PrintEnginePropertyKey` enum (standard + `PPK_CustomBase` extension), pure virtual property/newPage/abort/metric/state API.
- **Dependencies:** `QVariant`, `QPrinter`, `QPaintDevice`.
- **Integration role:** Contract implemented by PDF/native/preview engines.
- **Risks/study notes:** Property-key expansion requires each engine switch statements to be updated to avoid behavior drift.

## `sources/desktop/qtbase/src/printsupport/kernel/qprintengine_pdf.cpp`
- **Purpose:** PDF-backed `QPrintEngine` implementation layered on `QPdfEngine`.
- **Important symbols/config:** state machine (`Idle/Active/Error`), property switch handling many `PPK_*` keys, file output open/close in private class, resolution defaults by `PrinterMode`.
- **Dependencies:** `QPdfEngine` internals, `QFile/QIODevice`, page layout APIs, platform fd close calls.
- **Integration role:** Default/fallback engine when native print backend unavailable or explicit PDF output.
- **Risks/study notes:** Unsupported properties silently ignored/defaulted; `abort()` always false (in header); file/device lifecycle correctness critical for output integrity.

## `sources/desktop/qtbase/src/printsupport/kernel/qprintengine_pdf_p.h`
- **Purpose:** Internal class declarations for `QPdfPrintEngine` and private state.
- **Important symbols/config:** dual inheritance (`QPdfEngine`, `QPrintEngine`), private members for printer/job options, friend access for CUPS engine classes.
- **Dependencies:** private Qt GUI/PDF internals and print headers.
- **Integration role:** Extension point allowing CUPS/native engines to reuse PDF core while adding spooler behavior.
- **Risks/study notes:** Friend coupling indicates tight inter-engine dependency; private ABI not stable.

## `sources/desktop/qtbase/src/printsupport/kernel/qprinter.cpp`
- **Purpose:** Main high-level `QPrinter` implementation, engine selection, property forwarding, and print job controls.
- **Important symbols/config:** `QPrinterPrivate::initEngines/changeEngines`, PDF/native switching, property persistence via `m_properties`, preview mode wiring, active-job guard macros.
- **Dependencies:** platform plugin loader/support, `QPrinterInfo`, `QPrintEngine`, PDF/preview engines, `QPagedPaintDevice`.
- **Integration role:** Primary user-facing print API orchestrating backend engines and preserving user-set settings across engine changes.
- **Risks/study notes:** Engine swapping/copying property semantics are subtle (`PPK_NumberOfCopies` special case); many setters invalid during active job; behavior differs by backend/output format.

## `sources/desktop/qtbase/src/printsupport/kernel/qprinter.h`
- **Purpose:** Public `QPrinter` API declaration for application printing.
- **Important symbols/config:** enums (mode, state, format, duplex, paper source, range), setters/getters, `paintEngine()/printEngine()`, page/job controls.
- **Dependencies:** `QPagedPaintDevice`, Qt core types.
- **Integration role:** Front-door class for application code and dialogs.
- **Risks/study notes:** Some legacy enums/options are platform-limited/deprecated; callers must respect lifecycle constraints (configure before `QPainter::begin`).

## `sources/desktop/qtbase/src/printsupport/kernel/qprinter_p.h`
- **Purpose:** Private state holder for `QPrinter`.
- **Important symbols/config:** engine pointers (`printEngine`, `paintEngine`, preview/real engine swap), output/pdf mode fields, `m_properties` tracking manually-set keys.
- **Dependencies:** `QPrinterInfo`, `QSet`, print engine APIs.
- **Integration role:** Central coordination state for runtime engine management.
- **Risks/study notes:** Bitfield flags and raw pointer ownership patterns require careful transitions to avoid leaks/mis-synced state.

## `sources/desktop/qtbase/src/printsupport/kernel/qprinterinfo.cpp`
- **Purpose:** Implements `QPrinterInfo` discovery/query API over `QPrintDevice`.
- **Important symbols/config:** shared-null private singleton, constructors from printer/name, static enumeration/default lookup via `QPlatformPrinterSupportPlugin`.
- **Dependencies:** plugin support, `QPrintDevice`, debug output helpers.
- **Integration role:** Lightweight metadata/capability access separate from active `QPrinter`.
- **Risks/study notes:** Enumerating full `availablePrinters()` may be expensive/stale (especially remote); docs advise using names first.

## `sources/desktop/qtbase/src/printsupport/kernel/qprinterinfo.h`
- **Purpose:** Public declaration for printer information queries and enumeration.
- **Important symbols/config:** capability getters, static discovery methods (`availablePrinterNames`, `defaultPrinter`, `printerInfo`).
- **Dependencies:** `QPrinter`, `QPageSize`.
- **Integration role:** Entry point for choosing devices before creating/setting up `QPrinter`.
- **Risks/study notes:** Nullability checks (`isNull`) are essential before use.

## `sources/desktop/qtbase/src/printsupport/kernel/qprinterinfo_p.h`
- **Purpose:** Private storage for `QPrinterInfo`.
- **Important symbols/config:** wraps a single `QPrintDevice m_printDevice`.
- **Dependencies:** `qprintdevice_p.h`.
- **Integration role:** Thin indirection backing public `QPrinterInfo`.
- **Risks/study notes:** Minimal; behavior mostly inherited from `QPrintDevice`.

## `sources/desktop/qtbase/src/printsupport/kernel/qtprintsupportglobal.h`
- **Purpose:** Module-global include aggregator for QtPrintSupport exports/config.
- **Important symbols/config:** includes widgets global, module config, exports header.
- **Dependencies:** `QtWidgets`, generated config/export headers.
- **Integration role:** Common top-level include for public printsupport headers.
- **Risks/study notes:** Mostly build/ABI plumbing.

## `sources/desktop/qtbase/src/printsupport/kernel/qtprintsupportglobal_p.h`
- **Purpose:** Private global include aggregator for internal printsupport code.
- **Important symbols/config:** includes public global header plus private widgets/config headers.
- **Dependencies:** private QtWidgets globals, private printsupport config.
- **Integration role:** Ensures private TUs get correct visibility/config macros.
- **Risks/study notes:** Internal-only; compatibility not guaranteed across Qt versions.

