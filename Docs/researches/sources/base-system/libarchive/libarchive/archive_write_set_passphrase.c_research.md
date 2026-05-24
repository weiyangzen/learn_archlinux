# Research: sources/base-system/libarchive/libarchive/archive_write_set_passphrase.c

Source group: `group-003640-38e2b9d02d79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_write_set_format_xar.c`
- Purpose: Implements the XAR writer backend (`archive_write_set_format_xar`) including entry staging, TOC XML generation, checksums, compression, and final archive layout.
- Important symbols/configuration: `struct xar`, `struct file`, `struct heap_data`, `xar_options()`, `xar_write_header/data/finish_entry/close/free`, option keys (`checksum`, `compression`, `compression-level`, `toc-checksum`, `threads`), header constants (`HEADER_MAGIC`, etc.).
- Dependencies: build-time gates on XML writer (`libxml2` or `xmllite`), `zlib` mandatory for TOC gzip, MD5/SHA1 digest support, optional `bzlib`/`lzma`; heavy use of libarchive internals (`archive_entry_*`, rb tree, string conversion, temp file helpers).
- Integration role: Format module plugged into `archive_write` vtable; stores file/xattr payloads in a temp file, then emits final stream as `header + compressed TOC + TOC checksum + heap payloads`.
- Risks: complex path normalization and duplicate-entry resolution in `file_tree`; hardlink reconstruction depends on pathname matching/order; symlink link-type always marked `"broken"` by design; many partial-feature gaps vs xar utility (no ACL/subdocuments).
- Study notes: Read together with `archive_write_set_options.c` and `archive_write_set_options.3` for option dispatch; inspect `make_toc()` and `xar_close()` first to understand on-disk ordering.

### `sources/base-system/libarchive/libarchive/archive_write_set_format_zip.c`
- Purpose: Implements ZIP writer with per-entry streaming compression, optional encryption, central-directory buffering, Zip64 handling, and final EOCD records.
- Important symbols/configuration: `struct zip`, `enum compression`, `enum encryption`, flags (`ZIP_ENTRY_FLAG_*`, `ZIP_FLAG_*`), option parser `archive_write_zip_options()`, entry lifecycle (`archive_write_zip_header/data/finish_entry/close/free`).
- Dependencies: optional compressors (`zlib`, `bz2`, `lzma/xz`, `zstd`), crypto primitives (`archive_cryptor_private.h`, PBKDF2, AES-CTR, HMAC-SHA1), charset conversion APIs, CRC32 implementation fallback.
- Integration role: Registered format backend (`archive_write_set_format_zip`); writes local headers + streamed data immediately, accumulates central directory in memory segments (`cd_segment`), flushes all metadata at close.
- Risks: memory growth proportional to central directory size; encryption modes have different CRC semantics (AE-2 sets CRC to 0) and compatibility constraints; Zip64 avoidance mode rejects large/unknown-size scenarios; many code paths are compile-time conditional and easy to miss in testing.
- Study notes: Follow one entry through `header -> data -> finish_entry` to see how descriptor/CRC/Zip64 fixups happen; compare docs for option semantics and defaults.

### `sources/base-system/libarchive/libarchive/archive_write_set_options.3`
- Purpose: Public man page for write-option APIs and supported filter/format option names.
- Important symbols/configuration: documents `archive_write_set_filter_option`, `archive_write_set_format_option`, `archive_write_set_option`, `archive_write_set_options`; describes option grammar (`module:option=value`, `!option`, etc.).
- Dependencies: documentation for many writer/filter modules; reflects behavior implemented in option dispatch core and individual backends.
- Integration role: User-facing contract for option keys/values, return-value semantics, and examples.
- Risks: drift from code is possible; in provided text, XAR docs use `compression_level` while code expects `compression-level`, and XAR `threads` support appears in code but not in this manpage section.
- Study notes: treat as normative intent, then verify per-backend parsers (`archive_write_set_format_*.c`) for exact accepted keys.

### `sources/base-system/libarchive/libarchive/archive_write_set_options.c`
- Purpose: Write-side option dispatcher glue around generic option parsing helpers.
- Important symbols/configuration: wrappers calling `_archive_set_option[s]`; internal handlers `archive_set_format_option`, `archive_set_filter_option`, `archive_set_option`.
- Dependencies: `archive_write_private.h`, `archive_options_private.h`; relies on write object fields (`format_name`, `format_options`, filter chain).
- Integration role: Bridges API calls to active format module and all active filters; mediates module matching and return-value aggregation.
- Risks: special sentinel return (`ARCHIVE_WARN - 1`) is subtle and required for correct “module not found/not matched” behavior; mistakes here affect all write option APIs.
- Study notes: read with `_archive_set_option`, `_archive_set_options`, `_archive_set_either_option` implementation (in shared options code) to understand return precedence.

### `sources/base-system/libarchive/libarchive/archive_write_set_passphrase.3`
- Purpose: Public man page for setting passphrases/callbacks used by encrypted writers.
- Important symbols/configuration: `archive_write_set_passphrase`, `archive_write_set_passphrase_callback`.
- Dependencies: encryption-capable formats (notably ZIP here) invoke passphrase retrieval during write.
- Integration role: defines app-facing mechanism to provide static or deferred passphrase.
- Risks: minimal detail on callback lifecycle/error behavior; applications may assume repeated callback attempts when implementation is one-shot.
- Study notes: pair with `archive_write_set_passphrase.c` and ZIP encryption init paths.

### `sources/base-system/libarchive/libarchive/archive_write_set_passphrase.c`
- Purpose: Implements passphrase storage and callback retrieval for write context.
- Important symbols/configuration: `set_passphrase()`, `archive_write_set_passphrase()`, `archive_write_set_passphrase_callback()`, internal `__archive_write_get_passphrase()`.
- Dependencies: `archive_write_private.h`; used by encryption initializers (e.g., ZIP).
- Integration role: central passphrase source for all write formats needing encryption credentials.
- Risks: callback is cleared after first invocation regardless of whether `set_passphrase` succeeds; empty/null callback result can permanently leave no passphrase unless caller reset callback.
- Study notes: good place to audit secure memory handling (passphrase lifetime, overwrite-on-free policy is not visible here).

### `sources/base-system/libarchive/libarchive/archive_xxhash.h`
- Purpose: Internal abstraction for xxHash32 function pointers.
- Important symbols/configuration: `struct archive_xxhash` with `XXH32`, init/update/digest callbacks; exported `__archive_xxhash`.
- Dependencies: internal build only (`__LIBARCHIVE_BUILD` guard); concrete implementation provided elsewhere.
- Integration role: decouples libarchive call sites from specific xxhash linkage details.
- Risks: function-pointer table requires complete initialization; misuse can crash at runtime.
- Study notes: locate definition of `__archive_xxhash` to see backend selection/fallback strategy.

### `sources/base-system/libarchive/libarchive/config_freebsd.h`
- Purpose: FreeBSD-specific compile-time feature/config header for libarchive build.
- Important symbols/configuration: massive `HAVE_*`, `ARCHIVE_*` feature macros; conditional crypto backend selection via `WITH_OPENSSL`; FreeBSD-version-gated features (`HAVE_LZMA_STREAM_ENCODER_MT`, ACL variants, futimens, etc.).
- Dependencies: OS version (`__FreeBSD_version`), build flags (`WITH_OPENSSL`).
- Integration role: drives conditional compilation across the codebase, including compression/encryption/path behavior.
- Risks: macro drift vs actual system libraries can produce compile/runtime mismatches; duplicated defines (e.g., `HAVE_SYS_TIME_H` appears twice) can hide maintenance issues.
- Study notes: essential for understanding why certain code paths in XAR/ZIP/filter code are included on FreeBSD targets.

### `sources/base-system/libarchive/libarchive/cpio.5`
- Purpose: Format-spec man page describing multiple cpio variants (PWB binary, new binary, odc, newc, CRC, etc.).
- Important symbols/configuration: header layouts, field semantics, padding rules, limits, hardlink conventions, historical/compatibility notes.
- Dependencies: references POSIX/SUS history and implementation behavior expectations for readers/writers.
- Integration role: documentation baseline for cpio format support/testing.
- Risks: explicitly marked unknown/history TODOs and “XXX” sections indicate incomplete documentation; not all platform/vendor extensions fully specified.
- Study notes: useful for crafting edge-case test archives (endianness, size limits, hardlink handling, checksum semantics).

### `sources/base-system/libarchive/libarchive/filter_fork.h`
- Purpose: Internal interface for spawning external filter/helper processes.
- Important symbols/configuration: `__archive_create_child(...)`, `__archive_check_child(...)`; platform-specific child handle type (`pid_t` vs `HANDLE`).
- Dependencies: internal build guard; implemented by POSIX and Windows source variants.
- Integration role: shared contract used by modules that pipe data through child processes.
- Risks: API exposes raw fds/handles; callers must manage lifecycle correctly to avoid leaks/deadlocks.
- Study notes: compare both platform implementations to understand behavior differences.

### `sources/base-system/libarchive/libarchive/filter_fork_posix.c`
- Purpose: POSIX implementation of child process creation with stdin/stdout pipes and readiness wait helper.
- Important symbols/configuration: `__archive_create_child`, `__archive_check_child`; dual path using `posix_spawnp` or `fork/vfork+execvp`; nonblocking pipe setup with `fcntl`.
- Dependencies: compile-time availability of `pipe`, `fcntl`, spawn/fork primitives, poll/select; command parsing via `archive_cmdline_private`.
- Integration role: enables streaming through external commands in Unix-like environments.
- Risks: complexity around fd hygiene/close-on-exec; conditional `HAVE_POSIX_SPAWNP` undef logic is subtle; fallback `sleep(1)` in absence of poll/select is coarse.
- Study notes: inspect error-unwind labels (`stdout_opened`, `stdin_opened`, etc.) to verify resource cleanup correctness.

### `sources/base-system/libarchive/libarchive/filter_fork_windows.c`
- Purpose: Windows implementation of child process creation and pipe wiring.
- Important symbols/configuration: `__archive_create_child`, delayed `WaitForInputIdle` resolution (`la_GetFunctionUser32`), command-line assembly, `CreateProcessA`, `_open_osfhandle`.
- Dependencies: Win32 process/pipe APIs, `archive_cmdline_private`, desktop partition availability.
- Integration role: mirrors POSIX child-filter capability for native Windows builds.
- Risks: command-line quoting is manual and potentially fragile; process-handle management and inherited handle setup are error-prone; non-desktop Windows path returns `ARCHIVE_FAILED`.
- Study notes: compare with POSIX implementation for behavior parity; audit quoting/escaping for arguments with spaces/special chars.

