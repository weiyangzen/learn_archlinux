# Research: sources/base-system/libarchive/libarchive/archive_write_set_format_private.h

Source group: `group-003639-944bfdb50bca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_mtree.c`

- **Purpose:** Implements libarchive’s mtree writer (normal and classic modes), including entry collection, pathname normalization, tree building, `/set` global attribute optimization, and optional checksums/digests for regular files.
- **Important symbols/configuration:**
  - `struct mtree_writer`, `struct mtree_entry`, `dir_info`, `reg_info` are the core state.
  - Keyword bitmask flags `F_*` control emitted mtree keys (`F_UID`, `F_MODE`, `F_SHA256`, etc.); `DEFAULT_KEYS` defines defaults.
  - `dironly`, `indent`, `classic`, `output_global_set` options materially change output shape.
  - `SET_KEYS` plus `attr_counter_set_*()` pick most frequent uid/gid/mode/flags for `/set`.
- **Dependencies:** Uses libarchive internals heavily: `archive_entry_*`, `archive_string`, red-black tree APIs (`archive_rb.h`), write plumbing (`__archive_write_output`), and digest backends guarded by `ARCHIVE_HAS_*`.
- **Integration role:** This is a full format backend wired through `archive_write_set_format_mtree*()` by assigning `format_write_header/data/finish_entry/close/free/options` callbacks on `archive_write`.
- **Risks / sharp edges:**
  - Path canonicalization and virtual-directory synthesis logic is complex and mutation-heavy; easy place for edge-case regressions (`./`, `..`, repeated slashes, Windows separators).
  - Duplicate-entry reconciliation is subtle; filetype mismatch check in `mtree_entry_exchange_same_entry()` relies on `mode & AE_IFMT` even though `mode` is stored as perms (`& 07777`), which is suspicious.
  - Global `/set` state transitions and `/unset` behavior can produce hard-to-debug output diffs.
  - Digest behavior intentionally preserves caller-provided digests unless body bytes are seen; correctness depends on `sum_update()` clearing `mset_digest` bits.
- **Study notes:** Start with lifecycle (`archive_write_mtree_header` → `archive_write_mtree_data` → `archive_write_mtree_finish_entry` → `archive_write_mtree_close`), then read tree insertion (`mtree_entry_tree_add`) and emit traversal (`write_mtree_entry_tree`) together.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_pax.c`

- **Purpose:** Implements POSIX pax tar writer (full and restricted variants), including ustar-header generation plus optional pax extended headers for overflow/non-ASCII metadata, ACLs, xattrs, sparse files, and timestamps.
- **Important symbols/configuration:**
  - `struct pax` holds per-entry write state (`entry_bytes_remaining`, sparse map/list, conversion state, flags).
  - Options:
    - `hdrcharset={UTF-8|BINARY}` toggles conversion/binary semantics.
    - `xattrheader={ALL|SCHILY|LIBARCHIVE}` controls xattr key families.
  - Helper builders: `add_pax_attr*`, `build_ustar_entry_name`, `build_pax_attribute_name`, `build_gnu_sparse_name`.
- **Dependencies:** Relies on `__archive_write_format_header_ustar()` for base headers; uses entry locale conversion APIs (`archive_entry_*_l`), ACL/xattr APIs, sparse APIs, and libarchive write backend calls.
- **Integration role:** Main tar interchange backend and compatibility layer; `archive_write_set_format_pax_restricted()` wraps pax logic with stricter “only extend when needed” policy.
- **Risks / sharp edges:**
  - `archive_write_pax_header()` is very large and branchy; changes can easily alter compatibility behavior.
  - Conversion fallback behavior can switch to binary mode mid-entry after partial failures; this is intentional but subtle.
  - Sparse handling rewrites pathname and prepends sparse map data; bugs here corrupt payload layout.
  - Mac metadata recursion emits synthetic `._` entries; ordering and size accounting must remain exact.
- **Study notes:** Trace “need_extension” decision first, then the two-header write path (optional `'x'` entry + main ustar entry), then sparse data path in `archive_write_pax_data()`.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_private.h`

- **Purpose:** Internal write-format helper header shared by format backends.
- **Important symbols/configuration:** Declares `__archive_write_entry_filetype_unsupported()` and enforces internal-only inclusion via `__LIBARCHIVE_BUILD` / `__LIBARCHIVE_TEST` guards.
- **Dependencies:** Includes core public types (`archive.h`, `archive_entry.h`).
- **Integration role:** Common utility surface for backends (e.g., shar/ustar/v7tar/warc) to emit consistent unsupported-filetype errors.
- **Risks:** Minimal; main risk is accidental external inclusion blocked by preprocessor guard.
- **Study notes:** Useful anchor when mapping backend error paths.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_raw.c`

- **Purpose:** Implements simplest “raw” writer: archive contains exactly one regular file’s byte stream with no container metadata.
- **Important symbols/configuration:**
  - `struct raw { int entries_written; }` enforces one-entry limit.
  - No format options.
- **Dependencies:** Uses `archive_entry_filetype()`, `__archive_write_output()`, and format callback wiring in `archive_write_private`.
- **Integration role:** Specialized backend for “just write bytes” use-cases.
- **Risks / sharp edges:**
  - Hard-fails on non-regular files and on second header call.
  - No finish/close behavior beyond raw passthrough; caller expectations must match.
- **Study notes:** Good reference for minimal backend skeleton.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_shar.c`

- **Purpose:** Implements shell archive output in two flavors:
  - base shar using `sed`-escaped text body,
  - shar-dump using `uuencode` for binary-safe payload and extra metadata restoration commands.
- **Important symbols/configuration:**
  - `struct shar` tracks script state (`wrote_header`, `has_data`, pending `entry`, `last_dir`, uuencode buffer).
  - `archive_write_set_format_shar_dump()` toggles `dump=1` and swaps data callback.
  - `shar_quote()` escapes shell metacharacters.
- **Dependencies:** Uses libarchive entry APIs, archive_string, and `__archive_write_output`; unsupported types routed through `__archive_write_entry_filetype_unsupported()`.
- **Integration role:** Text-script archival backend generating executable shell reconstruction scripts.
- **Risks / sharp edges:**
  - Shell command generation depends on quoting correctness; pathnames with unusual characters are sensitive.
  - `sed` mode is not binary-safe; only dump/uuencode mode handles arbitrary bytes.
  - Metadata restoration uses platform commands (`chflags`, `mknod`, `mkfifo`) that may not exist on target system.
- **Study notes:** Review per-filetype header emission and the two data encoders separately; finish-entry logic is where data and metadata script tails are finalized.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_ustar.c`

- **Purpose:** Implements POSIX ustar tar writer and exports reusable `__archive_write_format_header_ustar()` used by other tar-family writers.
- **Important symbols/configuration:**
  - `struct ustar` tracks per-entry remaining bytes/padding and charset conversion handles.
  - Fixed-layout constants for header fields plus `template_header`.
  - Numeric format helpers: `format_octal`, `format_256`, `format_number` (strict vs non-strict behavior).
  - Option `hdrcharset` selects explicit header charset conversion.
- **Dependencies:** archive entry locale APIs, write APIs, and shared unsupported-type reporter.
- **Integration role:** Core tar backend and shared formatter for pax.
- **Risks / sharp edges:**
  - Path split rules (name/prefix) and field-length constraints are strict; errors are compatibility-critical.
  - Charset conversion failures can downgrade to warnings and still emit potentially lossy metadata.
  - Non-strict numeric overflow behavior intentionally uses extensions; interoperability differs by reader.
- **Study notes:** `__archive_write_format_header_ustar()` is the key function to understand tar metadata constraints across backends.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_v7tar.c`

- **Purpose:** Implements legacy non-POSIX v7 tar writer (simpler than ustar; no uname/gname/prefix fields).
- **Important symbols/configuration:**
  - `struct v7tar` mirrors ustar state management.
  - v7 header layout constants + `template_header`.
  - `format_header_v7tar()` does most validation/packing.
  - Option `hdrcharset` supported similarly to ustar.
- **Dependencies:** Same core locale/write dependencies as ustar; uses shared unsupported-filetype helper.
- **Integration role:** Backward-compat tar backend for older tar format constraints.
- **Risks / sharp edges:**
  - Much tighter pathname model (single 100-byte name field): frequent `ENAMETOOLONG`.
  - Limited filetype support versus modern tar variants.
  - Same numeric overflow compatibility caveats as ustar.
- **Study notes:** Compare side-by-side with ustar to see which compatibility features are absent and why pax fallback exists.

## `sources/base-system/libarchive/libarchive/archive_write_set_format_warc.c`

- **Purpose:** Implements WARC/1.0 writer for regular-file payloads, emitting `warcinfo` plus per-resource records.
- **Important symbols/configuration:**
  - `struct warc_s` tracks one-time `warcinfo`, current file type, RNG seed, and remaining payload size.
  - Option `omit-warcinfo=true` disables the initial global record.
  - Header builder `_popul_ehdr()` writes mandatory WARC fields; `_gen_uuid()` creates UUIDv4-style record IDs.
- **Dependencies:** Uses archive random API, archive string helpers, entry APIs, and write callbacks.
- **Integration role:** Specialized archival backend targeting web-archive style container semantics rather than filesystem tar semantics.
- **Risks / sharp edges:**
  - Only regular files are accepted; others are rejected via shared unsupported-filetype path.
  - `_warc_data()` clamps writes to declared `Content-Length`; caller/body mismatch can silently truncate.
  - Compliance scope is narrow (supports info/resource paths; request/response/etc. enum values are present but not implemented).
- **Study notes:** Focus on record framing (`CRLF` conventions, end-of-record markers) and one-time `warcinfo` emission behavior.

