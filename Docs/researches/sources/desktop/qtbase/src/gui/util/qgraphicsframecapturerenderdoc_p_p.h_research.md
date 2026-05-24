# Research: sources/desktop/qtbase/src/gui/util/qgraphicsframecapturerenderdoc_p_p.h

Source group: `group-014411-c0cc35f47362`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/util/qabstractlayoutstyleinfo.cpp`
- **Purpose:** Empty TU that just includes the private header; likely exists for build system/source grouping consistency.
- **Important symbols/config:** None defined here.
- **Dependencies/integration:** Pulls in `qabstractlayoutstyleinfo_p.h`; class logic is header-only.
- **Risks:** No runtime logic; only maintenance risk is confusion about why file exists.
- **Study notes:** Real behavior is entirely in the private header.

### `sources/desktop/qtbase/src/gui/util/qabstractlayoutstyleinfo_p.h`
- **Purpose:** Private abstract base for layout-style spacing/margin queries in Qt GUI internals.
- **Important symbols/config:**
  - `QAbstractLayoutStyleInfo` with virtual API:
    - `combinedLayoutSpacing(...)`, `perItemSpacing(...)` default to `-1`
    - pure virtual `spacing(...)`, `windowMargin(...)`
    - `hasChangedCore()`, `invalidate()`
  - State fields: `m_isWindow` bit, cached spacing state (`m_hSpacingState`, `m_vSpacingState`), `m_spacing[2]`.
- **Dependencies:** `qtguiglobal_p.h`, `qnamespace.h`, private `qlayoutpolicy_p.h`.
- **Integration role:** Shared contract for platform/style-specific layout info providers.
- **Risks:** Private ABI; bitfield/caching conventions must stay consistent in subclasses.
- **Study notes:** `-1` return convention indicates “unknown/use fallback”.

### `sources/desktop/qtbase/src/gui/util/qastchandler.cpp`
- **Purpose:** Parser/loader for ASTC texture files into `QTextureFileData`.
- **Important symbols/config:**
  - `AstcHeader` packed structure interpretation.
  - `canRead(...)` magic check `13 AB A1 5C`.
  - `astcGLFormat(...)` maps block dims to GL ASTC internal format enums.
  - Env toggle: `QT_ASTCHANDLER_USE_SRGB` or filename containing `"srgb"` selects sRGB format range.
- **Dependencies:** `QTextureFileHandler`/`QTextureFileData`, `qMulOverflow`, Qt I/O and logging.
- **Integration role:** Texture I/O backend used by Qt rendering stack when loading `.astc`.
- **Risks:**
  - Trusts full-file `readAll()` (memory spike on large inputs).
  - Must rely on `QTextureFileData::isValid()` for final bounds sanity; direct explicit payload-length check is not shown here.
- **Study notes:** Overflow-safe block byte calculation is a key hardening point.

### `sources/desktop/qtbase/src/gui/util/qastchandler_p.h`
- **Purpose:** Private handler declaration for ASTC files.
- **Important symbols/config:** `QAstcHandler : QTextureFileHandler`, static `canRead`, override `read`, private `astcGLFormat`.
- **Dependencies:** `qtexturefilehandler_p.h`.
- **Integration role:** Plug-in style internal type used by texture loader dispatch.
- **Risks:** Private header, not stable API.
- **Study notes:** Logic is fully in `.cpp`; header is minimal.

### `sources/desktop/qtbase/src/gui/util/qdesktopservices.cpp`
- **Purpose:** Implements desktop URL/document launching and per-scheme custom URL handlers.
- **Important symbols/config:**
  - `QOpenUrlHandlerRegistry` (`Q_GLOBAL_STATIC`) with `QRecursiveMutex` and `QHash<QString, Handler>`.
  - `QDesktopServices::openUrl`, `setUrlHandler`, `unsetUrlHandler`.
  - Local recursion guard: `static bool insideOpenUrlHandler`.
- **Dependencies:** `QGuiApplicationPrivate`/platform integration, `QPlatformServices`, `QMetaObject::invokeMethod`.
- **Integration role:** Public Qt GUI utility routing URL opens to platform services or custom handlers.
- **Risks:**
  - Handler registry stores raw `QObject*`; lifetime is caller-managed.
  - Custom handler invocation occurs while lock is held; can prolong lock scope.
  - Return from custom handler path is invoke success (`invokeMethod` bool), not slot business outcome.
- **Study notes:** For local file URLs without fragment/query it uses `openDocument()` to avoid metadata loss.

### `sources/desktop/qtbase/src/gui/util/qdesktopservices.h`
- **Purpose:** Public API declaration for desktop service helpers.
- **Important symbols/config:** `QDesktopServices` static methods under `#ifndef QT_NO_DESKTOPSERVICES`.
- **Dependencies:** `QtGui` globals, `QString`, forward-declared `QUrl`/`QObject`.
- **Integration role:** Stable front-door API consumed by Qt applications.
- **Risks:** Behavior depends heavily on platform plugin support.
- **Study notes:** Thin facade; behavior details live in `.cpp` and platform backends.

### `sources/desktop/qtbase/src/gui/util/qedidparser.cpp`
- **Purpose:** Parses EDID blobs into monitor/vendor/color metadata.
- **Important symbols/config:**
  - EDID offsets/macros for descriptors, physical size, gamma, chromaticities.
  - `lookupVendorIdInSystemDatabase()` probes `/usr/share/hwdata/pnp.ids`.
  - `QEdidParser::parse(...)`, `parseEdidString(...)`.
- **Dependencies:** Qt Core I/O/container/string, static vendor table (`qedidvendortable_p.h`), standard algorithms.
- **Integration role:** Display identification/color characterization input for GUI/display subsystems.
- **Risks:**
  - Does not validate full EDID header/checksum/extensions rigorously.
  - Extension TRC parsing appears to index `data[0x52 + j]` etc. without `i * 128` base (likely wrong block addressing).
  - `QList::reserve()` then indexed assignment (`whiteTRC[j] = ...`) without resize is unsafe/bug-prone.
- **Study notes:** Vendor resolution prefers system `pnp.ids`, then falls back to generated table, then raw PNP ID.

### `sources/desktop/qtbase/src/gui/util/qedidparser_p.h`
- **Purpose:** Private data-holder/parser declaration for EDID results.
- **Important symbols/config:** `QEdidParser` fields (`identifier`, `manufacturer`, chromaticities, `tables`, `sRgb`, `useTables`) and `parse`.
- **Dependencies:** Qt Core geometry/containers/strings.
- **Integration role:** Internal representation passed to display-related consumers.
- **Risks:** Mutable public fields mean parser object reuse requires careful state discipline.
- **Study notes:** Structure is simple POD-like with parse routine side effects.

### `sources/desktop/qtbase/src/gui/util/qedidvendortable_p.h`
- **Purpose:** Auto-generated static lookup table mapping 3-char PNP IDs to vendor names.
- **Important symbols/config:**
  - `q_edidVendorIds[]` sorted IDs.
  - `q_edidVendorNames[]` packed NUL-separated string blob.
  - `q_edidVendorNamesOffsets[]` index mapping.
  - `static_assert` enforces ID/offset count match.
- **Dependencies:** Qt types + `<iterator>`.
- **Integration role:** Offline fallback when system `pnp.ids` is unavailable/stale.
- **Risks:** Large compiled-in table increases binary/data size; regeneration workflow must preserve sorting and offset alignment.
- **Study notes:** Header explicitly says regenerate via `qtbase/util/edid/qedidvendortable.py`, not manual edits.

### `sources/desktop/qtbase/src/gui/util/qgraphicsframecapture.cpp`
- **Purpose:** Public-facing frame capture wrapper selecting backend implementation.
- **Important symbols/config:**
  - Backend selection via compile-time checks:
    - Win/Linux + `QT_CONFIG(library)` → RenderDoc
    - `QT_CONFIG(metal)` → Metal capture
    - else no backend object (`d` null).
  - Delegating APIs: `setRhi`, start/end capture, path/prefix access, status, open capture.
- **Dependencies:** private backend headers, `QStandardPaths`, `QCoreApplication`.
- **Integration role:** Cross-backend facade for graphics frame capture tooling.
- **Risks:** On unsupported configs methods silently no-op/empty values; callers must check `isLoaded()`.
- **Study notes:** Default capture folder is temp/app-name/`captures`.

### `sources/desktop/qtbase/src/gui/util/qgraphicsframecapture_p.h`
- **Purpose:** Private class declaration for the facade API.
- **Important symbols/config:** `QGraphicsFrameCapture` methods and `QScopedPointer<QGraphicsFrameCapturePrivate> d`.
- **Dependencies:** Qt global headers and forward `QRhi`.
- **Integration role:** Internal API surface used in Qt internals/tests/examples.
- **Risks:** Private API stability not guaranteed.
- **Study notes:** All behavior is backend-driven through `d`.

### `sources/desktop/qtbase/src/gui/util/qgraphicsframecapture_p_p.h`
- **Purpose:** Abstract backend interface shared by RenderDoc/Metal implementations.
- **Important symbols/config:**
  - Pure virtuals: `setRhi`, `startCaptureFrame`, `endCaptureFrame`, `initialized`, `isCapturing`, `openCapture`.
  - Shared state: `m_rhi`, `m_nativeHandle`, capture path/prefix, captured filenames.
  - Logging category declaration `lcGraphicsFrameCapture`.
- **Dependencies:** Qt core string/logging/list.
- **Integration role:** Backend polymorphism boundary.
- **Risks:** Raw native pointers (`void*`) and handle ownership semantics are implicit.
- **Study notes:** `capturedFileName()` defaults to last entry in `m_capturedFilesNames`.

### `sources/desktop/qtbase/src/gui/util/qgraphicsframecapturemetal.mm`
- **Purpose:** Metal-specific frame capture backend using Apple `MTLCaptureManager`.
- **Important symbols/config:**
  - Enables Metal capture via `METAL_CAPTURE_ENABLED=1`.
  - Uses `MTLCaptureDescriptor` destination `GPUTraceDocument`.
  - Output naming: `<capturePath>/<prefix>_<frameNumber>.gputrace`.
  - `openCapture()` (macOS+process) launches `xed` with the trace.
- **Dependencies:** Metal ObjC APIs, Qt RHI native handles, optional `QProcess`.
- **Integration role:** Native capture path for Metal RHI.
- **Risks:**
  - Static `frameNumber` is process-global and non-synchronized.
  - Existing trace file is forcibly removed before capture.
  - macOS-only viewer launch path; no equivalent elsewhere.
- **Study notes:** Non-ARC ObjC mode is required (`#error ARC not supported`).

### `sources/desktop/qtbase/src/gui/util/qgraphicsframecapturemetal_p_p.h`
- **Purpose:** Declaration for Metal backend class.
- **Important symbols/config:** `QGraphicsFrameCaptureMetal` overrides, ObjC forward decls, optional `QProcess*`, static `frameNumber`.
- **Dependencies:** base private interface + optional process support.
- **Integration role:** Concrete backend bound in facade on Metal builds.
- **Risks:** Header guard typo (`QGRAPHICSFRAMEDECAPTURE...`) is cosmetic but confusing.
- **Study notes:** Native ObjC pointers are kept as raw members.

### `sources/desktop/qtbase/src/gui/util/qgraphicsframecapturerenderdoc.cpp`
- **Purpose:** RenderDoc backend implementation for D3D11/D3D12/Vulkan/OpenGL capture.
- **Important symbols/config:**
  - Dynamic load `renderdoc` via `QLibrary`, resolve `RENDERDOC_GetAPI`.
  - Uses API version request `eRENDERDOC_API_Version_1_6_0`.
  - Disables default overlay/hotkeys; capture path template derived from `capturePath/prefix`.
  - Uses global static API pointer and optional mutex for thread-safe access.
- **Dependencies:** RenderDoc SDK headers, Qt RHI native handles, optional OpenGL native interfaces.
- **Integration role:** Primary capture backend on Win/Linux library builds.
- **Risks:**
  - Header/source API pointer type mismatch (1.5.0 vs 1.6.0 declaration) indicates potential compile/ABI issue.
  - `QLibrary` is local in `init()`; lifetime/unload semantics must be correct to avoid dangling API pointer.
  - Unsupported backend/device handle cases only warn; captures will remain unavailable.
- **Study notes:** `initialized()` requires both API loaded and a valid native handle from `setRhi()`.

### `sources/desktop/qtbase/src/gui/util/qgraphicsframecapturerenderdoc_p_p.h`
- **Purpose:** Declaration of RenderDoc backend class.
- **Important symbols/config:** static `s_rdocApi`, static mutex (thread builds), `m_nativeHandlesSet`, override methods.
- **Dependencies:** `renderdoc_app.h`, shared capture private base.
- **Integration role:** Interface contract for RenderDoc implementation.
- **Risks:** Static API type here should match `.cpp` exactly; mismatch is high-priority maintenance issue.
- **Study notes:** This is private plumbing; external callers should use `QGraphicsFrameCapture` facade only.

