# Research: sources/desktop/glib/gio/gfiledescriptorbased.c

Source group: `group-009761-8707423d37d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/gfileattribute.c`
- **Purpose:** Core value/container mechanics for file attributes (`GFileAttributeValue`) plus runtime-maintained sorted registry `GFileAttributeInfoList`.
- **Important symbols/config:**
  - Value lifecycle: `_g_file_attribute_value_new/free/clear/set/dup`.
  - Typed accessors/setters for string/bytes/stringv/bool/u32/i32/u64/i64/object.
  - `_g_file_attribute_value_set_from_pointer()` central coercion path.
  - `_g_file_attribute_value_as_string()` and `escape_byte_string()` for display/debug rendering.
  - `G_DEFINE_BOXED_TYPE(GFileAttributeInfoList, ...)`, binary-search insert/lookup.
- **Dependencies:** GLib containers (`GArray`, `GString`), memory utils, `GObject` refcounting, `GFileAttributeType` enums.
- **Integration role:** Used by `GFileInfo` internals to store attributes safely with deep-copy/ref semantics and by APIs exposing settable attribute metadata.
- **Risks:** Ownership-sensitive `dup` flag in `_set_from_pointer()`; type mismatch returns warnings/defaults; display escaping is human-readable only (not reversible); `GFileAttributeInfoList.n_infos` remains `int` (legacy ABI limit).
- **Study notes:** Read this first to understand all higher-level `GFileInfo` get/set behavior and memory rules.

## `sources/desktop/glib/gio/gfileattribute.h`
- **Purpose:** Public ABI for attribute metadata list/entries.
- **Important symbols/config:** `GFileAttributeInfo`, `GFileAttributeInfoList`, list ctor/ref/unref/dup/lookup/add, boxed type getter.
- **Dependencies:** `gio/giotypes.h`; include guard enforces inclusion via `<gio/gio.h>`.
- **Integration role:** Public registry contract for backends/clients describing attribute names, types, and flags.
- **Risks:** Public struct fields are mutable C data; callers must respect ownership/lifetime and avoid relying on `n_infos` as `size_t`.
- **Study notes:** Pair with `gfileattribute.c` for implementation semantics (sorted insertion, duplicate-name replacement).

## `sources/desktop/glib/gio/gfiledescriptorbased.c`
- **Purpose:** Implements `GFileDescriptorBased` interface type and its one public method.
- **Important symbols/config:** `G_DEFINE_INTERFACE`, `g_file_descriptor_based_get_fd()`.
- **Dependencies:** GObject interface machinery, UNIX-specific GIO docs/context.
- **Integration role:** Common abstraction so stream-like objects can expose native fd for polling/integration with low-level Unix APIs.
- **Risks:** Assumes interface vfunc `get_fd` is implemented; no fallback behavior.
- **Study notes:** Minimal dispatch-only layer; behavior is entirely in implementers.

## `sources/desktop/glib/gio/gfiledescriptorbased.h`
- **Purpose:** Public interface declaration for fd-backed stream objects.
- **Important symbols/config:** type/check macros, `GFileDescriptorBasedIface` with `get_fd` vfunc, autoptr cleanup macro.
- **Dependencies:** `<gio/gio.h>` (UNIX-facing API surface).
- **Integration role:** Contract that `GUnixInputStream`, sockets, etc. can implement to expose descriptors.
- **Risks:** API is platform-scoped in practice; consumers must guard non-UNIX builds.
- **Study notes:** Straightforward interface header; key is who implements it.

## `sources/desktop/glib/gio/gfileenumerator.c`
- **Purpose:** Base `GFileEnumerator` object logic for sync/async directory enumeration and lifecycle state management.
- **Important symbols/config:**
  - Private state: `container`, `closed`, `pending`, `outstanding_callback`, `outstanding_error`.
  - Sync API: `next_file`, `close`.
  - Async API + wrappers: `next_files_async/finish`, `close_async/finish`, default threaded implementations via `GTask`.
  - Convenience helpers: `iterate`, `get_container`, `get_child`.
- **Dependencies:** `GFile`, `GFileInfo`, `GTask`, cancellables, scheduler/thread helpers, `G_IO_ERROR` domain.
- **Integration role:** Shared orchestration layer for concrete backend enumerators (local fs, GVfs, etc.), enforcing single in-flight operation and callback normalization.
- **Risks:**
  - Strict pending-state model: concurrent sync/async calls fail with `G_IO_ERROR_PENDING`.
  - `g_file_enumerator_close()` sets `closed=TRUE` and returns `TRUE` after invoking vfunc, so subclass error semantics are easy to mishandle.
  - `g_file_enumerator_iterate()` requires `standard::name` when `out_child` requested; missing attr triggers critical.
- **Study notes:** Understand pending/error handoff (`outstanding_error`) and wrapper callbacks before touching subclasses.

## `sources/desktop/glib/gio/gfileenumerator.h`
- **Purpose:** Public class/vfunc contract for file enumeration.
- **Important symbols/config:** `GFileEnumeratorClass` vfuncs (`next_file`, `close_fn`, async trio), public methods mirroring `.c`.
- **Dependencies:** `giotypes.h`, GObject inheritance.
- **Integration role:** Subclass extension point for filesystem providers; app-level enumeration API entry.
- **Risks:** Vfunc implementers must honor pending/close semantics expected by base wrappers.
- **Study notes:** Check vfunc responsibilities against base implementation in `.c` to avoid double state handling.

## `sources/desktop/glib/gio/gfileicon.c`
- **Purpose:** `GFileIcon` implementation: icon identified by a `GFile`, implementing `GIcon` and `GLoadableIcon`.
- **Important symbols/config:**
  - Property: construct-only `file`.
  - `GIcon` ops: `hash`, `equal`, token serialize/deserialize, variant serialization.
  - `GLoadableIcon` ops: sync/async `load` via `g_file_read`.
- **Dependencies:** `GFile`, `GIcon`, `GLoadableIcon`, `GInputStream`, `GTask`, I/O error domain.
- **Integration role:** Lets icon themes/UI code treat arbitrary file-backed images as icons with transport-safe serialization.
- **Risks:** MIME `type` output intentionally left `NULL`; token version mismatch errors; async load relies on underlying file backend behavior.
- **Study notes:** Good example of dual-interface GObject with lightweight state and serialized identity by URI.

## `sources/desktop/glib/gio/gfileicon.h`
- **Purpose:** Public declaration for `GFileIcon`.
- **Important symbols/config:** type macros, `g_file_icon_new()`, `g_file_icon_get_file()`.
- **Dependencies:** `giotypes.h`, include-through-`gio.h` policy.
- **Integration role:** Public constructor/accessor used by file managers and UI stacks.
- **Risks:** API returns generic `GIcon*`; callers may need runtime type checks before downcast.
- **Study notes:** Small header; most behavior is in interface implementations in `.c`.

## `sources/desktop/glib/gio/gfileinfo-priv.h`
- **Purpose:** Private internal IDs and internal-by-ID setter/matcher helpers for `GFileInfo`.
- **Important symbols/config:** Large set of `G_FILE_ATTRIBUTE_ID_*` constants (namespace/id packed), internal `_g_file_info_set_attribute_*_by_id()` declarations, matcher-by-id function.
- **Dependencies:** `gfileinfo.h` public attribute keys and types.
- **Integration role:** Performance bridge: avoid repeated string key lookup by mapping stable attribute names to numeric IDs.
- **Risks:** IDs must stay synchronized with registration logic in `gfileinfo.c`; mismatch breaks assertions/lookup correctness.
- **Study notes:** Treat as internal ABI within GIO only; not for external consumers.

## `sources/desktop/glib/gio/gfileinfo.c`
- **Purpose:** Main `GFileInfo` implementation: attribute storage, typed access, namespace/key lookup, matcher engine, and helper getters/setters.
- **Important symbols/config:**
  - Internal store: sorted `GArray` of `{attribute_id, GFileAttributeValue}`.
  - Global attribute registry: namespace/id packing (`12-bit ns + 20-bit attr`) with hash tables and generated name tables.
  - Masking: `GFileAttributeMatcher` + `NO_ATTRIBUTE_MASK` sentinel.
  - Generic API: has/list/get/set/remove/status.
  - Helper APIs for common keys (`standard::*`, `time::*`, etc.), including deprecated/new time helpers.
  - Matcher algorithms: parse/optimize/subtract/match/enumerate/to_string.
- **Dependencies:** `gfileattribute` internals, GLib hash/array/string/date-time APIs, `GIcon` for object attributes.
- **Integration role:** Central metadata object for nearly all GIO file/query APIs; downstream components (enumerators, streams, backends) populate and read through this layer.
- **Risks:**
  - Required-attribute helper getters emit criticals if queried key was not requested.
  - Static lazy caches (`static guint32 attr`) are common pattern but easy to misuse in refactors.
  - Matcher subtraction has documented limitation for wildcard/namespace-wide subtraction precision.
  - Distinction between UTF-8 string vs byte-string file path is critical.
- **Study notes:** Key file for understanding GIO metadata contracts and performance behavior; read together with `gfileattribute.c` and `gfileinfo.h`.

## `sources/desktop/glib/gio/gfileinfo.h`
- **Purpose:** Public API and canonical key namespace definitions for file metadata.
- **Important symbols/config:**
  - Extensive `G_FILE_ATTRIBUTE_*` key constants with documented types/semantics.
  - `GFileInfo` constructors, generic typed get/set API, helper get/set API.
  - `GFileAttributeMatcher` public API.
  - Availability/deprecation annotations (`GIO_AVAILABLE_IN_*`, deprecated time APIs).
- **Dependencies:** `giotypes.h`, GObject/GIO type system.
- **Integration role:** Primary contract between GIO backends and applications for file metadata querying/manipulation.
- **Risks:** Callers must request needed attributes up front; otherwise helper getters are API misuse. Also must respect type-specific getters/setters.
- **Study notes:** This header is the source-of-truth catalog of attribute keys and value types.

## `sources/desktop/glib/gio/gfileinputstream.c`
- **Purpose:** `GFileInputStream` base implementation, including query-info sync/async and `GSeekable` adapter behavior.
- **Important symbols/config:**
  - `G_DEFINE_TYPE_WITH_CODE(... G_IMPLEMENT_INTERFACE(G_TYPE_SEEKABLE, ...))`.
  - Sync/async `query_info` with pending-state guard via `GInputStream` base.
  - Seek dispatch (`tell/can_seek/seek`) to subclass vfuncs.
  - Truncate explicitly unsupported on input streams.
  - Default async query-info fallback implemented by running sync vfunc in `GTask` thread.
- **Dependencies:** `GInputStream`, `GSeekable`, `GTask`, `GCancellable`, `GFileInfo`, `G_IO_ERROR`.
- **Integration role:** Base class used by concrete file-backend input streams; standardizes pending-state and async wrapper behavior.
- **Risks:** Subclasses must implement vfuncs consistently; pending flag misuse causes `G_IO_ERROR_PENDING` races; async callback stored in private field (single outstanding op assumption).
- **Study notes:** Mirrors patterns seen in other GIO stream classes; pending semantics are the core correctness constraint.

## `sources/desktop/glib/gio/gfileinputstream.h`
- **Purpose:** Public class/vfunc declaration for file-backed input streams.
- **Important symbols/config:** vfuncs for seek/query-info (sync + async finish), type macros, public query-info API.
- **Dependencies:** `ginputstream.h`, `GSeekType`, cancellable/async/result types.
- **Integration role:** Extension contract for backend-specific file stream implementations; app-facing metadata query surface.
- **Risks:** Vfunc set must remain ABI-compatible; incorrect subclass implementations break seek/query semantics globally.
- **Study notes:** Use with `.c` to understand which operations are optional vs required and where defaults exist.

