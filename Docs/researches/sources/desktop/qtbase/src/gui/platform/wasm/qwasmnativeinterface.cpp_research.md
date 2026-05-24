# Research: sources/desktop/qtbase/src/gui/platform/wasm/qwasmnativeinterface.cpp

Source group: `group-014389-c8d483ff0e3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/platform/wasm/qlocalfileapi.cpp`
- **Purpose:** Converts Qt-style file filter strings into Web File System Access API / `<input type="file">` accept structures.
- **Important symbols/config:**
  - `Type`, `Type::Accept`, `MimeType`, `Extension` parsing pipeline.
  - `Type::fromQt()` parses either `DESC (filters)` or plain `filters` via regex.
  - `Extension::fromQt()` rejects wildcard-all patterns (`*`, `*.*`) and only accepts extension-only patterns.
  - `makeOpenFileOptions()`, `makeSaveFileOptions()`, `makeFileInputAccept()` build JS-facing options.
- **Dependencies:** `qlocalfileapi_p.h`, `qstdweb`, `emscripten::val`, `QRegularExpression`, Qt string containers.
- **Integration role:** Shared conversion layer used by WASM file dialog code so Qt filter semantics can drive browser pickers consistently.
- **Risks:**
  - Regex-based parsing is strict; unsupported filter shapes silently drop mappings (`std::nullopt`).
  - MIME mapping uses `"application/octet-stream"` for extension arrays, which may be broad/non-ideal for some browser behaviors.
  - Wildcard Qt filters are intentionally not representable on web, so behavior differs from desktop Qt.
- **Study notes:** Good entry point for understanding Qt-to-web filter compatibility boundaries and why “accept all” is excluded when typed filters exist.

### `sources/desktop/qtbase/src/gui/platform/wasm/qlocalfileapi_p.h`
- **Purpose:** Private interface declaration for the Qt filter-to-web conversion helpers.
- **Important symbols/config:**
  - `LocalFileApi::Type` model and nested `Accept/MimeType/Extension`.
  - Exported builders: `makeOpenFileOptions`, `makeSaveFileOptions`, `makeFileInputAccept`.
  - `Q_AUTOTEST_EXPORT` indicates test visibility despite private API status.
- **Dependencies:** Qt private global headers, `QStringView`, `emscripten/val`, STL optional/vector.
- **Integration role:** Contract used by WASM dialog/runtime code; keeps conversion logic encapsulated and testable.
- **Risks:** Stores `QStringView` in model objects; safe only if views reference stable source lifetime during use.
- **Study notes:** Header clarifies intended layering: parser/model here, invocation/IO logic in `qwasmlocalfileaccess.cpp`.

### `sources/desktop/qtbase/src/gui/platform/wasm/qwasmlocalfileaccess.cpp`
- **Purpose:** Main WASM local file IO bridge for open/save dialogs, file reading, and download fallback.
- **Important symbols/config:**
  - `FileDialog::hasLocalFilesApi()` feature-detects `showOpenFilePicker`.
  - Open path split:
    - `showOpenViaLocalFileApi()` (modern API, file handles -> `getFile` promises).
    - `showOpenViaHTMLPolyfill()` (`<input type=file>` fallback).
  - Save path split:
    - `showSaveViaLocalFileApi()` when supported.
    - `downloadDataAsFile()` blob URL + hidden anchor fallback.
  - `readFiles()` sequential async reader with caller-provided buffer allocator (`acceptFile`) and completion callback.
  - `saveDataToFileInChunks()` writes in 1 KiB chunks; special branch for `__EMSCRIPTEN_SHARED_MEMORY__` due to `SharedArrayBuffer` write constraints.
  - `makeFilterList()` mirrors `qfiledialog.cpp` filter splitting rules (`;;` or newline).
- **Dependencies:** `qwasmlocalfileaccess_p.h`, `qlocalfileapi_p.h`, `qstdweb`, Emscripten (`val`, bindings, html5), Qt core types.
- **Integration role:** Core implementation behind Qt WASM file dialogs and data transfer; mediates between Qt callbacks and browser async APIs.
- **Risks:**
  - Heavy async callback chaining; lifetime/capture mistakes would be subtle (uses shared state to mitigate).
  - Polyfill path relies on browser events (`change`, `cancel`) that vary across engines.
  - Chunk size fixed at 1024 bytes may trade throughput for compatibility.
  - Save fallback downloads copies content, increasing memory pressure for large payloads.
- **Study notes:** Critical file for behavior differences across browsers and feature levels; compare both open/save paths during debugging.

### `sources/desktop/qtbase/src/gui/platform/wasm/qwasmlocalfileaccess_p.h`
- **Purpose:** Private API surface for WASM local file access operations used by other Qt internals.
- **Important symbols/config:**
  - `FileSelectMode` enum (`SingleFile`, `MultipleFiles`).
  - Public entry points: `openFiles`, `openFile`, `saveFile` overloads, `showOpenFileDialog`, `showSaveFileDialog`.
  - Callback-based signatures expose acceptance/result flow and raw file handle/file objects.
- **Dependencies:** Qt private headers, `qstdweb` types (`File`, `FileSystemFileHandle`), STL functionals.
- **Integration role:** Stable internal boundary between consumers (Qt GUI/WASM platform code) and implementation in `.cpp`.
- **Risks:** Callback-driven API can be misused by callers (ordering/thread assumptions are not encoded in types).
- **Study notes:** Use this header first to map capabilities, then inspect `.cpp` for feature detection and fallback behavior.

### `sources/desktop/qtbase/src/gui/platform/wasm/qwasmnativeinterface.cpp`
- **Purpose:** Registers/defines WASM private native window interface glue.
- **Important symbols/config:**
  - `QT_DEFINE_PRIVATE_NATIVE_INTERFACE(QWasmWindow);`
  - Uses `QNativeInterface::Private`.
- **Dependencies:** `qguiapplication_p.h`, QPA integration/window private headers.
- **Integration role:** Minimal compile-time hook enabling private native interface plumbing for WASM windows.
- **Risks:** Very small surface here; real risk is in dependent interface implementations not shown in this snippet.
- **Study notes:** This file is mostly macro wiring; investigate corresponding interface declarations/usages for substantive behavior.

