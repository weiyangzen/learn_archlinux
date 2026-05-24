# Research: sources/base-system/kmod/libkmod/libkmod-internal-file.h

Source group: `group-003478-c25042b9cf47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/kmod/libkmod/COPYING`
- **Purpose:** Full text of GNU LGPL v2.1 license governing this library’s redistribution/modification/use terms.
- **Important symbols/configuration:** N/A (legal text), but key legal mechanisms are Sections 2/4/6 (modified library distribution, object code/source obligations, linking exception terms).
- **Dependencies:** Legal dependency for downstream packaging/compliance workflows.
- **Integration role:** Defines how `libkmod` can be linked (including by non-free software) and what obligations apply to distributors.
- **Risks:** Compliance risk if binaries are shipped without required notices/source/relinkability terms.
- **Study notes:** Track how project headers use `LGPL-2.1-or-later`; confirm packaging includes license copy and corresponding source offer where needed.

## FILE: `sources/base-system/kmod/libkmod/README.md`
- **Purpose:** High-level API usage guide for creating context, constructing module objects, and alias lookup.
- **Important symbols/configuration:** `kmod_new()`, `kmod_unref()`, `kmod_module_new_from_path()`, `kmod_module_new_from_name()`, `kmod_module_new_from_lookup()`.
- **Dependencies:** Depends on public `libkmod` API and caller-managed locking discipline.
- **Integration role:** Entry documentation for embedding libkmod in tools that manage kernel modules.
- **Risks:** Explicitly states library is not thread-safe; misuse in multithreaded callers can corrupt state.
- **Study notes:** Cross-check examples with actual API behaviors in `libkmod.c`/`libkmod-module.c` (lazy loading, ownership, refcounting).

## FILE: `sources/base-system/kmod/libkmod/libkmod-builtin.c`
- **Purpose:** Reads built-in module metadata from `modules.builtin.modinfo` and returns modinfo strings for a module.
- **Important symbols/configuration:** `kmod_builtin_get_modinfo()`, `kmod_builtin_info_init/release()`, `get_strings()`, `strbuf_to_vector()`, constant `MODULES_BUILTIN_MODINFO`.
- **Dependencies:** `kmod_get_dirname()`, `shared/strbuf`, overflow helpers (`uaddsz_overflow`, `umulsz_overflow`), libc I/O (`getdelim` with `'\0'` delimiter).
- **Integration role:** Used by module info queries for built-in modules (no ELF file to parse).
- **Risks:** Assumes sorted/prefixed NUL-separated records; malformed file yields `-EINVAL`. Large counts guarded, but repeated scans are linear and reopen file per call.
- **Study notes:** Returned `char **` is single-allocation vector+payload; caller frees once.

## FILE: `sources/base-system/kmod/libkmod/libkmod-config.c`
- **Purpose:** Parses modprobe-style config files and kernel cmdline into in-memory config lists (aliases, options, blacklist, install/remove commands, softdeps, weakdeps).
- **Important symbols/configuration:** `kmod_config_new/free()`, parsing in `kmod_config_parse()`, cmdline parsing in `kmod_config_parse_kcmdline()`, iterator API `kmod_config_iter_*`.
- **Dependencies:** `kmod_list` primitives, `shared/util` helpers (`underscores`, overflow checks, `freadline_wrapped`, `read_str_safe`), filesystem scans (`opendir`, `fstatat`), `/proc/cmdline`.
- **Integration role:** Core policy/config source consumed by lookup/probe logic in `libkmod.c` and `libkmod-module.c`.
- **Risks:** Parser is permissive and line-oriented; malformed lines are ignored (can hide misconfiguration). Complex quote handling in cmdline parser is subtle and easy to regress.
- **Study notes:** Softdep/weakdep storage is compact contiguous allocation; stringification (`softdep_to_char`, `weakdep_to_char`) allocates transient buffers consumed by iterator.

## FILE: `sources/base-system/kmod/libkmod/libkmod-elf.c`
- **Purpose:** ELF parser/manipulator for module metadata: modinfo, versions, exported symbols, dependency symbols, and stripping version/vermagic for forced insertion.
- **Important symbols/configuration:** `kmod_elf_new/unref()`, `kmod_elf_get_modinfo_strings()`, `kmod_elf_get_modversions()`, `kmod_elf_get_symbols()`, `kmod_elf_get_dependency_symbols()`, `kmod_elf_strip()`.
- **Dependencies:** ELF headers/types, endian conversion, strict bounds checking (`elf_range_valid`), shared overflow helpers, module insertion flags (`KMOD_INSERT_FORCE_*`).
- **Integration role:** Backend for `kmod_module_get_info/versions/symbols` and fallback `init_module` path when kernel-side features/compression mismatch.
- **Risks:** Complex binary parsing path; correctness depends on robust bounds and format assumptions. Fallback behaviors (`.symtab` vs `__ksymtab_strings`) may alter symbol coverage semantics.
- **Study notes:** Good defensive structure: validates section tables/string table termination, architecture width/endianness, and avoids integer overflow.

## FILE: `sources/base-system/kmod/libkmod/libkmod-file-xz.c`
- **Purpose:** Decompresses xz-compressed module files into memory.
- **Important symbols/configuration:** `kmod_file_load_xz()`, `xz_uncompress()`, optional runtime resolver `dlopen_lzma()` via `ENABLE_XZ_DLOPEN`.
- **Dependencies:** liblzma API (direct or dlsym), `shared/elf-note` for runtime dependency notes, file descriptor reads.
- **Integration role:** Plug-in loader used by generic file abstraction (`libkmod-file.c`) when xz magic is detected.
- **Risks:** Entire decompressed output is buffered in RAM via repeated `realloc`; large inputs can be memory-heavy.
- **Study notes:** Maps lzma error codes to log messages; returns negative errno-like failures.

## FILE: `sources/base-system/kmod/libkmod/libkmod-file-zlib.c`
- **Purpose:** Decompresses gzip/zlib-compressed modules with `gzread`.
- **Important symbols/configuration:** `kmod_file_load_zlib()`, `READ_STEP` growth chunk (4 MiB), optional `dlopen_zlib()` (`ENABLE_ZLIB_DLOPEN`).
- **Dependencies:** zlib (`gzdopen`, `gzread`, `gzerror`), fd duplication (`F_DUPFD_CLOEXEC`).
- **Integration role:** Compression backend selected by magic detection in `libkmod-file.c`.
- **Risks:** Incremental `realloc` growth can fragment memory; error mapping depends on zlib error codes and possibly unset `errno`.
- **Study notes:** Owns duplicated fd through `gzdopen`; normal cleanup consistently closes stream.

## FILE: `sources/base-system/kmod/libkmod/libkmod-file-zstd.c`
- **Purpose:** Decompresses zstd-compressed modules.
- **Important symbols/configuration:** `kmod_file_load_zstd()`, optional `dlopen_zstd()` (`ENABLE_ZSTD_DLOPEN`), frame-size based allocation.
- **Dependencies:** zstd API (`ZSTD_getFrameContentSize`, `ZSTD_decompress`), `mmap` for source input.
- **Integration role:** Compression backend for zstd modules in generic file loader.
- **Risks:** Requires trustworthy frame content size; rejects unknown/error content-size frames, which may limit support for some stream forms.
- **Study notes:** Uses mmap+single-shot decompress rather than streaming; simpler path but all data resident in memory.

## FILE: `sources/base-system/kmod/libkmod/libkmod-file.c`
- **Purpose:** Unified module file abstraction: open file, detect compression, lazy-load/decompress contents, expose fd/compression/type, cleanup.
- **Important symbols/configuration:** `kmod_file_open()`, `kmod_file_get_contents()`, `kmod_file_unref()`, magic tables for zstd/xz/zlib.
- **Dependencies:** Compression-specific loaders (`kmod_file_load_*`), `mmap` for uncompressed files, safe read helpers.
- **Integration role:** Feeds module insertion and ELF parsing with byte content independent of on-disk compression.
- **Risks:** Requires seekable fd; non-seekable sources fail early. Magic sniff reads fixed bytes and assumes successful full pread.
- **Study notes:** Lazy loading defers decompression cost until content access.

## FILE: `sources/base-system/kmod/libkmod/libkmod-index.c`
- **Purpose:** Implements binary index format reader/searcher/dumper for module metadata (deps, aliases, symbols, builtins), with both stdio and mmap variants.
- **Important symbols/configuration:** format constants `INDEX_MAGIC`, `INDEX_VERSION_*`; search APIs `index_search`, `index_searchwild`, `index_mm_search`, `index_mm_searchwild`.
- **Dependencies:** endian conversion, fnmatch wildcard matching, `strbuf`, file I/O/mmap.
- **Integration role:** Performance-critical lookup engine used by `libkmod.c` alias/dep/builtin resolution.
- **Risks:** Binary format parsing must match producer exactly; malformed indexes can fail lookups. Wildcard traversal can be expensive with large pattern spaces.
- **Study notes:** Patricia-trie-like compressed nodes; values sorted by priority. `index_mm_*` avoids per-lookup allocation of tree nodes.

## FILE: `sources/base-system/kmod/libkmod/libkmod-index.h`
- **Purpose:** Public/internal header for index query APIs and `index_value` list structure.
- **Important symbols/configuration:** `struct index_value`, `index_file_*`, `index_mm_*`, `index_values_free()`.
- **Dependencies:** `kmod_ctx` forward declaration for mmap-open logging/context.
- **Integration role:** Contract consumed mainly by `libkmod.c`.
- **Risks:** API returns heap allocations (`char*`, linked lists) requiring strict caller frees.
- **Study notes:** Two backends expose parallel function sets (FILE-based vs mmap-based).

## FILE: `sources/base-system/kmod/libkmod/libkmod-internal-file.h`
- **Purpose:** Internal file abstraction definition and compile-time feature-gated decompression loader declarations.
- **Important symbols/configuration:** `struct kmod_file`, `ENABLE_XZ/ENABLE_ZLIB/ENABLE_ZSTD` stubs returning `-ENOSYS`.
- **Dependencies:** `libkmod-internal.h` for enums/macros.
- **Integration role:** Shared glue between generic file loader and compression-specific implementations.
- **Risks:** Build-time feature mismatch can silently disable formats (runtime shows `-ENOSYS` path).
- **Study notes:** Central place to inspect ownership fields (`fd`, `memory`, `load` callback).

## FILE: `sources/base-system/kmod/libkmod/libkmod-internal.h`
- **Purpose:** Core internal declarations/macros: logging, list API, config structures, cross-module function prototypes, compression enum.
- **Important symbols/configuration:** logging macros (`DBG/ERR/...`), `KMOD_EXPORT`, `KCMD_LINE_SIZE`, `struct kmod_config`, `struct kmod_modversion`.
- **Dependencies:** shared macro/missing headers, syslog priorities, compiler attributes.
- **Integration role:** Internal ABI spine connecting all `.c` units.
- **Risks:** Changes here ripple broadly; attribute/signature mismatches can introduce subtle UB or linkage issues.
- **Study notes:** Good map for codebase navigation; follow prototype groups by source file comments.

## FILE: `sources/base-system/kmod/libkmod/libkmod-list.c`
- **Purpose:** Doubly-linked circular list implementation used throughout libkmod.
- **Important symbols/configuration:** `kmod_list_append/prepend/remove/...`, iter helpers `kmod_list_prev/next/last`.
- **Dependencies:** `container_of` and list node layout from internal headers.
- **Integration role:** Fundamental container for modules, config entries, iterator outputs.
- **Risks:** Manual memory management; caller must free payloads separately. Pointer stability depends on circular-head semantics.
- **Study notes:** `kmod_list_prepend()` differs from append by returning new head; many call sites rely on that.

## FILE: `sources/base-system/kmod/libkmod/libkmod-module.c`
- **Purpose:** Main module object lifecycle and operations: creation/lookup, dependency expansion, filtering, probing/insertion/removal, sysfs/proc inspection, ELF-derived metadata exposure.
- **Important symbols/configuration:** `kmod_module_new_from_*`, `kmod_module_probe_insert_module()`, `kmod_module_get_*` accessors, softdep/weakdep resolution, install/remove command execution.
- **Dependencies:** `libkmod.c` lookups, config lists, file/ELF/signature layers, kernel syscalls (`init_module`, `finit_module`, `delete_module`), `/sys` and `/proc`.
- **Integration role:** Operational center used by higher-level tools (`modprobe`-style behavior) with policy from config and index lookups.
- **Risks:** Executes shell commands from config (`system()`), so config trust boundary is critical. Complex probe ordering/visited state can regress dependency handling if modified.
- **Study notes:** Many lazy-init fields (`dep/options/commands/file/elf`) and refcounted shared pool; study ownership transitions carefully before edits.

## FILE: `sources/base-system/kmod/libkmod/libkmod-signature.c`
- **Purpose:** Extracts appended kernel module signature metadata, with optional deep PKCS#7 parsing via OpenSSL.
- **Important symbols/configuration:** `kmod_module_signature_info()`, `SIG_MAGIC`, `struct module_signature`, `fill_default()`, `fill_pkcs7()`, optional `ENABLE_OPENSSL_DLOPEN`.
- **Dependencies:** module bytes from `kmod_file_get_contents`, endian helpers, optional libcrypto symbols.
- **Integration role:** Augments module info output with signer/key/hash/signature fields.
- **Risks:** Parsing tail-embedded structures requires strict bounds checks (present and implemented). OpenSSL dynamic loading failure degrades PKCS#7 detail extraction.
- **Study notes:** Without OpenSSL, PKCS#7 path returns reduced info (`hash_algo="unknown"`), still preserving coarse signature presence.

## FILE: `sources/base-system/kmod/libkmod/libkmod.c`
- **Purpose:** Library context management and global orchestration: config loading, index loading/validation, alias resolution pipelines, module object pool, logging.
- **Important symbols/configuration:** `kmod_new/ref/unref()`, `kmod_load_resources()`, `kmod_validate_resources()`, lookup functions (`kmod_lookup_alias_from_*`), default config paths.
- **Dependencies:** hash table, config parser, index backends, uname/sysfs for kernel release/compression.
- **Integration role:** Entry point and service locator for all libkmod subsystems; controls lifecycle and caches.
- **Risks:** Cache invalidation relies on mtime stamp comparisons; stale resources possible if filesystem timestamp behavior is unusual. Optional indexes (builtin alias) handled specially.
- **Study notes:** Alias lookup order is intentional and affects behavior; module pooling deduplicates objects by key and impacts refcount/identity semantics.

