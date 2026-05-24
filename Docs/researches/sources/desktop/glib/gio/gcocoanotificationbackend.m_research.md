# Research: sources/desktop/glib/gio/gcocoanotificationbackend.m

Source group: `group-009752-ec472a8a8bfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/gio/gbufferedinputstream.c`
- **Purpose:** Implements `GBufferedInputStream` (a `GFilterInputStream` subclass) with internal read buffering, peeking, buffered skip/read, async fill, and `GSeekable` support.
- **Important symbols/config:**
  - `DEFAULT_BUFFER_SIZE` = 4096.
  - Private state: `buffer`, `len`, `pos`, `end`, `outstanding_callback`.
  - Core APIs: `fill/fill_async/fill_finish`, `read_byte`, `peek`, `peek_buffer`, `get_available`, buffer-size property.
- **Dependencies:** `GInputStream`, `GFilterInputStream`, `GTask`, `GCancellable`, `GAsyncResult`, `GSeekable`, GIO error domain.
- **Integration role:** Common buffered-read adapter used by higher-level stream code; delegates to `base_stream` and optionally seeks/truncates through `GSeekable` interface.
- **Risks/edge cases:**
  - Single pending async operation enforced via `g_input_stream_set_pending()`.
  - Partial progress intentionally suppresses later errors (`error = NULL`) in `read`/`skip`.
  - `count < -1` guarded; mixed `gsize`/`gssize` arithmetic requires care.
  - Seek logic for `G_SEEK_CUR` does in-buffer fast path; other seeks invalidate buffer.
- **Study notes:** Track invariants `0 <= pos <= end <= len`; `compact_buffer()` is central to avoiding reallocation while preserving unread bytes.

---

### FILE: `sources/desktop/glib/gio/gbufferedinputstream.h`
- **Purpose:** Public type/API declaration for `GBufferedInputStream`.
- **Important symbols/config:**
  - Type macros and structs (`GBufferedInputStream`, class vfuncs).
  - Vfunc extension points: `fill`, optional `fill_async/fill_finish`.
  - Public API for construction, buffer sizing, fill, peek, and `read_byte`.
- **Dependencies:** `gfilterinputstream.h`, `GCancellable`, `GAsyncResult`.
- **Integration role:** ABI contract for users and subclasses of buffered input streams.
- **Risks:** Subclass implementers must keep vfunc semantics consistent with pending/cancellable behavior expected by `.c` implementation.
- **Study notes:** Header exposes minimal state; internal behavior is encapsulated in private struct.

---

### FILE: `sources/desktop/glib/gio/gbufferedoutputstream.c`
- **Purpose:** Implements `GBufferedOutputStream` (buffered writes over `GFilterOutputStream`) with optional auto-grow and seek/truncate passthrough.
- **Important symbols/config:**
  - `DEFAULT_BUFFER_SIZE` = 4096.
  - Private state: `buffer`, `len`, `pos`, `auto_grow`.
  - Properties: `buffer-size`, `auto-grow`.
  - Core helpers: `flush_buffer()`, write/flush/close sync + async.
- **Dependencies:** `GOutputStream`, `GFilterOutputStream`, `GSeekable`, `GTask`.
- **Integration role:** Write-side buffering layer used to coalesce small writes and reduce backend I/O calls.
- **Risks/edge cases:**
  - Non-auto-grow writes can be short writes when caller sends more than remaining buffer.
  - `auto-grow` can increase memory significantly until explicit flush.
  - Async flush/close run in worker thread (`g_task_run_in_thread`), noted in code as TODO vs base async ops.
  - Close reports first flush/flush-stream error but still attempts base close.
- **Study notes:** `flush_buffer()` handles partial backend writes by compacting unwritten tail with `memmove()`.

---

### FILE: `sources/desktop/glib/gio/gbufferedoutputstream.h`
- **Purpose:** Public declaration for `GBufferedOutputStream`.
- **Important symbols/config:** Constructors, buffer-size getters/setters, `auto-grow` getters/setters.
- **Dependencies:** `gfilteroutputstream.h`.
- **Integration role:** Public ABI for buffered output stream behavior.
- **Risks:** No subclass vfuncs exposed here; behavior is mostly fixed by `.c`.
- **Study notes:** Header marks private padding only; implementation details stay internal.

---

### FILE: `sources/desktop/glib/gio/gbytesicon.c`
- **Purpose:** Implements `GBytesIcon`, an in-memory icon backed by `GBytes`, implementing `GIcon` and `GLoadableIcon`.
- **Important symbols/config:**
  - Property `bytes` (`G_PARAM_CONSTRUCT_ONLY`).
  - `GIcon` ops: hash/equal/serialize.
  - `GLoadableIcon` ops: sync/async load returning `GMemoryInputStream`.
- **Dependencies:** `GBytes`, `GIcon`, `GLoadableIcon`, `GTask`, `GMemoryInputStream`.
- **Integration role:** Lets components pass icon image bytes directly without filesystem indirection.
- **Risks:** Byte validity is deferred; creation succeeds even if image data is malformed.
- **Study notes:** Serialization uses variant tuple `("(sv)", "bytes", ...)` with byte-string payload.

---

### FILE: `sources/desktop/glib/gio/gbytesicon.h`
- **Purpose:** Public API/type declaration for `GBytesIcon`.
- **Important symbols/config:** Type macros, `g_bytes_icon_new()`, `g_bytes_icon_get_bytes()`.
- **Dependencies:** `giotypes.h`.
- **Integration role:** Public entry point for in-memory icon creation and retrieval.
- **Risks:** `get_bytes()` returns non-owning pointer; lifetime tied to icon object.
- **Study notes:** Available since GLib 2.38.

---

### FILE: `sources/desktop/glib/gio/gcancellable.c`
- **Purpose:** Implements thread-safe cancellation primitive `GCancellable`, including signaling, pollfd integration, and cancellable `GSource`.
- **Important symbols/config:**
  - Private state: atomic `cancelled`, `cancelled_running`; mutex-protected `fd_refcount`, `wakeup`.
  - Signal: `GCancellable::cancelled`.
  - TLS stack: `g_cancellable_push_current/pop_current/get_current`.
  - Race-safe helpers: `connect/disconnect`, `make_pollfd/release_fd`.
- **Dependencies:** GLib atomics, `GMutex/GCond`, internal `GWakeup`, `GSource`, GObject signals.
- **Integration role:** Fundamental cancellation contract used across GIO sync/async APIs.
- **Risks/edge cases:**
  - Documented deadlock-prone calls from cancelled handlers (`reset`, `connect`, `disconnect`, pollfd APIs).
  - Busy-wait in source dispose path to close a race with callback/refcount lifetime.
  - Reset during active operations is explicitly undefined.
- **Study notes:** Signal is emitted in cancelling thread; handlers must avoid blocking.

---

### FILE: `sources/desktop/glib/gio/gcancellable.h`
- **Purpose:** Public declaration of `GCancellable` type and API.
- **Important symbols/config:** cancellation status/error APIs, fd/pollfd APIs, TLS stack APIs, connect/disconnect, `cancel()`.
- **Dependencies:** `giotypes.h`.
- **Integration role:** Stable public cancellation interface consumed by most GIO operations.
- **Risks:** Header comments indicate some calls are only safe within cancellable operations; misuse can race/deadlock.
- **Study notes:** `g_cancellable_cancel()` is thread-safe and nullable-safe.

---

### FILE: `sources/desktop/glib/gio/gcharsetconverter.c`
- **Purpose:** Implements `GCharsetConverter` (`GConverter` + `GInitable`) using `GIConv` (`iconv`) for charset conversion.
- **Important symbols/config:**
  - Properties: `to-charset`, `from-charset` (construct-only), `use-fallback`.
  - State: `iconv`, `n_fallback_errors`.
  - Conversion handles `EINVAL`, `E2BIG`, `EILSEQ`; optional fallback emits `\XX`.
- **Dependencies:** `GConverter`, `GInitable`, libc `errno`, GLib `g_iconv_*`.
- **Integration role:** Pluggable conversion backend for stream converters and byte conversion utilities.
- **Risks/edge cases:**
  - `GInitable` init rejects non-NULL cancellable (`NOT_SUPPORTED`).
  - Fallback path writes 3-byte escape, so output-space checks are strict.
  - Converter becomes invalid if init fails (`iconv == NULL` checks).
- **Study notes:** `reset()` invokes `g_iconv(..., NULL, ...)` to flush shift state and zero fallback counter.

---

### FILE: `sources/desktop/glib/gio/gcharsetconverter.h`
- **Purpose:** Public declaration for `GCharsetConverter`.
- **Important symbols/config:** constructor plus fallback control and fallback-count getters.
- **Dependencies:** `gconverter.h`.
- **Integration role:** Public API for charset conversion object configuration.
- **Risks:** No direct API to inspect/set charsets after construction.
- **Study notes:** Class has no custom vfuncs beyond `GObjectClass`.

---

### FILE: `sources/desktop/glib/gio/gcocoanotificationbackend.m`
- **Purpose:** macOS notification backend implementing `GNotificationBackend` via Cocoa `NSUserNotificationCenter` APIs.
- **Important symbols/config:**
  - Extension point registration name `"cocoa"` priority `200`.
  - Converts `GNotification` title/body/icon/actions to `NSUserNotification`.
  - Supports `GFileIcon` and `GBytesIcon`; warns on other icon types.
- **Dependencies:** Cocoa (`NSUserNotification*`, `NSImage`, `NSBundle`), GIO notification/action APIs.
- **Integration role:** Platform-specific delivery/withdraw path for `GApplication` notifications on macOS.
- **Risks/edge cases:**
  - Uses deprecated NSUserNotification APIs (explicit pragma guards).
  - Only first button action is supported; extra buttons warn and are ignored.
  - Activation requires `"app."` action prefix; invalid actions warn.
- **Study notes:** Backend is considered unsupported when app bundle lacks identifier.

---

### FILE: `sources/desktop/glib/gio/gcontenttype-fdo.c`
- **Purpose:** Unix/FDO content-type backend using `xdgmime` for MIME resolution, icons, descriptions, registry enumeration, and tree-magic matching.
- **Important symbols/config:**
  - Global locks: `gio_xdgmime`, `global_mime_dirs`, `gio_treemagic`.
  - MIME dirs override via `g_content_type_set_mime_dirs_impl()`.
  - Uses `xdg_mime_*` for aliases/parents/guessing/icons.
  - Tree-magic parser for `treemagic` files with match priority.
- **Dependencies:** `xdgmime`, GLib markup parser, filesystem APIs (`DIR`, `GFile`, `GFileEnumerator`), themed icons.
- **Integration role:** Primary Linux/Unix implementation behind public `g_content_type_*` wrappers.
- **Risks/edge cases:**
  - Intentional leak-ignore regions around `xdgmime` one-time allocations.
  - Global mutable caches (comments/icons/tree data) require locking discipline.
  - Guessing intentionally downgrades sniffed desktop files to `text/plain` when filename mismatch for security.
- **Study notes:** `g_content_type_guess_for_tree_impl()` walks tree patterns and returns ordered `x-content/*` candidates.

---

### FILE: `sources/desktop/glib/gio/gcontenttype-osx.m`
- **Purpose:** macOS implementation of content-type APIs using UTI/CoreServices plus some `xdgmime` icon support.
- **Important symbols/config:**
  - UTI conversion helpers (`CFString` <-> UTF-8 C strings).
  - `UTTypeEqual`, `UTTypeConformsTo`, `UTTypeCreatePreferredIdentifierForTag`.
  - MIME-dir APIs are no-ops on macOS.
- **Dependencies:** CoreServices UTType APIs, GLib string/util APIs, `xdgmime` (icon name mapping and data sniff).
- **Integration role:** macOS backend for type equality, subtype checks, guessing, executability, icon naming.
- **Risks/edge cases:**
  - Uses deprecated UTType APIs (file notes TODO/deprecation pragmas).
  - Some functions are partial stubs (`get_registered` and `guess_for_tree` return `NULL`; generic icon name impl returns `NULL`).
  - Includes heuristic mappings for common MIME/UTI cases (not exhaustive).
- **Study notes:** For unknowns, falls back to `"public.data"` and marks uncertainty when appropriate.

---

### FILE: `sources/desktop/glib/gio/gcontenttype-win32.c`
- **Purpose:** Windows content-type backend using registry lookups (`HKEY_CLASSES_ROOT`) for type metadata and icons.
- **Important symbols/config:**
  - Registry helper `get_registry_classes_key()`, supports `REG_SZ` and `REG_EXPAND_SZ`.
  - Unknown type sentinel is `"*"`.
  - Icon cache `_type_icons` guarded by `_type_icons` lock.
- **Dependencies:** Win32 registry API, GLib UTF-16 conversion and icon helpers.
- **Integration role:** Windows-specific implementation for content-type equality, mime mapping, icon retrieval, type guessing.
- **Risks/edge cases:**
  - Heuristic/subset logic relies on `PerceivedType`; may be coarse.
  - `guess_for_tree` unimplemented (`NULL`).
  - Executable detection limited to `.exe/.com/.bat` (notes PATHEXT TODO).
- **Study notes:** If no registry MIME mapping, extension-like fallback `application/x-ext-...` is used.

---

### FILE: `sources/desktop/glib/gio/gcontenttype.c`
- **Purpose:** Cross-platform public wrapper layer delegating all content-type operations to platform-specific `_impl` functions.
- **Important symbols/config:** Public API surface (`equals`, `is_a`, `guess`, icons, mime dirs, tree guessing, etc.).
- **Dependencies:** `gcontenttypeprivate.h`, `GFile`.
- **Integration role:** Single stable ABI entry point decoupling callers from backend-specific implementations.
- **Risks:** Behavior differences are backend-dependent; wrapper itself is thin.
- **Study notes:** Input validation via `g_return_*`; most logic lives in platform files.

---

### FILE: `sources/desktop/glib/gio/gcontenttype.h`
- **Purpose:** Public declarations for content-type API.
- **Important symbols/config:** Function prototypes and availability macros; includes semi-private MIME-dir APIs under `__GTK_DOC_IGNORE__`.
- **Dependencies:** `giotypes.h`.
- **Integration role:** User-facing contract for type queries/guessing/icons.
- **Risks:** Cross-platform semantic differences are not fully normalized at API level.
- **Study notes:** `g_content_type_guess_for_tree()` intended for mount content detection.

---

### FILE: `sources/desktop/glib/gio/gcontenttypeprivate.h`
- **Purpose:** Internal backend contract: declares platform-specific `_impl` functions and Unix helper APIs.
- **Important symbols/config:** `_g_unix_content_type_*` helpers; all `g_content_type_*_impl` declarations.
- **Dependencies:** public `gcontenttype.h`.
- **Integration role:** Compile-time interface between wrapper (`gcontenttype.c`) and OS backends.
- **Risks:** Internal header consistency is critical; signature mismatch would break backend dispatch.
- **Study notes:** Keeps backend selection outside public headers.

---

### FILE: `sources/desktop/glib/gio/gcontextspecificgroup.c`
- **Purpose:** Infrastructure for maintaining one object instance per `GMainContext`, dispatching queued signals in each context, and coordinated start/stop state transitions.
- **Important symbols/config:**
  - `GContextSpecificGroup` map: context -> `GContextSpecificSource`.
  - `GContextSpecificSource` has pending signal queue and per-source lock.
  - State machine fields: `requested_state`, `effective_state`, `requested_func`.
- **Dependencies:** `GSource`, `GMainContext`, GObject signals, GLib private worker context.
- **Integration role:** Shared internal utility for context-bound singleton-like objects that must emit in correct main context.
- **Risks/edge cases:**
  - Uses blocking waits on `GCond` for state transitions.
  - Removal with `NULL` context is treated as critical misuse.
  - Queue deduplicates signal IDs by remove-then-push; ordering semantics matter.
- **Study notes:** Start/stop callbacks execute via worker context invoke, not caller thread.

---

### FILE: `sources/desktop/glib/gio/gcontextspecificgroup.h`
- **Purpose:** Internal struct/API declaration for context-specific group utility.
- **Important symbols/config:** `GContextSpecificGroup` fields and `get/remove/emit` functions.
- **Dependencies:** `glib-object.h`.
- **Integration role:** Lightweight internal contract for modules needing context-scoped instances.
- **Risks:** Struct is public-internal (not opaque), so callers must initialize/lock correctly.
- **Study notes:** No convenience init API shown; users must manage zero-init/lifecycle patterns.

---

### FILE: `sources/desktop/glib/gio/gconverter.c`
- **Purpose:** Implements `GConverter` interface plumbing plus helper `g_converter_convert_bytes()`.
- **Important symbols/config:**
  - Wrapper validation for `convert` and `reset` vfunc calls.
  - `g_converter_convert_bytes()` resets converter, then splices memory input -> converter output stream -> memory output.
- **Dependencies:** `GConverter` interface, `GMemoryInputStream`, `GMemoryOutputStream`, `GConverterOutputStream`.
- **Integration role:** Core abstraction layer for streaming data transforms used by converter streams and utilities.
- **Risks/edge cases:**
  - Requires `outbuf_size > 0`; caller loops must manage partial/no-space semantics.
  - `convert_bytes()` fully buffers output in memory; unsuitable for huge payloads.
- **Study notes:** Error semantics are delegated to converter implementations; wrapper zeroes `bytes_read/written` before call.

---

### FILE: `sources/desktop/glib/gio/gconverter.h`
- **Purpose:** Public interface declaration for `GConverter`.
- **Important symbols/config:** `GConverterIface` with `convert`/`reset`, API for streaming convert and byte-array convert.
- **Dependencies:** `giotypes.h`.
- **Integration role:** Standard contract for stateful converters (charset, compression, etc.).
- **Risks:** Implementers must obey nuanced result/error rules documented for looped conversion.
- **Study notes:** `g_converter_convert_bytes()` is newer (`2.82`).

---

### FILE: `sources/desktop/glib/gio/gconverterinputstream.c`
- **Purpose:** Implements `GConverterInputStream`: reads from base input, converts on-the-fly via `GConverter`, and exposes pollable input behavior.
- **Important symbols/config:**
  - Dual buffers: `input_buffer` and `converted_buffer`.
  - State flags: `at_input_end`, `finished`, `need_input`.
  - Core engine: `read_internal()` with blocking/nonblocking paths.
- **Dependencies:** `GConverter`, `GFilterInputStream`, `GPollableInputStream`, `g_pollable_stream_read()`, GIO errors.
- **Integration role:** Stream adapter to insert conversion into input pipelines transparently.
- **Risks/edge cases:**
  - Handles converter `PARTIAL_INPUT` and `NO_SPACE` with retry/grow loops.
  - Nonblocking path can surface would-block via underlying pollable reads.
  - Buffer growth is dynamic; large conversion expansions can increase memory usage.
- **Study notes:** Optimizes by converting directly into caller buffer first, then falls back to internal converted buffer on complex cases.

---

### FILE: `sources/desktop/glib/gio/gconverterinputstream.h`
- **Purpose:** Public declaration for `GConverterInputStream`.
- **Important symbols/config:** Constructor and `get_converter()` accessor; type/class macros.
- **Dependencies:** `gfilterinputstream.h`, `gconverter.h`.
- **Integration role:** Public ABI for read-side conversion stream creation.
- **Risks:** Returned converter is non-owning reference; lifecycle follows stream/object refs.
- **Study notes:** Header reflects minimal API; conversion mechanics remain in implementation.

