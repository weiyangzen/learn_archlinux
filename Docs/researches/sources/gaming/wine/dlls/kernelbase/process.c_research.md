# Research: sources/gaming/wine/dlls/kernelbase/process.c

Source group: `group-018964-8dfd19be3aea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/kernelbase/path.c`

**Purpose**
- Implements a large compatibility surface for Win32 path and URL APIs in Wine `kernelbase`, covering `PathCch*`, legacy `Path*`, and `Url*` families.
- Handles canonicalization, combination, root parsing, extension handling, UNC/disk/prefixed paths, URL parsing/canonicalization/escaping, and URL-path conversion.

**Important symbols / configuration**
- Root/prefix helpers: `is_prefixed_unc()`, `is_prefixed_disk()`, `is_prefixed_volume()`, `get_root_end()`, `PathCchSkipRoot()`.
- Canonicalization core: `PathAllocCanonicalize()` with flag interplay (`PATHCCH_ALLOW_LONG_PATHS`, `PATHCCH_ENSURE_IS_EXTENDED_LENGTH_PATH`, `PATHCCH_DO_NOT_NORMALIZE_SEGMENTS`).
- Combine APIs: `PathAllocCombine()`, `PathCchCombineEx()`, `PathCchAppendEx()`.
- URL engine: `parse_url()`, `ParseURLA/W()`, `UrlEscapeW()`, `UrlUnescapeW()`, `rewrite_url()`, `UrlCanonicalizeW()`, `UrlCombineW()`.
- Scheme behavior tables/helpers: `url_schemes[]`, `scheme_is_opaque()`, `scheme_preserves_backslashes()`, `scheme_is_always_relative()`.
- Character validation: `path_charclass[]`, `PathIsValidCharA/W()`.
- Hashing: `HashData()` and `UrlHashA/W()` using `hashdata_lookup[256]`.
- Notable stubs/partials: `IsInternetESCEnabled()` stub false, `UrlFixupW()` stub-like passthrough, several `FIXME` flag/feature paths.

**Dependencies**
- Heavy use of Win32/NT RTL and shell/path APIs: `Rtl*`, `Nt*`-adjacent helpers, `PathCch*`, `Str*`, `SearchPath*`, `GetFileAttributes*`, registry APIs, conversion APIs (`MultiByteToWideChar`, `WideCharToMultiByte`).
- Relies on Wine debug/exception scaffolding (`WINE_DEFAULT_DEBUG_CHANNEL(path)`, `__TRY/__EXCEPT_PAGE_FAULT`).

**Integration role**
- Central compatibility layer between Windows apps and Wine filesystem/URL semantics.
- Normalizes edge-case behavior expected by apps (e.g., slash collapsing, UNC handling, DOS-drive quirks, query/hash ordering differences by scheme).
- Bridges ANSI/Wide variants by converting through `WCHAR` implementations.

**Risks / edge cases**
- Very behavior-sensitive code; small logic changes can break app compatibility (especially URL canonicalization and dot-segment rules).
- Multiple APIs have nuanced buffer-length contracts (`E_POINTER` plus size-out semantics); easy regression point.
- Mixed legacy/new API semantics (`Path*` vs `PathCch*`) can diverge unexpectedly.
- Some functionality intentionally incomplete/ignored flags (`FIXME`, unimplemented flags), creating compatibility gaps.
- Uses fixed-size stack buffers in several ANSI wrappers (`MAX_PATH`, `INTERNET_MAX_URL_LENGTH`) where truncation assumptions matter.

**Study notes**
- Read in layers: (1) root detection/canonicalization, (2) combine/append/remove ops, (3) URL parse/escape/canonicalize state machine.
- `rewrite_url()` is the key complexity center; track how per-scheme helpers influence slash, host, dot, query/hash handling.
- For debugging regressions, compare behavior across `PathCch*` and legacy `Path*` wrappers first, then inspect flag normalization paths.

---

## FILE: `sources/gaming/wine/dlls/kernelbase/process.c`

**Purpose**
- Implements process creation/control and environment APIs for Wine `kernelbase`, including `CreateProcess*`, handle/process metadata APIs, startup/std-handle APIs, env var/string APIs, and proc-thread attribute list support.

**Important symbols / configuration**
- Process launch pipeline:
  - `find_exe_file()` resolves executables via `RtlGetExePath()` + `SearchPathW()`.
  - `get_file_name()` extracts executable from command line and may rebuild quoted cmdline.
  - `create_process_params()` builds `RTL_USER_PROCESS_PARAMETERS`, console/std-handle inheritance, env conversion.
  - `create_nt_process()` calls `NtCreateUserProcess()` with `PS_ATTRIBUTE_LIST`.
  - Fallbacks: `create_vdm_process()` for 16-bit/DOS-like images, `create_cmd_process()` for `.bat/.cmd`.
- Public entrypoints: `CreateProcessInternalW/A`, `CreateProcessW/A`, `CreateProcessAsUserW/A`.
- Extended startup attributes parsed from `_PROC_THREAD_ATTRIBUTE_LIST`:
  - parent process, handle list, pseudoconsole, job list, machine type, etc.
- Attribute-list helpers: `InitializeProcThreadAttributeList()`, `UpdateProcThreadAttribute()`, `validate_proc_thread_attribute()`.
- Global shutdown state: `shutdown_flags`, `shutdown_priority`.
- Startup globals: `command_lineA`, `command_lineW` initialized in `init_startup_info()`.

**Dependencies**
- Strong NT native dependency: `NtCreateUserProcess`, `NtQueryInformationProcess`, `NtSetInformationProcess`, `NtDuplicateObject`, `NtOpenProcess`, `NtTerminateProcess`, `Rtl*` environment/process-parameter routines.
- Uses PEB/TEB internals (`NtCurrentTeb()->Peb->ProcessParameters`) for std handles, process group, environment, command line.
- Integrates with console subsystem (`wine/condrv.h`, pseudoconsole handling).

**Integration role**
- Core runtime bridge for launching and managing child processes under Wine while preserving Windows-compatible semantics.
- Connects Win32-facing flags/structures to NT-level process creation attributes.
- Provides process/environment behavior consumed by most Windows applications at startup and runtime.

**Risks / edge cases**
- Security/compatibility sensitivity in handle inheritance and parent-process spoofing (`PROC_THREAD_ATTRIBUTE_PARENT_PROCESS`, handle list propagation).
- Command-line parsing/quoting behavior (`get_file_name()`) is compatibility-critical and historically fragile.
- Several APIs are stubs/partial (`GetApplicationRestartSettings`, `GetProcessMitigationPolicy`, `SetProcessAffinityUpdateMode`, etc.), potentially impacting modern app expectations.
- Environment conversion paths (ANSI↔Unicode) and size calculations can misbehave on malformed blocks.
- Process creation fallbacks based on status codes/extensions may diverge from native corner cases.

**Study notes**
- Focus first on `CreateProcessInternalW()` control flow; it orchestrates nearly all behavior.
- Then inspect `create_process_params()` to understand console/std-handle/env inheritance semantics.
- For feature gaps, scan `FIXME`/stubbed functions and unsupported proc-thread attributes to map compatibility limits quickly.

