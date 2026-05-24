# Research: sources/desktop/qtbase/src/printsupport/platform/windows/qwindowsprintersupport.cpp

Source group: `group-014683-016a0a9513e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `qprintengine_win.cpp`
**Purpose**
- Implements `QWin32PrintEngine` and `QWin32PrintEnginePrivate`: the Windows GDI-backed Qt print paint engine (drawing + print job lifecycle + print properties mapping).

**Important symbols/config**
- Lifecycle: `begin()`, `newPage()`, `end()`, `abort()`, `resetDC()`, `doReinit()`.
- Rendering: `drawPath()`, `drawPolygon()`, `drawTextItem()`, `drawPixmap()`, `drawTiledPixmap()`, `draw_text_item_win()`.
- State/transform/clip: `updateState()`, `updateMatrix()`, `updateClipPath()`, `composeGdiPath()`.
- Print settings bridge: `setProperty()` / `property()` for `PPK_*` keys to/from `DEVMODE`, `QPageLayout`, `QPrintDevice`.
- Compile/runtime knobs: `QT_NO_PRINTER`, optional DirectWrite (`QT_CONFIG(directwrite)`), debug flags (`QT_DEBUG_DRAW`, `QT_DEBUG_METRICS`).

**Dependencies**
- Qt internals: `QAlphaPaintEngine`, `QPrintEngine`, `QPrinter`, `QPrintDevice`, `QPageLayout`, font engines.
- Windows APIs: `OpenPrinter`, `GetPrinter`, `CreateDC`, `ResetDC`, `StartDoc/StartPage/EndPage/EndDoc`, `ExtTextOut`, `StretchBlt`, clipping/path GDI functions.

**Integration role**
- Core Windows print backend used by printer support plugin; consumes capabilities from `QWindowsPrintDevice`, exposes print engine behavior to `QPrinter` and dialogs (`setGlobalDevMode()` path).

**Risks**
- Resource handling is manual (GDI objects, HDC/DEVMODE/global handles); leaks or double-frees are possible if edge flows regress.
- `newPage()` contains unreachable legacy block after `return true`; maintenance hazard.
- `resetDC()` shadows `hdc` locally and does not reassign member `hdc`; relies on API behavior/assumptions.
- Complex text/font fallback path depends on font substitution detection and DirectWrite HFONT conversion.
- Large pixmap tiling uses RGB32/white fill (alpha discarded); output differences for transparent sources are expected.

**Study notes**
- Track page metrics math: `updatePageLayout()` + `updateMetrics()` (custom-size handling, physical vs paint rect scaling).
- Property translation coverage is broad; this file is primary place to audit Windows print feature parity and regressions.

---

## `qprintengine_win_p.h`
**Purpose**
- Private declarations for the Windows print engine and its private state container.

**Important symbols/config**
- Public engine API surface: `QWin32PrintEngine` overrides for painting, metrics, page control, properties, HDC/devmode dialog handoff.
- Private state: `QWin32PrintEnginePrivate` stores printer handles (`HANDLE`, `HDC`, `DEVMODE*`), layout/metrics cache, transform state, paint flags (`has_pen`, `has_brush`, `complex_xform`, `embed_fonts`, `has_custom_paper_size`).

**Dependencies**
- Qt print/paint internals (`QAlphaPaintEnginePrivate`, `QPlatformPrintDevice`).
- Windows headers/types via `qt_windows.h`.

**Integration role**
- Contract between implementation (`qprintengine_win.cpp`) and Qt print framework internals; not public API.

**Risks**
- Bitfield flags and raw pointers make lifetime/state coupling tight; changes require careful sequencing.
- Header explicitly private and unstable; downstream code should not rely on it.

**Study notes**
- Useful map for understanding which fields are authoritative (e.g., `m_pageLayout` vs `devMode` vs cached metrics).

---

## `qwindowsprintdevice.cpp`
**Purpose**
- Implements `QWindowsPrintDevice`, the Windows-specific printer capability/state provider behind `QPrintDevice`.

**Important symbols/config**
- Device discovery/defaults: `availablePrintDeviceIds()`, `defaultPrintDeviceId()`.
- Capability loaders: `loadPageSizes()`, `loadResolutions()`, `loadInputSlots()`, `loadOutputBins()`, `loadDuplexModes()`, `loadColorModes()`, `loadCopiesSupport()`, `loadMinMaxPageSizes()`.
- Defaults from DEVMODE: `defaultPageSize()`, `defaultResolution()`, `defaultInputSlot()`, `defaultDuplexMode()`, `defaultColorMode()`.
- Margin calculation: `printableMargins()` via temporary DC + `ResetDC`.
- Shared cache: global `windowsDeviceLookup` storing `QWindowsPrinterInfo`.

**Dependencies**
- Windows print APIs: `EnumPrinters`, `GetDefaultPrinter`, `OpenPrinter`, `GetPrinter`, `DeviceCapabilities`, `DocumentProperties`, `CreateDC`, `ResetDC`, `GetDeviceCaps`.
- Qt print abstractions: `QPlatformPrintDevice`, `QPrintUtils`, `QPageSize`, `QPageLayout`.

**Integration role**
- Supplies printer capabilities and defaults consumed by `QWin32PrintEngine` and higher-level `QPrinterInfo`/`QPrinter`.

**Risks**
- Global cache is mutable shared state; thread-safety and stale data are potential concerns.
- Several capability paths assume driver consistency (matching counts, valid DEVMODE fields).
- In `loadMinMaxPageSizes()`, cache write-back appears inconsistent (sets copy-support fields instead of min/max fields), likely a bug.
- `printableMargins()` is marked slow; repeated calls can affect performance.

**Study notes**
- Capability fetching pattern (lazy-load + cache mirror into global list) is key to understanding behavior/perf tradeoffs.
- DEVMODE fallback helper `getDevmode()` is central to robustness when `GetPrinter(...)->pDevMode` is null.

---

## `qwindowsprintdevice_p.h`
**Purpose**
- Private declarations for Windows printer capability objects.

**Important symbols/config**
- `QWindowsPrinterInfo`: cached snapshot of identity + capability lists + loaded flags.
- `QWindowsPrintDevice`: subclass of `QPlatformPrintDevice` with overrides for state/defaults/capabilities.

**Dependencies**
- QPA print device base (`qplatformprintdevice.h`), Windows types (`qt_windows.h`), Qt private globals.

**Integration role**
- Defines the data model used by `qwindowsprintdevice.cpp` and shared global lookup caching.

**Risks**
- Equality for cache match is based on identity/display fields, not full capabilities; cache coherence depends on those fields staying stable.
- Private header instability warning applies.

**Study notes**
- The `m_have*` flags explain lazy initialization behavior for each capability family.

---

## `qwindowsprinterinfo.cpp`
**Purpose**
- Windows-specific `QPrinterInfo` legacy/placeholder file; active code is effectively empty under `QT_NO_PRINTER` guard, with older implementations commented out.

**Important symbols/config**
- Contains commented historical logic for enumerating printers/default printer/supported paper sizes.
- Declares external `mapDevmodePaperSize(int)` reference (unused in active code).

**Dependencies**
- Minimal active dependencies (`qprinterinfo.h`, Windows headers).

**Integration role**
- Currently low-impact; likely retained for platform split structure/history.

**Risks**
- Commented legacy code can mislead maintainers about actual runtime paths.
- Dead declarations may accumulate drift.

**Study notes**
- Real functional paths for printer info on Windows now live in `QWindowsPrintDevice` + printer support plugin.

---

## `qwindowsprintersupport.cpp`
**Purpose**
- Implements Windows `QPlatformPrinterSupport` and plugin entry point.

**Important symbols/config**
- Factory methods: `createNativePrintEngine()`, `createPaintEngine()`, `createPrintDevice()`.
- Device listing/default delegation to `QWindowsPrintDevice`.
- Plugin class `QWindowsPrinterSupportPlugin` with metadata `windows.json`.

**Dependencies**
- `QWin32PrintEngine`, `QWindowsPrintDevice`, QPA plugin interfaces/macros (`Q_PLUGIN_METADATA`).

**Integration role**
- Registration and factory glue: connects Qt platform print plugin system to Windows print engine/device classes.

**Risks**
- `create()` uses `key.compare(key, "windowsprintsupport", ...)` (self-compare first arg), which is suspicious and likely unintended; may affect plugin key matching behavior.

**Study notes**
- This file is the integration pivot for dynamic/static plugin loading and backend object construction.

---

## `qwindowsprintersupport_p.h`
**Purpose**
- Private header declaring `QWindowsPrinterSupport` interface implementation.

**Important symbols/config**
- Overrides for print engine creation, paint engine retrieval, print device creation, and printer ID queries.
- Guarded by `QT_NO_PRINTER`.

**Dependencies**
- `qplatformprintersupport.h`, Qt private globals.

**Integration role**
- Header contract used by plugin implementation; ties Windows backend into QPA printer support API.

**Risks**
- Minimal logic here; main risk is API drift between private interfaces and implementation.

**Study notes**
- Good quick index of which platform support hooks must be implemented for a new backend.

---

## `windows.json`
**Purpose**
- Plugin metadata declaring supported key: `"windowsprintsupport"`.

**Important symbols/config**
- `"Keys": [ "windowsprintsupport" ]`.

**Dependencies**
- Consumed by `Q_PLUGIN_METADATA(... FILE "windows.json")`.

**Integration role**
- Enables plugin discovery/selection in Qt’s platform printer support system.

**Risks**
- Key mismatch with runtime compare logic in plugin `create()` would break backend instantiation.

**Study notes**
- Verify this key remains aligned with factory matching code and build plugin packaging.

