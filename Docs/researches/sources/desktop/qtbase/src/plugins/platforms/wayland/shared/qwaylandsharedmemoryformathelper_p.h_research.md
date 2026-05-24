# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandsharedmemoryformathelper_p.h

Source group: `group-014627-071209810b86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandinputmethodeventbuilder.cpp`
- **Purpose:** Builds `QInputMethodEvent` objects from Wayland text-input protocol state (commit/preedit text, cursor/anchor movement, delete-surrounding requests, style spans).
- **Important symbols/configuration:**  
  - `QWaylandInputMethodEventBuilder::{reset,setCursorPosition,setDeleteSurroundingText,addPreeditStyling,setPreeditCursor}` store protocol state.  
  - `buildCommit()` computes selection/cursor updates plus `setCommitString()`.  
  - `buildPreedit()` emits cursor + preedit style attributes and optional replacement semantics.  
  - `replacementForDeleteSurrounding()` translates protocol byte-length deletion intent into Qt character-range replacement.  
  - `indexFromWayland`, `trimmedIndexFromWayland`, `indexToWayland` are UTF-8 byte offset ↔ QString index converters.  
  - `QWaylandInputMethodContentType::convert` and `convertV3` map `Qt::InputMethodHints` to Wayland v2/v3 content hint/purpose enums.
- **Dependencies:** `QInputMethod`, `QInputMethodEvent`, `QGuiApplication`/palette, `QTextCharFormat`, Wayland text-input unstable v2/v3 protocol headers (client vs compositor include path gated by `QT_BUILD_WAYLANDCOMPOSITOR_LIB`).
- **Integration role:** Core translation layer between Wayland IM protocol payloads and Qt’s focus-object IM API; correctness here directly affects text editing, IME composition, and selection behavior.
- **Risks:**  
  - UTF-8 byte/character boundary handling is subtle; malformed offsets can corrupt cursor/selection positions.  
  - `trimmedIndexFromWayland()` can return `-1` on unexpected byte patterns; callers must handle safely.  
  - Delete-surrounding uses live focus object queries; stale focus/surrounding state can produce wrong replacement range.  
  - V2/V3 hint mappings are mostly duplicated; drift risk when protocol semantics evolve.
- **Study notes:** Trace end-to-end with multilingual text and emoji (multi-byte UTF-8), especially negative offsets and selection-active edits; compare `indexFromWayland` vs `trimmedIndexFromWayland` behavior.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandinputmethodeventbuilder_p.h`
- **Purpose:** Private declaration of IM event builder and content-type mapper.
- **Important symbols/configuration:**  
  - `QWaylandInputMethodEventBuilder` state fields (`m_anchor`, `m_cursor`, delete lengths, preedit cursor/styles).  
  - Static conversion helpers (`indexFromWayland`, `indexToWayland`, `trimmedIndexFromWayland`).  
  - `QWaylandInputMethodContentType { hint, purpose }` with `convert`/`convertV3`.
- **Dependencies:** `QInputMethodEvent`, Qt private global header, C++ `std::pair`.
- **Integration role:** Shared private API boundary used by Wayland platform code paths to construct consistent Qt IM events.
- **Risks:** Private header with unstable ABI/API; downstream internal users must track Qt version changes closely.
- **Study notes:** Review caller lifecycle to ensure `reset()` is invoked at correct protocol boundaries.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandmimehelper.cpp`
- **Purpose:** Normalizes `QMimeData` into byte payloads for a requested MIME type, including Qt-specific conversions.
- **Important symbols/configuration:**  
  - `QWaylandMimeHelper::getByteArray(QMimeData*, const QString&)`.  
  - Special cases: `"text/plain"`, image MIME (`application/x-qt-image` or `image/*` via `QImageWriter`), `"application/x-color"`, `"text/uri-list"` with CRLF line endings.
- **Dependencies:** `QMimeData`, `QImage`, `QImageWriter`, `QBuffer`, `QColor`, `QUrl`.
- **Integration role:** Data-transfer adapter likely used by clipboard/drag-and-drop paths on Wayland to produce protocol-ready bytes.
- **Risks:**  
  - Image encoding can be expensive/memory-heavy for large images.  
  - Format fallback defaults to BMP when requested image subtype is unsupported.  
  - URI list always appends `\r\n`; consumers expecting different newline handling may differ.
- **Study notes:** Verify interoperability with non-Qt peers for color and image MIME variants.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandmimehelper_p.h`
- **Purpose:** Private declaration for MIME byte-extraction helper.
- **Important symbols/configuration:** `QWaylandMimeHelper::getByteArray(...)` static API only.
- **Dependencies:** `QString`, `QByteArray`, `QMimeData`, Qt private global header.
- **Integration role:** Lightweight private utility interface reused across Wayland data-offer/data-source code.
- **Risks:** No explicit null-check contract in header; callers should avoid passing null `QMimeData*`.
- **Study notes:** Map call graph to confirm all outbound MIME payloads pass through this canonical conversion.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandpipewritehelper.cpp`
- **Purpose:** Provides bounded, poll-driven, chunked writes to a file descriptor with timeout and explicit error classification.
- **Important symbols/configuration:**  
  - `QWaylandPipeWriteHelper::safeWriteWithTimeout(fd, data, len, chunkSize, timeout)`.  
  - Uses `qt_safe_poll` with `QDeadlineTimer`, then `qt_safe_write_nosignal`.  
  - Returns `SafeWriteResult::{Ok,Timeout,Closed,Error}`.
- **Dependencies:** Qt Unix private helpers (`qcore_unix_p.h`), POSIX poll/write semantics, `errno`.
- **Integration role:** Reliability utility for Wayland IPC/data transfer where blocking writes or SIGPIPE must be avoided.
- **Risks:**  
  - Caller-controlled `chunkSize` and timeout strongly affect throughput/latency.  
  - Infinite retry avoided by deadline, but high EAGAIN frequency may still consume CPU until expiry.  
  - No explicit validation for negative `fd` or null `data` when `len > 0`.
- **Study notes:** Check all callers for non-blocking fd assumptions and sane chunk/timeout defaults.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandpipewritehelper_p.h`
- **Purpose:** Private declaration for safe pipe write helper.
- **Important symbols/configuration:** `enum class SafeWriteResult` and `safeWriteWithTimeout(...)` signature with `std::chrono::nanoseconds`.
- **Dependencies:** `QtCore/qtypes.h`, `<chrono>`.
- **Integration role:** Shared private contract so multiple Wayland components can standardize fd write error handling.
- **Risks:** Private/internal header; interface stability is not guaranteed across Qt versions.
- **Study notes:** Ensure enum mapping is exhaustively handled by call sites (no silent fallthrough on `Error/Closed`).

### `sources/desktop/qtbase/src/plugins/platforms/wayland/shared/qwaylandsharedmemoryformathelper_p.h`
- **Purpose:** Maps between `QImage::Format` and `wl_shm_format` for Wayland shared-memory buffers.
- **Important symbols/configuration:**  
  - `fromWaylandShmFormat(wl_shm_format)` switch maps known shm formats to Qt formats.  
  - `fromQImageFormat(QImage::Format)` uses indexed static array (`getData()`) and returns `INT_MIN` sentinel cast for unsupported entries.
  - Header must be included only after the correct Wayland protocol header defines `wl_shm_format`.
- **Dependencies:** `QImage`, Qt private global header, Wayland `wl_shm_format` enum definitions, `INT_MIN`.
- **Integration role:** Central pixel-format compatibility layer for shm buffer creation/interpretation on both client/compositor sides.
- **Risks:**  
  - Array index coupling to `QImage::Format` enum order is fragile if enum layout changes.  
  - Unsupported formats use sentinel `wl_shm_format(INT_MIN)`; callers must detect and reject safely.  
  - Mapping asymmetry exists (some Qt formats unsupported or lossy equivalents).
- **Study notes:** Validate mappings against current Wayland compositor support matrix and test round-trip fidelity for HDR/10-bit and premultiplied-alpha formats.

