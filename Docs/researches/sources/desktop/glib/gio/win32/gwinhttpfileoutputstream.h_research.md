# Research: sources/desktop/glib/gio/win32/gwinhttpfileoutputstream.h

Source group: `group-009816-a06d7596f6fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/win32/gwin32filemonitor.c`
- Purpose: Registers and implements a Win32 `GLocalFileMonitor` backend (`win32filemonitor`) that delegates actual OS watch logic to `gwin32fsmonitorutils`.
- Important symbols/configuration: `G_DEFINE_TYPE_WITH_CODE(... g_io_extension_point_implement(..., "win32filemonitor", 20))`; `start`, `cancel`, `finalize`, `is_supported`.
- Dependencies: GLib/GIO object model (`GFileMonitor`, `GLocalFileMonitor`) plus Win32 monitor utility layer.
- Integration role: Thin adapter between GIO monitor lifecycle and `GWin32FSMonitorPrivate` operations (`create/init/close/finalize`).
- Risks: `is_supported()` is unconditional `TRUE`; `cancel()` always returns `TRUE` without checking close outcome; branch logic in `start()` depends on `dirname/basename/filename` combinations being valid.
- Study notes: Core behavior is in utils file; this file is mostly registration and lifecycle wiring.

## FILE: `sources/desktop/glib/gio/win32/gwin32filemonitor.h`
- Purpose: Declares `GWin32FileMonitor` type and public/private struct linkage.
- Important symbols/configuration: Type macros (`G_TYPE_WIN32_FILE_MONITOR`, casts/checks), struct embeds `GLocalFileMonitor` + `GWin32FSMonitorPrivate *priv`.
- Dependencies: `gio/gfilemonitor.h`, `gio/glocalfilemonitor.h`, `gio/giomodule.h`, `gwin32fsmonitorutils.h`.
- Integration role: Contract header used by module registration and monitor implementation.
- Risks: Legacy macro style (`G_TYPE_INSTANCE_GET_CLASS`) and direct private pointer exposure increase coupling.
- Study notes: No behavior here; confirms design split: monitor shell + util private state.

## FILE: `sources/desktop/glib/gio/win32/gwin32fsmonitorutils.c`
- Purpose: Implements Win32 async directory-change watching and maps `FILE_NOTIFY_INFORMATION` actions to GIO `GFileMonitorEvent`.
- Important symbols/configuration: `MAX_PATH_LONG 32767`; `g_win32_fs_monitor_callback`; `ReadDirectoryChangesW`; long-path prefix `\\?\`; alias handling enum for long/short (8.3) filenames.
- Dependencies: Win32 APIs (`CreateFileW`, `ReadDirectoryChangesW`, `GetLongPathNameW`, `GetShortPathNameW`, `GetFileAttributesExW`), GIO event dispatch (`g_file_monitor_source_handle_event`).
- Integration role: Main engine behind `gwin32filemonitor`; owns native handles/buffer and emits normalized monitor events.
- Risks: Async lifetime complexity (callback frees `monitor`); potential edge-case races around cancel/finalize; rename pairing depends on adjacent notify records; attribute-change heuristic depends on current attribute query success.
- Study notes: Critical detail is file alias matching (long/short names) to avoid missing events when monitoring a single file.

## FILE: `sources/desktop/glib/gio/win32/gwin32fsmonitorutils.h`
- Purpose: Declares private monitor state and helper API for Win32 file monitor utilities.
- Important symbols/configuration: `GWin32FSMonitorPrivate` fields (`OVERLAPPED`, `file_notify_buffer`, `hDirectory`, cached wide-path/aliases, `self`, `fms`); alias enum values.
- Dependencies: Win32 types + GIO monitor types.
- Integration role: Shared data contract between high-level monitor object and low-level callback code.
- Risks: Struct is tightly tied to callback casting semantics (expects `OVERLAPPED` at head) and manual memory ownership.
- Study notes: `self`/`fms` are key for bridging OS callback context back into GIO event source.

## FILE: `sources/desktop/glib/gio/win32/gwinhttpfile.c`
- Purpose: Implements `GFile` operations for `http`/`https` URIs using WinHTTP-backed VFS.
- Important symbols/configuration: `_g_winhttp_file_new`; URI crack/create via `WinHttpCrackUrl`/`WinHttpCreateUrl`; interface methods for URI/path/parent/relative resolution; `query_info`, `read_fn`, `create`.
- Dependencies: `GWinHttpVfs` function table, WinHTTP handles, GIO file/stream abstractions.
- Integration role: Core object representing remote HTTP resource; used by VFS for file-style operations over URLs.
- Risks: Several error paths in `_g_winhttp_file_new` do not unref allocated `GWinHttpFile`; `resolve_relative_path()` does not ref `vfs` for child; `query_info()` appears to leak matcher/handles on some returns and has suspicious `SYSTEMTIME` to `GDateTime` conversion logic.
- Study notes: Feature surface is partial (replace/delete/mkdir/copy/move stubs disabled); semantics are closer to lightweight HTTP object access than full filesystem behavior.

## FILE: `sources/desktop/glib/gio/win32/gwinhttpfile.h`
- Purpose: Declares `GWinHttpFile` type and constructor.
- Important symbols/configuration: `GWinHttpFile` holds `GWinHttpVfs *vfs` and `URL_COMPONENTS url`; `_g_winhttp_file_new()`.
- Dependencies: `gwinhttpvfs.h`, GObject/GIO base types.
- Integration role: Shared type definition for file and stream implementations.
- Risks: Public struct exposes internals (URL components + VFS pointer), increasing tight coupling across compilation units.
- Study notes: Confirms object stores decomposed URL fields rather than raw URI string.

## FILE: `sources/desktop/glib/gio/win32/gwinhttpfileinputstream.c`
- Purpose: Implements `GFileInputStream` for WinHTTP GET reads.
- Important symbols/configuration: `_g_winhttp_file_input_stream_new`; lazy send (`request_sent` flag); `read_fn` uses `WinHttpSendRequest` + `WinHttpReadData`.
- Dependencies: WinHTTP request/connection handles via `GWinHttpVfs` dispatch table.
- Integration role: Returned by `g_winhttp_file_read()` to stream HTTP response body through GIO input stream API.
- Risks: `close_fn` closes connection but not request handle immediately (request closed in finalize); `GCancellable` is ignored.
- Study notes: Request is sent on first read, not at stream construction.

## FILE: `sources/desktop/glib/gio/win32/gwinhttpfileinputstream.h`
- Purpose: Declares WinHTTP file input stream type and constructor.
- Important symbols/configuration: Type macros and `_g_winhttp_file_input_stream_new(file, connection, request)`.
- Dependencies: `gio/gfileinputstream.h`, `gwinhttpfile.h`.
- Integration role: Interface boundary between file object and stream implementation.
- Risks: None beyond standard manual lifecycle requirements.
- Study notes: Constructor contract makes caller responsible for passing already-open WinHTTP handles.

## FILE: `sources/desktop/glib/gio/win32/gwinhttpfileoutputstream.c`
- Purpose: Implements `GFileOutputStream` writes over HTTP PUT requests.
- Important symbols/configuration: `_g_winhttp_file_output_stream_new`; per-write `WinHttpOpenRequest("PUT")`; `Content-Range` header based on internal `offset`.
- Dependencies: WinHTTP send/write/response helpers via VFS dispatch table.
- Integration role: Returned by `g_winhttp_file_create()` for upload-like writes.
- Risks: Stream keeps raw `file` pointer without explicit ref/unref handling; no explicit `close_fn`; `Content-Range` end byte uses `offset + count` (potential off-by-one depending on server expectations).
- Study notes: Design sends one PUT request per `write_fn` call, so behavior depends on server support for ranged incremental PUT.

## FILE: `sources/desktop/glib/gio/win32/gwinhttpfileoutputstream.h`
- Purpose: Declares WinHTTP file output stream type and constructor.
- Important symbols/configuration: Type macros and `_g_winhttp_file_output_stream_new(file, connection)`.
- Dependencies: `gio/gfileoutputstream.h`, `gwinhttpfile.h`.
- Integration role: Header bridge for file->stream creation path.
- Risks: API exposes handle-driven construction; ownership rules must be followed by caller/implementation pair.
- Study notes: Minimal declaration file; behavior lives entirely in `.c`.

## FILE: `sources/desktop/glib/gio/win32/gwinhttpvfs.c`
- Purpose: Implements WinHTTP-backed `GVfs` extension for `http`/`https`, with dynamic runtime binding to `winhttp.dll`.
- Important symbols/configuration: `lookup_funcs()` + `GWinHttpDllFuncs`; extension registration `"winhttp"` with priority 10; wrapped local VFS fallback; helpers `_g_winhttp_set_error`, `_g_winhttp_response`, `_g_winhttp_query_header`.
- Dependencies: GIO VFS APIs, Win32 dynamic loading (`LoadLibraryW`, `GetProcAddress`), custom `winhttp.h`.
- Integration role: Entry point that claims URI schemes, creates `GWinHttpFile` objects, and centralizes WinHTTP function pointers/error handling.
- Risks: `get_supported_uri_schemes()` allocates merged array each call with unclear ownership expectations; DLL/module lifetime unmanaged (no unload); behavior relies on function table completeness.
- Study notes: Dynamic binding is deliberate for toolchain/OS compatibility (no import lib dependency, optional availability).

## FILE: `sources/desktop/glib/gio/win32/gwinhttpvfs.h`
- Purpose: Declares WinHTTP VFS object, dynamic function table, and shared helper APIs.
- Important symbols/configuration: `GWinHttpDllFuncs` function pointers for all WinHTTP operations used; `GWinHttpVfs` fields `wrapped_vfs` and `session`.
- Dependencies: `gio/gvfs.h`, Win32 headers, local `winhttp.h`.
- Integration role: Common contract for VFS, file, and stream modules to call WinHTTP through indirection.
- Risks: If `funcs` is `NULL` (lookup failure), callers must avoid dereference; tight ABI coupling to custom header definitions.
- Study notes: Header explains historical reason for dynamic lookup (mingw/import-library gap).

## FILE: `sources/desktop/glib/gio/win32/meson.build`
- Purpose: Build definition for Win32-specific GIO static library.
- Important symbols/configuration: `giowin32_sources` list; `static_library('giowin32', ...)`; hidden symbol visibility; `pic : true`; compile args `gio_c_args`, `gio_c_args_internal`.
- Dependencies: `libintl`, `gioenumtypes_dep`, `libglib_dep`, `gmodule_inc_dep`.
- Integration role: Pulls monitor + WinHTTP implementation units into one internal platform library.
- Risks: Static composition means missing source in list directly drops feature at build time.
- Study notes: Useful manifest for tracing exactly which Win32 backend units are compiled.

## FILE: `sources/desktop/glib/gio/win32/winhttp.h`
- Purpose: Local compatibility header providing WinHTTP types/constants/prototypes (derived from WINE + added constants).
- Important symbols/configuration: `HINTERNET`, `URL_COMPONENTS`, WinHTTP flags/query constants, WinHTTP error code defines, function prototypes used for dynamic binding.
- Dependencies: Windows base types/macros (`DWORD`, `LPCWSTR`, etc.).
- Integration role: Enables compilation without relying on system SDK `winhttp.h` completeness/import setup.
- Risks: Constant/prototype drift versus actual Windows SDK can cause subtle ABI/semantic mismatches.
- Study notes: Contains explicit comments documenting corrected `WinHttpOpenRequest` signature and manually added constants/error codes.

