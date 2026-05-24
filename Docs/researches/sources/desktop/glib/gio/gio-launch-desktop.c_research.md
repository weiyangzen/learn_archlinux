# Research: sources/desktop/glib/gio/gio-launch-desktop.c

Source group: `group-009763-791c1842f7b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/ginputstream.c`
- **Purpose:** Core `GInputStream` implementation: sync/async read, read-all, read-bytes, skip, close, plus pending/closed state handling.
- **Important symbols/config:** `GInputStreamPrivate` (`closed`, `pending`, `outstanding_callback`), vfunc defaults (`g_input_stream_real_*`), `g_input_stream_set_pending()/clear_pending()`, thread-vs-pollable async detection helpers.
- **Dependencies:** `GCancellable`, `GAsyncResult`/`GTask`, `GSeekable`, `GPollableInputStream`, `GIOError` domain.
- **Integration role:** Base class contract used by all concrete input streams; enforces one outstanding operation, common cancellation semantics, and fallback async behavior.
- **Risks/study notes:** Subclasses overriding async must override the full async family consistently; pending flag manipulation around seek fallback is subtle; cancellation may return partial progress by design.

## `sources/desktop/glib/gio/ginputstream.h`
- **Purpose:** Public API and class/vfunc declaration for `GInputStream`.
- **Important symbols/config:** `GInputStreamClass` vfuncs (`read_fn`, `skip`, `close_fn`, async variants), availability macros (`GIO_AVAILABLE_IN_*`), inclusion guard restricting direct include.
- **Dependencies:** `gio/giotypes.h`, GObject type macros.
- **Integration role:** ABI contract between libgio and stream subclasses/callers.
- **Risks/study notes:** Vfunc layout and reserved slots are ABI-sensitive; implementers must match semantics documented in `.c`.

## `sources/desktop/glib/gio/gio-autocleanups.h`
- **Purpose:** Defines `g_autoptr()` cleanup functions for many GIO types.
- **Important symbols/config:** `G_DEFINE_AUTOPTR_CLEANUP_FUNC(...)`; excluded under `__GI_SCANNER__`.
- **Dependencies:** GLib auto-cleanup macro support and each type’s unref/free API.
- **Integration role:** Pulled via `gio.h` to improve memory safety and readability in C callers.
- **Risks/study notes:** Compile-time convenience only; correctness depends on pairing each type with the right destructor.

## `sources/desktop/glib/gio/gio-launch-desktop.c`
- **Purpose:** Tiny wrapper executable for desktop launches; sets `GIO_LAUNCHED_DESKTOP_FILE_PID` then `execvp()`.
- **Important symbols/config:** `main()`, Linux-only `set_up_journal()`, local reimplementation of `sd_journal_stream_fd()` (`journal_stream_fd()`), `_g_fd_is_journal()`.
- **Dependencies:** POSIX process/syscall APIs; Linux journald socket `/run/systemd/journal/stdout`; internal `gjournal-private.h`.
- **Integration role:** Used in launch path where PID env propagation is hard via plain `posix_spawn()`/`fork` choreography.
- **Risks/study notes:** Linux journald redirect is best-effort and silent on setup failure; wrapper intentionally avoids GLib linkage footprint.

## `sources/desktop/glib/gio/gio-querymodules.c`
- **Purpose:** CLI tool to scan GIO module directories and regenerate `giomodule.cache`.
- **Important symbols/config:** `is_valid_module_name()`, `query_dir()`, symbol lookup for module query entrypoints, cache write/unlink behavior.
- **Dependencies:** `GModule`, directory APIs (`GDir`), file I/O, `_g_io_module_extract_name()`.
- **Integration role:** Build/runtime maintenance utility so extension points resolve quickly without rescanning modules every launch.
- **Risks/study notes:** Platform-specific filename filters can miss atypical modules; errors are logged but scan continues, so cache can be partial.

## `sources/desktop/glib/gio/gio-tool-cat.c`
- **Purpose:** `gio cat` subcommand; streams GIO file content to stdout.
- **Important symbols/config:** `STREAM_BUFFER_SIZE`, `cat(GFile*)`, `handle_cat()`.
- **Dependencies:** `g_file_read()`, `g_input_stream_read()`, raw `write()` loop for stdout.
- **Integration role:** Demonstrates URI-transparent reads (`smb://...`, etc.) through GIO.
- **Risks/study notes:** Mixed GLib stream read + POSIX write loop; write error handling is correct for `EINTR`, but no binary/text mode nuance beyond platform defaults.

## `sources/desktop/glib/gio/gio-tool-copy.c`
- **Purpose:** `gio copy` subcommand; copies one or many sources to destination.
- **Important symbols/config:** copy flags mapping (`backup`, `interactive`, `preserve`, `nofollow`, default perms/time), `show_progress()`.
- **Dependencies:** `g_file_copy()`, `GFileCopyFlags`, GOption parsing, helper `file_is_dir()`.
- **Integration role:** URI-capable `cp` equivalent across GVfs backends.
- **Risks/study notes:** Option table reuses short `-p` for both `--progress` and `--preserve` (potential ambiguity/bug); interactive overwrite only retries once per conflict.

## `sources/desktop/glib/gio/gio-tool-info.c`
- **Purpose:** `gio info` subcommand; prints file or filesystem attributes.
- **Important symbols/config:** `--attributes`, `--filesystem`, `--query-writable`, `show_info()`, `show_attributes()`, writable namespace queries.
- **Dependencies:** `GFileInfo`, `g_file_query_info()`, Unix mount helpers on `G_OS_UNIX`.
- **Integration role:** Inspection/debug utility for GIO metadata model and backend capabilities.
- **Risks/study notes:** Output formatting does string flatten/escaping; filesystem and file-info paths have different attribute expectations.

## `sources/desktop/glib/gio/gio-tool-launch.c`
- **Purpose:** `gio launch` subcommand; launches app from desktop file with optional file args.
- **Important symbols/config:** Unix-only implementation via `GDesktopAppInfo`, pre-validate desktop file using `GKeyFile`.
- **Dependencies:** `g_desktop_app_info_new_from_filename()`, `g_app_info_launch()`.
- **Integration role:** Controlled launcher path for `.desktop` entries including `%k` expansion support.
- **Risks/study notes:** Unsupported on non-Unix/Apple builds; argument files become `GFile` list (not raw argv strings).

## `sources/desktop/glib/gio/gio-tool-list.c`
- **Purpose:** `gio list` subcommand; directory listing with optional long/hidden/URI/display-name modes.
- **Important symbols/config:** synthesized `global_attributes`, `show_file_listing()`, `--long`, `--print-uris`, `--nofollow-symlinks`.
- **Dependencies:** `g_file_enumerate_children()`, `GFileInfo` attribute APIs.
- **Integration role:** GIO-aware `ls` equivalent across local/remote locations.
- **Risks/study notes:** Attribute set is dynamically concatenated; long output suppresses attributes already shown in fixed columns.

## `sources/desktop/glib/gio/gio-tool-mime.c`
- **Purpose:** `gio mime` subcommand; query or set default app handler for MIME type.
- **Important symbols/config:** `get_app_info_for_id()`, read mode (default/registered/recommended), set mode (`g_app_info_set_as_default_for_type`).
- **Dependencies:** `GAppInfo` registry APIs.
- **Integration role:** User-facing MIME association management.
- **Risks/study notes:** Handler lookup scans all apps and consumes refs manually; failures are explicit and non-interactive.

## `sources/desktop/glib/gio/gio-tool-mkdir.c`
- **Purpose:** `gio mkdir` subcommand; create directories with optional parents.
- **Important symbols/config:** `--parent` switches between `g_file_make_directory()` and `_with_parents()`.
- **Dependencies:** `GFile` creation APIs.
- **Integration role:** URI-capable mkdir utility.
- **Risks/study notes:** In shown code, `file` is unref’d only in non-parent branch, implying a leak when `--parent` is used repeatedly.

## `sources/desktop/glib/gio/gio-tool-monitor.c`
- **Purpose:** `gio monitor` subcommand; monitor files/dirs/mount events continuously.
- **Important symbols/config:** multiple watch modes (`--dir`, `--file`, `--direct`, `--silent`, `--mounts`, `--no-moves`), `watch_callback()`, `add_watch()`.
- **Dependencies:** `GFileMonitor`, `g_main_context_iteration()`.
- **Integration role:** Diagnostics tool for backend file notification behavior.
- **Risks/study notes:** Monitors are intentionally leaked to keep watches alive; auto-detect path in `add_watch()` queries info and should be reviewed for temporary object cleanup.

## `sources/desktop/glib/gio/gio-tool-mount.c`
- **Purpose:** `gio mount` subcommand suite: mount/unmount/eject/list/monitor volumes and drives.
- **Important symbols/config:** large option matrix (`--device`, `--unmount`, `--eject`, `--stop`, `--monitor`, `--detail`, TCRYPT options), mount op callbacks, global `outstanding_mounts` + main loop.
- **Dependencies:** `GVolumeMonitor`, `GMountOperation`, `GDrive/GVolume/GMount` async APIs, optional termios for hidden password input.
- **Integration role:** Central CLI frontend to GVfs volume lifecycle and interactive authentication.
- **Risks/study notes:** Complex async state machine; global mutable flags and counters make behavior sensitive to callback ordering; intended for single-process CLI, not library reuse.

## `sources/desktop/glib/gio/gio-tool-move.c`
- **Purpose:** `gio move` subcommand; move one or many files.
- **Important symbols/config:** flags (`backup`, `interactive`, `no-copy-fallback`), progress callback similar to copy tool.
- **Dependencies:** `g_file_move()`, `GFileCopyFlags`.
- **Integration role:** URI-capable `mv`, including backend fallback control.
- **Risks/study notes:** Interactive flow retries with overwrite once; no-copy-fallback can surface cross-backend move failures directly.

## `sources/desktop/glib/gio/gio-tool-open.c`
- **Purpose:** `gio open` subcommand; open locations with default app asynchronously.
- **Important symbols/config:** URI normalization workaround for non-URI args, `g_app_info_launch_default_for_uri_async()`, `n_outstanding`.
- **Dependencies:** `GAppInfo` async launch API, main context iteration.
- **Integration role:** Desktop integration command for file/URI opening.
- **Risks/study notes:** Concurrent async launches tracked manually; URI handling deliberately avoids over-normalizing already-URI input.

## `sources/desktop/glib/gio/gio-tool-remove.c`
- **Purpose:** `gio remove` subcommand; delete locations.
- **Important symbols/config:** `--force` ignores `NOT_FOUND`.
- **Dependencies:** `g_file_delete()`, `G_IO_ERROR` matching.
- **Integration role:** URI-aware `rm` equivalent.
- **Risks/study notes:** No recursive delete logic; behavior depends on backend semantics for deleting non-empty directories.

## `sources/desktop/glib/gio/gio-tool-rename.c`
- **Purpose:** `gio rename` subcommand; rename by display name API.
- **Important symbols/config:** `g_file_set_display_name()`, strict two-argument validation.
- **Dependencies:** `GFile` rename API and URI reporting.
- **Integration role:** Simple rename frontend with backend-aware naming rules.
- **Risks/study notes:** Uses display-name semantics (may differ from raw filename mutation on some backends/locales).

## `sources/desktop/glib/gio/gio-tool-save.c`
- **Purpose:** `gio save` subcommand; reads stdin and writes to destination via create/append/replace.
- **Important symbols/config:** flags (`--backup`, `--create`, `--append`, `--private`, `--unlink`, `--etag`, `--print-etag`), buffered stdin→`GOutputStream`.
- **Dependencies:** `g_file_create()/append_to()/replace()`, `g_output_stream_write_all()`, raw `read()` from stdin.
- **Integration role:** CLI bridge from pipelines into GIO destinations (local/remote).
- **Risks/study notes:** Read errors from stdin are generic; etag flow supports optimistic overwrite checks.

## `sources/desktop/glib/gio/gio-tool-set.c`
- **Purpose:** `gio set` subcommand; set/unset file attributes with explicit type parsing.
- **Important symbols/config:** `--type`, `--nofollow-symlinks`, `--delete`, `attribute_type_from_string()`, `hex_unescape()` for bytestring.
- **Dependencies:** `g_file_set_attribute()`, GIO attribute type system.
- **Integration role:** Low-level metadata mutation tool for scripts/admin workflows.
- **Risks/study notes:** Numeric parsing is permissive (`atol`/`strto*`); bytestring unescape assumes `\xHH` shape but does not fully validate hex digits.

## `sources/desktop/glib/gio/gio-tool-trash.c`
- **Purpose:** `gio trash` subcommand; trash, list trash, restore, or empty trash.
- **Important symbols/config:** `--force`, `--empty`, `--list`, `--restore`; macOS feature gating; `restore_trash()`, `delete_trash_file()`.
- **Dependencies:** trash URI backend (`trash:`), `G_FILE_ATTRIBUTE_TRASH_ORIG_PATH`, recursive enumeration/deletion helpers.
- **Integration role:** Safe-delete and recovery frontend over GIO trash abstraction.
- **Risks/study notes:** Restore may recreate parent directories; overwrite on restore requires `--force`; behavior differs on macOS (list/restore/empty unsupported).

## `sources/desktop/glib/gio/gio-tool-tree.c`
- **Purpose:** `gio tree` subcommand; recursive tree view for locations.
- **Important symbols/config:** `do_tree()` recursion, hidden/symlink options, ASCII branch pattern bitmask.
- **Dependencies:** `g_file_enumerate_children()`, `GFileInfo` type/target-uri attributes.
- **Integration role:** Hierarchy visualization for local/remote backends.
- **Risks/study notes:** Recursion + bitmask (`1<<level`) can degrade at deep depths; symlink-following can recurse into large or cyclic structures via target URIs.

## `sources/desktop/glib/gio/gio-tool.c`
- **Purpose:** Main `gio` CLI dispatcher and shared helpers.
- **Important symbols/config:** error/help printers, attribute/type conversion helpers, `gio_subcommands[]` table, `usage()`, `main()` command routing.
- **Dependencies:** GLib i18n, locale binding, helper functions from subcommand files.
- **Integration role:** Single entrypoint for all `gio <subcommand>` operations.
- **Risks/study notes:** Dispatch table is authoritative for available commands; unknown command handling intentionally falls back to general usage.

## `sources/desktop/glib/gio/gio-tool.h`
- **Purpose:** Internal header for gio CLI tool modules.
- **Important symbols/config:** shared helper prototypes and all `handle_*` subcommand declarations.
- **Dependencies:** GLib/GIO core types.
- **Integration role:** Contracts between `gio-tool.c` and per-subcommand compilation units.
- **Risks/study notes:** Adding a new subcommand requires sync between this header and `gio_subcommands[]` in `gio-tool.c`.

## `sources/desktop/glib/gio/gio.h`
- **Purpose:** Umbrella public header for the full GIO API surface.
- **Important symbols/config:** defines `__GIO_GIO_H_INSIDE__`, includes all component headers, then `gio-autocleanups.h`.
- **Dependencies:** Entire GIO module graph.
- **Integration role:** Canonical include (`#include <gio/gio.h>`) expected by most consumers.
- **Risks/study notes:** Include-order and feature-macro behavior matter for platform-specific headers (Unix/socket/etc.).

## `sources/desktop/glib/gio/gio.stp.in`
- **Purpose:** SystemTap probe script template exposing `GTask` lifecycle markers.
- **Important symbols/config:** probes for `task_new`, task data/source tag/priority set, before-return, propagate, before/after run-in-thread.
- **Dependencies:** Runtime libgio SONAME placeholders (`@ABS_GLIB_RUNTIME_LIBDIR@`, libtool version vars), SystemTap syntax.
- **Integration role:** Observability tooling for async/task behavior without modifying app code.
- **Risks/study notes:** Tight coupling to runtime library naming/versioning; template substitution must match installed lib paths.

## `sources/desktop/glib/gio/gio_probes.d`
- **Purpose:** DTrace/SystemTap provider definition for GIO probes.
- **Important symbols/config:** `provider gio { probe task__* ... }`.
- **Dependencies:** DTrace-style probe generation pipeline.
- **Integration role:** Source of truth for probe signatures used by generated headers and tracing macros.
- **Risks/study notes:** Signature drift here breaks probe consumers and generated artifacts.

## `sources/desktop/glib/gio/gio_trace.h`
- **Purpose:** Trace macro shim enabling/disabling probe calls at compile time.
- **Important symbols/config:** `TRACE(probe)` macro, `HAVE_DTRACE` and `__clang_analyzer__` guards, requires `config.h` first.
- **Dependencies:** generated `gio_probes.h` when tracing is enabled.
- **Integration role:** Lets core code embed tracepoints with near-zero overhead when unavailable.
- **Risks/study notes:** Missing `config.h` inclusion is a hard compile error by design (`SIZEOF_CHAR` check).

