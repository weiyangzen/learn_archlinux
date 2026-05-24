# Research: sources/base-system/libarchive/libarchive/archive_write_set_format_filter_by_ext.c

Source group: `group-003637-f1601d95283e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/archive_write_open_filename.c`
- Purpose: Opens archive output to a filesystem path (narrow/wide char), then wires open/write/close/free callbacks into `archive_write_open2`.
- Important symbols/configuration: `struct write_file_data`; `archive_write_open_filename[_w]`; `open_filename`; `file_open/write/close/free`; flags `O_WRONLY|O_CREAT|O_TRUNC|O_BINARY|O_CLOEXEC`; default `bytes_in_last_block` policy from `fstat`.
- Dependencies: `archive_mstring` conversion helpers, platform path helpers (`__la_win_permissive_name_w`, `_wopen`), low-level `open/write/close/fstat`, `archive_write_set_skip_file`.
- Integration role: Standard disk-output backend for writer pipeline; also protects against archiving the output file itself for regular files.
- Risks: Charset conversion failures; platform path edge cases; partial-write handling relies on upper layers repeatedly calling writer (single call may return short write).
- Study notes: Good lifecycle example of client_data ownership (`calloc` in open setup, cleanup in `file_free`).

## `sources/base-system/libarchive/libarchive/archive_write_open_memory.c`
- Purpose: Opens archive output to a caller-provided memory buffer.
- Important symbols/configuration: `struct write_memory_data`; `archive_write_open_memory`; `memory_write_open/write/free`; tracks `used` and optional live `client_size`.
- Dependencies: `archive_write_open2`, `memcpy`, `archive_write_set_bytes_in_last_block`.
- Integration role: In-memory sink for embedding/lib use-cases where caller manages storage.
- Risks: Hard failure (`ARCHIVE_FATAL`) on buffer exhaustion; no auto-growth behavior.
- Study notes: Explicitly disables end padding by default unless caller already set it.

## `sources/base-system/libarchive/libarchive/archive_write_private.h`
- Purpose: Internal write-side ABI for libarchive’s formatter/filter pipeline.
- Important symbols/configuration: `struct archive_write_filter`; `struct archive_write`; filter states (`NEW/OPEN/CLOSED/FATAL`); function pointers for format and filter stages; passphrase callbacks.
- Dependencies: core private headers (`archive_private.h`, `archive_string.h`) and write helper APIs (`__archive_write_output`, `__archive_write_filter`, etc.).
- Integration role: Central contract used by all `archive_write_set_format_*` and filter implementations.
- Risks: Heavy reliance on function-pointer correctness and state transitions; misuse can produce subtle lifecycle bugs.
- Study notes: Key file for understanding how format modules plug into shared writer core.

## `sources/base-system/libarchive/libarchive/archive_write_set_format.c`
- Purpose: Dispatches `archive_write_set_format(a, code)` to concrete format setters.
- Important symbols/configuration: static `codes[]` mapping `ARCHIVE_FORMAT_*` to setter functions; `__archive_write_entry_filetype_unsupported`.
- Dependencies: `archive_write_set_format_private.h`, `archive_entry_*` APIs for error messaging.
- Integration role: Numeric-format selection entry point used by public API.
- Risks: Missing mapping returns fatal `"No such format"`; unsupported filetype helper depends on callers invoking it consistently.
- Study notes: `ARCHIVE_FORMAT_TAR` maps to pax-restricted (important default behavior).

## `sources/base-system/libarchive/libarchive/archive_write_set_format_7zip.c`
- Purpose: Full 7z writer implementation, including metadata modeling, compression backends, temp-file staging, and final header construction.
- Important symbols/configuration: `struct _7zip`, `struct file`, `struct la_zstream`; options handler `_7z_options` (`compression`, `compression-level`, `threads`); codecs `_7Z_COPY/DEFLATE/BZIP2/LZMA1/LZMA2/PPMD/ZSTD`; header builders `make_header`, `make_streamsInfo`, `enc_uint64`.
- Dependencies: optional libs (`zlib`, `bz2`, `lzma`, `zstd`), `archive_rb` tree, CRC32 helpers, time conversion (`unix_to_ntfs`), temp file helpers.
- Integration role: Registers format callbacks (`header/data/finish/close/free`) and uses libarchive write core to emit final stream.
- Risks: High complexity and many conditional paths; compressor capability differs by build flags; compression-level semantics differ for zstd vs others; temp-file I/O failures are fatal; subtle metadata ordering/size accounting bugs are possible in large archives.
- Study notes: Read in lifecycle order: `archive_write_set_format_7zip` → `_7z_write_header/_7z_write_data/_7z_finish_entry` → `_7z_close`; codec abstraction via `la_zstream` is reusable pattern.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_ar.c`
- Purpose: Writes BSD and GNU/SVR4 `ar` archives.
- Important symbols/configuration: `struct ar_w`; fixed-width header offsets (`AR_*`); dual format entry points (`archive_write_set_format_ar_bsd`, `_svr4`); GNU string table handling (`"//"` + offsets), BSD `#1/<len>` long-name style.
- Dependencies: `archive_entry` metadata APIs, shared write helpers.
- Integration role: Format module behind `ar*` selectors from name/code dispatchers.
- Risks: Requires correct preexisting GNU strtab for long names; rejects non-regular non-pseudo members; numeric field overflow leads warnings/failures.
- Study notes: Good reference for legacy format quirks and explicit padding-to-even-byte behavior.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_by_name.c`
- Purpose: Dispatches format selection by string name.
- Important symbols/configuration: static `names[]` alias table (`tar` variants, `cpio` variants, `zip`, `7zip`, etc.); `archive_write_set_format_by_name`.
- Dependencies: `strcmp`, setter functions declared in public/private headers.
- Integration role: User-facing convenience selector for CLI-like workflows.
- Risks: Exact-case, exact-token matching only; unknown names force fatal state.
- Study notes: Alias coverage is broad (`paxr/rpax`, `v7/v7tar`, etc.), worth checking before adding new names.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_cpio.c`
- Purpose: Defines default `cpio` output choice.
- Important symbols/configuration: `archive_write_set_format_cpio` delegates to `archive_write_set_format_cpio_odc`.
- Dependencies: ODC setter.
- Integration role: Stable alias ensuring `cpio` means POSIX ODC in this codebase.
- Risks: Behavior depends entirely on ODC implementation changes.
- Study notes: Minimal shim; useful for tracing default format behavior.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_cpio_binary.c`
- Purpose: Writes binary cpio variants (PWB and 7th Edition).
- Important symbols/configuration: packed `struct cpio_binary_header`; endianness helpers `la_swap16/32`; inode synthesis map for hardlink consistency; `hdrcharset` option.
- Dependencies: locale conversion (`archive_entry_*_l`), shared write helpers, Windows path normalization helper.
- Integration role: Format backend for `archive_write_set_format_cpio_pwb/bin`.
- Risks: Strict representability limits (size, inode space, unsupported file types/symlinks in PWB); O(n) hardlink inode map lookup; truncation/overflow warning paths.
- Study notes: Strong example of legacy-format constraints and synthetic inode mapping strategy.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_cpio_newc.c`
- Purpose: Writes SVR4 `newc` (nocrc) cpio format.
- Important symbols/configuration: fixed ASCII-hex header fields (`c_*_offset/size`); `PAD4` alignment; `format_hex`; `hdrcharset` option.
- Dependencies: string conversion, shared output helpers, Windows path normalization.
- Integration role: Main modern cpio variant backend (`ARCHIVE_FORMAT_CPIO_SVR4_NOCRC`).
- Risks: 32-bit-ish field constraints can trigger overflow/fail; manual padding logic must stay consistent with data length.
- Study notes: Clear contrast with binary/odc variants: hex fields + 4-byte alignment + explicit trailer write.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_cpio_odc.c`
- Purpose: Writes POSIX ODC cpio format.
- Important symbols/configuration: octal field layout (`c_*` offsets); inode synthesis map (hardlink-safe); `format_octal`; `hdrcharset` option.
- Dependencies: locale conversion, shared write helpers, Windows path normalization.
- Integration role: Default cpio implementation used by `archive_write_set_format_cpio`.
- Risks: Tight octal field limits (inode/file size overflow risk); O(n) inode map lookup for many hardlinks.
- Study notes: Similar control flow to binary/newc with different numeric encoding and field widths.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_filter_by_ext.c`
- Purpose: Chooses both archive format and compression filter from filename suffix.
- Important symbols/configuration: `names[]` suffix table (`.tar.gz`, `.tgz`, `.zip`, etc.); `cmpsuff`; `archive_write_set_format_filter_by_ext[_def]`.
- Dependencies: format setters + filter adders (`archive_write_add_filter_*`).
- Integration role: Convenience API for extension-driven auto-configuration.
- Risks: Simple suffix matching (case-sensitive, no MIME/content sniffing); ambiguous names resolved by table order.
- Study notes: Platform-specific `.a/.ar` mapping (BSD vs GNU ar) is compile-time conditional.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_gnutar.c`
- Purpose: Writes GNU tar archives, including GNU longname/longlink extension headers.
- Important symbols/configuration: `struct gnutar`; fixed header template; long path/link handling via temporary `L`/`K` entries (`././@LongName`, `././@LongLink`); number formatting (`format_octal`, `format_256`, `format_number`); `hdrcharset` option.
- Dependencies: `archive_entry_locale` conversions, shared write helpers, Windows path normalization.
- Integration role: Tar-format backend selected by `archive_write_set_format_gnutar`.
- Risks: Truncation/overflow for some fields if formatting limits exceeded; charset conversion warnings can degrade metadata fidelity; unsupported filetypes fail.
- Study notes: Good reference for GNU tar extension mechanics and checksum construction over the 512-byte header block.

