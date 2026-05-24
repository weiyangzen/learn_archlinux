# Research: sources/gaming/wine/dlls/setupapi/setupapi_private.h

Source group: `group-019424-3a4d77cd8de7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/setupapi/queue.c`

- **Purpose**
  - Implements SetupAPI file queue lifecycle and execution: queue creation, enqueue copy/delete/rename operations, scan, commit, and default callback behavior.
  - Handles ANSI/Wide callback bridging and INF-driven queue population (`SetupQueue*Section*`, `SetupQueueDefaultCopy*`).

- **Important symbols / configuration**
  - Core structs: `file_queue`, `file_op_queue`, `file_op`, `source_media`.
  - Queue integrity marker: `FILE_QUEUE_MAGIC`.
  - Callback bridge: `QUEUE_callback_WtoA`.
  - Execution core: `SetupCommitFileQueueW`, including `SPFILENOTIFY_*` flow.
  - Copy engine: `do_file_copyW()` honors many `SP_COPY_*` flags; cabinet fallback via `extract_cabinet_file()` and `SetupIterateCabinetW()`.
  - Default callback context: `default_callback_context` (`SetupInitDefaultQueueCallbackEx`).

- **Dependencies**
  - Win32 file/heap/version APIs (`CopyFileW`, `MoveFileW`, `DeleteFileW`, version info APIs, `MoveFileExW` reboot scheduling).
  - INF parser APIs (`SetupFindFirstLineW`, `SetupGetStringFieldW`, `SetupGetSourceFileLocationW`, `SetupGetSourceInfoW`).
  - Private helpers from `setupapi_private.h` (`strdupWtoA`, `strdupAtoW`, callback context).
  - Cabinet iteration implemented in `setupcab.c`.

- **Integration role**
  - Central runtime for installers using SetupAPI queue model.
  - Connects INF metadata -> queued operations -> callback-driven UI/policy decisions.
  - Provides exported queue APIs listed in `.spec`.

- **Risks / limitations**
  - Several unimplemented/partial behaviors (`LayoutInf`, some copy styles, alternate platform APIs).
  - Allocation paths in `get_source_media()` use `realloc`/`malloc` without full failure checks.
  - Potential behavioral mismatch: `SetupDefaultQueueCallbackW` handles `SPFILENOTIFY_STARTRENAME` by calling `SetupRenameErrorW` (looks inconsistent with A path and expected semantics).
  - Error-dialog APIs (`Setup*Error*`) are mostly stubs returning skip.
  - Uses fixed `MAX_PATH` buffers in multiple paths.

- **Study notes**
  - Trace `SetupQueueCopySectionW()` + `get_source_info()` for INF interpretation.
  - Trace callback decision loops in `SetupCommitFileQueueW()` for retry/skip/newpath behavior.
  - Compare A/W default callbacks for parity bugs.

---

## `sources/gaming/wine/dlls/setupapi/setupapi.rc`

- **Purpose**
  - Defines SetupAPI UI resources: strings and dialogs for copy/progress and “Files Needed” media prompt.

- **Important symbols / configuration**
  - String IDs: `IDS_PROMPTDISK`, `IDS_UNKNOWN`, `IDS_COPYFROM`, `IDS_INFO`.
  - Dialog resources: `COPYFILEDLGORD`, `IDPROMPTFORDISK`.
  - Control IDs align with `setupapi_private.h` constants (`SOURCESTRORD`, `DESTSTRORD`, `IDC_PATH`, etc.).

- **Dependencies**
  - Includes `setupapi_private.h` for shared resource IDs.
  - Runtime dialog handling elsewhere in SetupAPI code.

- **Integration role**
  - Provides user-facing text/layout used by default queue/media prompting flows.

- **Risks / limitations**
  - English-only base resource in this file; localization depends on separate `.po`/resource pipeline.
  - Legacy dialog/class choices may not fully match modern Windows UX.

- **Study notes**
  - Map resource IDs to callback/UI code paths to verify which dialogs are actually invoked vs stubbed paths.

---

## `sources/gaming/wine/dlls/setupapi/setupapi.spec`

- **Purpose**
  - Export definition for `setupapi.dll`: declares calling conventions, forwards to `cfgmgr32`, direct implementations, aliases, and stubs.

- **Important symbols / configuration**
  - Massive set of `@ stdcall` exports; many `CM_*` forwarded to `cfgmgr32`.
  - Numerous `@ stub` declarations mark unimplemented surface area.
  - Internal/private exports (`pSetup*`) included for compatibility with software using undocumented APIs.

- **Dependencies**
  - Strong ABI contract with external callers and with `cfgmgr32`.
  - Must stay synchronized with implemented functions in C sources.

- **Integration role**
  - Primary ABI map controlling what Windows apps can call and how Wine routes those calls.

- **Risks / limitations**
  - High stub density means broad API presence but partial behavior.
  - Any signature/forward mismatch causes hard compatibility failures.

- **Study notes**
  - Use this as the authoritative “implemented vs stubbed vs forwarded” inventory before touching behavior.

---

## `sources/gaming/wine/dlls/setupapi/setupapi_private.h`

- **Purpose**
  - Internal header for SetupAPI module-wide constants, helper conversions, internal function declarations, and shared globals.

- **Important symbols / configuration**
  - Resource/control IDs used by `.rc` and UI code.
  - Registry key constants (`REG_INSTALLEDFILES`, `REG_VERSIONCONFLICT`).
  - Inline conversion helpers: `strdupWtoA`, `strdupAtoW`.
  - Callback bridge context: `callback_WtoA_context`.
  - Internal parser hooks: `PARSER_get_dest_dir`, `PARSER_get_inf_filename`.

- **Dependencies**
  - Win32 headers, standard allocation functions, and Wine annotations/macros for alloc/dealloc contracts.

- **Integration role**
  - Glue contract among `queue.c`, `setupcab.c`, parser code, and other SetupAPI internals.

- **Risks / limitations**
  - Inline conversion helpers allocate with `malloc`; callers must free consistently (mixed `free`/`HeapFree` patterns need care).
  - Internal declarations expose coupling to parser internals.

- **Study notes**
  - Treat as the private API surface; verify callers of each declared helper for ownership conventions.

---

## `sources/gaming/wine/dlls/setupapi/setupcab.c`

- **Purpose**
  - Implements cabinet iteration/extraction APIs (`SetupIterateCabinetA/W`) using FDI callbacks; initializes global SetupAPI process state in `DllMain`.

- **Important symbols / configuration**
  - FDI callback adapters: `sc_cb_open/read/write/close/lseek`, `sc_FNNOTIFY_A`.
  - Context struct `SC_HSC_A` tracks callback, current/next cab paths, target extraction path.
  - W wrapper: `SetupIterateCabinetW()` converts to A path and callback-translates events.
  - Globals: `OsVersionInfo`, `SETUPAPI_hInstance`.

- **Dependencies**
  - FDI library (`fdi.h`, `FDICreate/FDICopy/FDIDestroy`).
  - SetupAPI callback contract (`SPFILENOTIFY_*` payloads).
  - Win32 file APIs and ANSI/Wide conversions.

- **Integration role**
  - Backend used by queue copy fallback when source file may be inside `.cab`.

- **Risks / limitations**
  - Mostly ANSI-native core; W support is translation wrapper (extra conversion edge cases possible).
  - Uses fixed-size path buffers and manual string ops (`strcpy`, `sprintf`).
  - Some behaviors are marked FIXME (file timestamps/attributes after extraction).

- **Study notes**
  - Follow `fdintCOPY_FILE` and `fdintNEXT_CABINET` branches to understand how caller callback controls extraction and media changes.

---

## `sources/gaming/wine/dlls/setupapi/stringtable.c`

- **Purpose**
  - Implements SetupAPI string table APIs (`StringTable*`): create, add, lookup, duplicate, set/get extra data, id->string conversion.

- **Important symbols / configuration**
  - Storage model: single `data` blob with hash bucket table (`BUCKET_COUNT=509`) + chained entries by relative offsets.
  - `max_extra_size` reserves per-entry extra bytes.
  - Hash: sum of chars with minor high-byte flag handling; optional case-sensitive behavior.
  - IDs are offsets into `data` region.

- **Dependencies**
  - Internal allocators (`MyMalloc`, `MyFree`), wide string helpers, locale capture (`GetThreadLocale`).

- **Integration role**
  - Shared utility for SetupAPI internals needing deduplicated string storage with optional side payload.

- **Risks / limitations**
  - Reallocation path (`_recalloc`) not checked for NULL before reuse.
  - `StringTableGetExtraData` size check appears reversed for some callers (`table->max_extra_size > extra_size` fails).
  - `StringTableTrim` unimplemented.
  - Simple hash + chaining can degrade with collisions.

- **Study notes**
  - Understand ID validity and offset math before modifying; many APIs depend on stable offset semantics.

---

## `sources/gaming/wine/dlls/setupapi/stubs.c`

- **Purpose**
  - Contains placeholder implementations for unimplemented SetupAPI functions, mostly logging `FIXME` and returning fallback values.

- **Important symbols / configuration**
  - Stub families: file log APIs, source list APIs, some `SetupDi*` UI/icon APIs, disk-space queries, reboot prompt, etc.
  - Common pattern: set `ERROR_CALL_NOT_IMPLEMENTED` and return failure; some return success for compatibility (`SetupAddToSourceList*`, `SetupTerminateFileLog`).

- **Dependencies**
  - Wine debug channel logging; public SetupAPI/cfgmgr32 types.

- **Integration role**
  - Keeps exported ABI callable while signaling missing behavior, allowing apps to proceed when they tolerate no-op implementations.

- **Risks / limitations**
  - Silent compatibility traps when stubs return success without effect.
  - Behavior divergence from Windows can affect installer/device workflows.

- **Study notes**
  - Cross-check with `setupapi.spec` to prioritize high-impact stubs for future implementation work.

