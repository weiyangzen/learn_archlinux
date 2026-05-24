# Research: sources/gaming/wine/dlls/ntdll/locale_private.h

Source group: `group-019238-66f9e36a2978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/gaming/wine/dlls/ntdll/loader.c`

**Purpose**
- Implements Wine `ntdll` loader core: module discovery, mapping, import fixups, dependency graphing, attach/detach sequencing, TLS setup, and exported `Ldr*/Rtl*` loader APIs.
- Bridges PE-style loading and Wine Unix backend loading (`load_so_dll`, `WINE_UNIX_CALL` paths).

**Important symbols / configuration**
- Core state: `loader_section`, `dlldir_section`, `peb_lock`, `ldr` (`PEB_LDR_DATA`), `base_address_index_tree`, `hash_table`, `cached_modref`.
- Module model: `WINE_MODREF` + `LDR_DDAG_NODE` dependency lists (`Dependencies`, `IncomingDependencies`), refcounts (`LoadCount`, `-1` pinned).
- Search-path controls: `dll_safe_mode`, `path_safe_mode`, `default_search_flags`, `dll_directory`, `dll_dir_list`, `default_load_path`, `system_dll_path`.
- Boot/runtime toggles: `imports_fixup_done`, `process_detaching`, `is_prefix_bootstrap`, `known_dlls_ntdir`.
- Export resolution path: `find_named_export`, `find_ordinal_export`, forwarders via `find_forwarded_export`, API-set remapping (`get_apiset_entry/target`).
- TLS lifecycle: `tls_dirs`, `alloc_tls_slot`, `alloc_thread_tls`, `free_tls_slot`, TLS callbacks in `MODULE_InitDLL`.

**Dependencies**
- Uses NT native APIs heavily (`NtOpenFile`, `NtCreateSection`, `NtMapViewOfSection`, `NtProtectVirtualMemory`, `NtQuerySection`, `NtQueryValueKey`, etc.).
- Relies on PE parsing helpers (`RtlImageNtHeader`, `RtlImageDirectoryEntryToData`, relocation processing).
- Integrates activation context/SxS and API set schema (`find_actctx_dll`, `find_apiset_dll`).
- Uses Wine-specific hooks (`RELAY_*`, `SNOOP_*`, Unix dispatcher functions, wow64/arm64ec conditional paths).

**Integration role**
- Startup orchestration in `loader_init`: initializes PEB loader fields, heap, TLS bitmaps, module tables, global options, locale (`locale_init()`), then loads/attaches `ntdll`, `kernel32`, and dependency graph.
- Serves as implementation backing for public loader APIs (`LdrLoadDll`, `LdrUnloadDll`, `LdrGetProcedureAddress`, `LdrGetDllPath`, `LdrAddRefDll`, notification registration).
- Coordinates process/thread teardown (`LdrShutdownProcess`, `LdrShutdownThread`, `RtlExitUserProcess`).

**Risks**
- High concurrency sensitivity: many routines require `loader_section` lock discipline; incorrect ordering can deadlock or corrupt loader lists.
- Error unwinding is intentionally partial in some import-failure paths (commented FIXME), leaving dangling loaded dependencies.
- RWX stub allocation (`PAGE_EXECUTE_READWRITE`) for unresolved imports may be security-sensitive and can mask missing implementations.
- Refcount semantics are subtle (`LoadCount == -1` pinning, recursive decrement via DDAG traversal); mistakes can leak or unload too early.
- Architecture-specific branches (WoW64, ARM64EC, IL-only PE32 on Win64) increase correctness surface.

**Study notes**
- Best reading order: `loader_init` → `load_dll/find_dll_file` → `build_module/fixup_imports` → `process_attach/process_detach` → public `Ldr*` APIs.
- Track invariants explicitly: list membership, `LDR_*` flags transitions, DDAG dependency insertion/removal, and lock ownership comments.

---

## File: `sources/gaming/wine/dlls/ntdll/locale.c`

**Purpose**
- Implements `ntdll` locale/NLS runtime behavior: codepage initialization, locale mapping, Unicode casing/comparison, encoding conversion, normalization, and IDN/Punycode APIs.

**Important symbols / configuration**
- Global NLS state: `NlsAnsiCodePage`, `NlsMbCodePageTag`, `NlsMbOemCodePageTag`, `nls_info`, cached `locale_table`/`locale_strings`, `norm_tables[]`.
- Initialization entrypoint: `locale_init()` sets system/user LCIDs, selects ANSI/OEM codepages (including manifest `activeCodePage` handling), maps case/codepage sections into PEB/PEB64.
- Locale mapping APIs: `RtlLcidToLocaleName`, `RtlLocaleNameToLcid`, `RtlIsValidLocaleName`, `get_resource_lcids`.
- Conversion APIs: `RtlMultiByteToUnicodeN`, `RtlUnicodeToMultiByteN`, OEM variants, UTF-8-specific `RtlUTF8ToUnicodeN` / `RtlUnicodeToUTF8N`.
- Normalization/IDN: `RtlNormalizeString`, `RtlIsNormalizedString`, `RtlIdnToNameprepUnicode`, `RtlIdnToAscii`, `RtlIdnToUnicode`.

**Dependencies**
- Uses `locale_private.h` helpers for UTF-8 decode/encode, codepage tables, decomposition/composition, locale index lookup.
- Relies on NT NLS section mapping APIs (`NtGetNlsSectionPtr`, `NtInitializeNlsFiles`) and locale/UILanguage queries.
- Reads activation context setting (`activeCodePage`) and optional environment override (`WINEUSERLOCALE`).

**Integration role**
- Called from loader initialization (`loader_init` in `loader.c`) to populate process-wide locale/codepage behavior before broad DLL initialization.
- Supplies fundamental `Rtl*` primitives used broadly by loader/path/hash/string code in `ntdll`.

**Risks**
- Many preferred-UI-language APIs are stub-like/dummy behavior (`FIXME`), so compatibility gaps may remain.
- Correctness depends on mapped NLS data integrity; malformed tables can cause conversion/normalization failures.
- Buffer-length/size contracts are strict and mixed in units (bytes vs `WCHAR` count), easy integration pitfall for callers.
- IDN handling is bounded by fixed local buffers (`normstr`, `res`, `buffer` arrays), returning normalization errors on overflow.

**Study notes**
- For behavior tracing: read `locale_init` first, then `RtlInitNlsTables`, then conversion APIs.
- For Unicode correctness: focus on normalization + IDN path (`load_norm_table` usage, `RtlIdnTo*`, `RtlNormalizeString`).

---

## File: `sources/gaming/wine/dlls/ntdll/locale_private.h`

**Purpose**
- Internal NLS/locale support header providing data structure definitions and inline algorithms used by `locale.c`.

**Important symbols / configuration**
- File format/schema defs: `enum nls_section_type`, `struct norm_table`, `struct locale_nls_header`.
- Core helpers:
- UTF handling: `get_utf16`, `put_utf16`, `decode_utf8_char`.
- Codepage table parsing/conversion: `init_codepage_table`, `cp_mbstowcs*`, `cp_wcstombs*`, `utf8_mbstowcs*`, `utf8_wcstombs*`.
- Locale lookup: `compare_locale_names`, `find_lcname_entry`, `find_lcid_entry`, `get_locale_data`.
- Normalization internals: decomposition/composition (`get_decomposition`, `decompose_string`, `compose_string`, Hangul helpers), canonical ordering, character property/class access.
- Constants for Hangul composition/decomposition ranges.

**Dependencies**
- Consumed by `locale.c`; depends on Windows/Wine NLS structs (`NLS_LOCALE_*`, `CPTABLEINFO`) from included headers.
- Assumes normalization and locale data memory layouts from mapped NLS files.

**Integration role**
- Encapsulates performance-critical logic as `static inline` functions so `locale.c` can expose API behavior with low call overhead.
- Provides the low-level machinery behind almost all locale conversion, case mapping, and normalization APIs.

**Risks**
- Tight coupling to binary data layout offsets; any schema drift in NLS blobs can break parsing silently.
- Inline routines can be hard to debug and audit for edge cases (surrogates, invalid UTF-8, DBCS partial output).
- Canonical ordering/composition logic is complex and sensitive to off-by-one and buffer-size handling.

**Study notes**
- Treat this file as the algorithmic core: read in layers (`UTF helpers` → `codepage conversion` → `locale lookup` → `normalization`).
- Verify byte/character unit usage in each helper when correlating with caller-facing API contracts.

