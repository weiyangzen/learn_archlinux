# Research: sources/base-system/gzip/zegrep.in

Source group: `group-003297-100d1f3743bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gzip/unlzw.c`
- **Purpose:** Implements LZW decompression for legacy `compress`-format streams.
- **Important symbols/config:** `unlzw()`, `input(...)` bit-extraction macro, `tab_prefixof/tab_suffixof`, `block_mode`, `CLEAR`, dynamic `n_bits/maxcode/free_ent` table growth.
- **Dependencies:** Relies on globals/helpers from `gzip.h`/`lzw.h` (`inbuf/outbuf`, `get_byte`, `read_buffer`, `write_buf`, `gzip_error`, `bytes_in/out`).
- **Integration role:** Decoder path used when gzip handles `.Z`-style LZW data.
- **Risks/study notes:** Heavy macro + `goto resetbuf` control flow; endian/alignment conditionals (`BYTEORDER`, `NOALIGN`); corruption handling has partial-output behavior (`zcat` recovery hint).

## `sources/base-system/gzip/unpack.c`
- **Purpose:** Decompresses historical `pack` format via custom Huffman-tree decoding.
- **Important symbols/config:** `read_tree()`, `build_tree()`, `unpack()`, `MAX_BITLEN`, `MAX_PEEK`, `literal[]`, `lit_base[]`, `leaves[]`, `parents[]`, `prefix_len` overlaid on `outbuf`.
- **Dependencies:** Uses bitstream helpers (`get_byte`, `put_ubyte`, `flush_window`), error path via `gzip_error`, global byte counters.
- **Integration role:** Alternate decompressor backend selected for pack-compressed inputs.
- **Risks/study notes:** Tight bit arithmetic and table overlays; strict tree validation and post-decode `orig_len` check prevent malformed-input drift.

## `sources/base-system/gzip/unzip.c`
- **Purpose:** Decompresses gzip streams and limited PKZIP streams (first entry only; stored/deflated only).
- **Important symbols/config:** `check_zipfile()`, `bad_zipfile()`, `unzip()`, PKZIP header offsets/signatures (`LOCSIG`, `EXTFLG`, etc.), `pkzip`, `ext_header`, `orig_crc`, `orig_len`.
- **Dependencies:** Inflaters (`gzip_inflate` or `dfltcc_inflate`), byte readers (`get_byte`, `try_byte`, `fill_inbuf`), CRC (`updcrc/getcrc`), globals (`method`, `to_stdout`, `test`).
- **Integration role:** Main extraction/validation path after header detection.
- **Risks/study notes:** Intentionally limited zip support (no encrypted, no Zip64 entry here); data-descriptor parsing tries multiple layouts (12/16/20/24 bytes), easy area for regression.

## `sources/base-system/gzip/util.c`
- **Purpose:** Shared runtime utilities for I/O, CRC state, buffer flush, argument/env handling, and fatal/warning reporting.
- **Important symbols/config:** `copy`, `updcrc/getcrc`, `fill_inbuf`, `read_buffer`, `write_buf`, `flush_window`, `add_envopt`, `gzip_error`, `write_err`, `display_ratio`.
- **Dependencies:** `crc32_update`, libc/syscalls (`read`, `write`, `fcntl`, `unlink`), gnulib helpers (`xcalloc`, `xstrdup`, `last_component`).
- **Integration role:** Core support layer used by both compression and decompression code paths.
- **Risks/study notes:** `read_buffer` toggles `O_NONBLOCK` on `EAGAIN`; `add_envopt` does shell-like token splitting without quote semantics; error handlers may abort process (`abort_gzip`, `finish_up_gzip`).

## `sources/base-system/gzip/zcat.1`
- **Purpose:** Manpage alias to gzip docs.
- **Important symbols/config:** `.so man1/gzip.1`.
- **Dependencies:** `man` macro include mechanism.
- **Integration role:** Reuses canonical gzip manual for `zcat`.
- **Risks/study notes:** Docs behavior tied to gzip.1 availability/path.

## `sources/base-system/gzip/zcat.in`
- **Purpose:** Shell wrapper for `zcat` behavior.
- **Important symbols/config:** `--help/--version` handling; final `exec 'gzip' -cd "$@"`.
- **Dependencies:** External `gzip` binary.
- **Integration role:** Lightweight frontend command.
- **Risks/study notes:** All functional behavior delegated to gzip flags/options.

## `sources/base-system/gzip/zcmp.1`
- **Purpose:** Manpage alias.
- **Important symbols/config:** `.so man1/zdiff.1`.
- **Dependencies:** `zdiff` manpage.
- **Integration role:** `zcmp` docs inherit `zdiff` docs.
- **Risks/study notes:** Single-source documentation strategy.

## `sources/base-system/gzip/zcmp.in`
- **Purpose:** Wrapper to perform bytewise comparisons on decompressed content.
- **Important symbols/config:** `exec 'zdiff' --__cmp "$@"`.
- **Dependencies:** `zdiff` script, gzip/cmp via downstream path.
- **Integration role:** Thin mode-switch entrypoint.
- **Risks/study notes:** Behavior correctness depends almost entirely on `zdiff.in`.

## `sources/base-system/gzip/zdiff.1`
- **Purpose:** User documentation for `zdiff`/`zcmp`.
- **Important symbols/config:** Describes pass-through to `diff`/`cmp`, single-file `.gz` fallback, exit-status preservation.
- **Dependencies:** `cmp(1)`, `diff(1)`.
- **Integration role:** Contract for wrapper semantics.
- **Risks/study notes:** Notes filename-reporting mismatch (`-`) in downstream tool messages.

## `sources/base-system/gzip/zdiff.in`
- **Purpose:** Robust shell wrapper that compares compressed/uncompressed file pairs via `diff` or `cmp`.
- **Important symbols/config:** `--__cmp` mode switch, complex option/operand parsing, safe quote escaping via `sed`, fallback temp-file path when `/dev/fd` route is unreliable.
- **Dependencies:** `gzip -cdfq`, `diff/cmp`, `mktemp`, `sed`, shell FD redirection.
- **Integration role:** Core comparison engine behind both `zdiff` and `zcmp`.
- **Risks/study notes:** High shell complexity (quoting, FD juggling, traps); platform-compat branches (e.g., Solaris/bash bug check) are regression-sensitive.

## `sources/base-system/gzip/zegrep.in`
- **Purpose:** Convenience wrapper for extended-regex mode.
- **Important symbols/config:** `exec 'zgrep' -E "$@"`.
- **Dependencies:** `zgrep`.
- **Integration role:** Command alias.
- **Risks/study notes:** No independent logic.

## `sources/base-system/gzip/zfgrep.in`
- **Purpose:** Convenience wrapper for fixed-string grep mode.
- **Important symbols/config:** `exec 'zgrep' -F "$@"`.
- **Dependencies:** `zgrep`.
- **Integration role:** Command alias.
- **Risks/study notes:** No independent logic.

## `sources/base-system/gzip/zforce.1`
- **Purpose:** Documents forcing `.gz` suffixes onto gzip files.
- **Important symbols/config:** Rename intent, 14-char filename caveat.
- **Dependencies:** gzip ecosystem utilities.
- **Integration role:** User-facing behavior spec.
- **Risks/study notes:** Historical filesystem constraints remain documented.

## `sources/base-system/gzip/zforce.in`
- **Purpose:** Renames gzip-compressed files lacking expected suffix to append `.gz`.
- **Important symbols/config:** Skips already-suffixed names; validates regular file; checks gzip signature via `gzip -lv | grep '^defl'`; renames with `mv`.
- **Dependencies:** `gzip`, `grep`, `mv`, shell.
- **Integration role:** Maintenance utility preventing double-compression confusion.
- **Risks/study notes:** Heuristic detection depends on `gzip -lv` output format; no collision-safe rename strategy beyond `mv` result.

## `sources/base-system/gzip/zgrep.1`
- **Purpose:** Manual for searching compressed files through grep.
- **Important symbols/config:** Declares unsupported grep options (`-R`, `-d`, `--exclude*`, `-Z`, `-z`, `-r`).
- **Dependencies:** Underlying grep behavior.
- **Integration role:** Compatibility/limitation contract.
- **Risks/study notes:** Important for user expectations around recursion/filter options.

## `sources/base-system/gzip/zgrep.in`
- **Purpose:** Full-featured grep wrapper that decompresses inputs on the fly.
- **Important symbols/config:** Dynamic grep command (`GREP` env), explicit unsupported-option rejection, complex option parsing/escaping, temp pattern file for `-f` stdin/non-regular sources, status-merging of grep/gzip.
- **Dependencies:** `gzip -cdfq`, grep variant detection, `sed`, `mktemp`, signal handling.
- **Integration role:** Primary compressed-search frontend (`zgrep`, plus `zegrep/zfgrep`).
- **Risks/study notes:** Shell quoting and eval-heavy assembly are fragile; many branches target grep portability and edge exit-code behavior.

## `sources/base-system/gzip/zip.c`
- **Purpose:** Writes gzip-format compressed output (deflate stream + gzip header/trailer).
- **Important symbols/config:** `zip()`, `file_read()`, header fields (`GZIP_MAGIC`, flags, timestamp, OS code), `header_bytes`, `deflate_flags` (`FAST`/`SLOW`), CRC/size trailer.
- **Dependencies:** Deflate backend (`gzip_deflate` or `dfltcc_deflate`), bit/ct init (`bi_init`, `ct_init`), I/O helpers (`put_byte`, `put_long`, `read_buffer`), CRC utils.
- **Integration role:** Core compression path.
- **Risks/study notes:** Timestamp range handling warns and writes zero; optional input-size consistency check (`ifile_size` vs `bytes_in`) can flag races/file mutation.

## `sources/base-system/gzip/zless.1`
- **Purpose:** Documents `zless` behavior as less preprocessor wrapper.
- **Important symbols/config:** `LESSOPEN`/`LESSMETACHARS` equivalent setup; stdin limitation noted.
- **Dependencies:** `less`, `gzip`.
- **Integration role:** User guidance for pager wrapper.
- **Risks/study notes:** Explicitly documents pipe/stdin caveat.

## `sources/base-system/gzip/zless.in`
- **Purpose:** Wrapper that configures `less` to transparently decompress files.
- **Important symbols/config:** `LESSMETACHARS` initialization workaround; less-version feature gating for `LESSOPEN` syntax and `--show-preproc-error`; final `exec less`.
- **Dependencies:** `less -V`, `gzip -cdfq`.
- **Integration role:** Interactive reading frontend for compressed text.
- **Risks/study notes:** Behavior varies by less version; uses string-matched version parsing.

## `sources/base-system/gzip/zmore.1`
- **Purpose:** Manual for `zmore` paging compressed/plain files.
- **Important symbols/config:** Extensive key-command behavior inherited from `more`; suffix probing notes (`.gz`, `.z`, `.Z`).
- **Dependencies:** Terminal pager semantics (`more`/`PAGER`).
- **Integration role:** Legacy pager documentation.
- **Risks/study notes:** Long historical behavior surface; mostly docs for wrapper expectations.

## `sources/base-system/gzip/zmore.in`
- **Purpose:** Simple pager wrapper: decompress with gzip and pipe to `${PAGER-more}`.
- **Important symbols/config:** Minimal option support (`--help/--version`), stdin operand handling (`-`), multi-file header printing.
- **Dependencies:** `gzip -cdfq`, pager from `PAGER`.
- **Integration role:** Lightweight alternative to `zless`.
- **Risks/study notes:** `eval ${PAGER-more}` is flexible but shell-sensitive; stderr merged into pipeline (`2>&1`).

## `sources/base-system/gzip/znew.1`
- **Purpose:** Documents recompressing `.Z` files to `.gz`.
- **Important symbols/config:** Options `-f -t -v -9 -K` and `-K` implying test/keep-if-smaller behavior.
- **Dependencies:** `gzip`/`compress` ecosystem.
- **Integration role:** Operational reference for migration utility.
- **Risks/study notes:** Highlights size tradeoff behavior.

## `sources/base-system/gzip/znew.in`
- **Purpose:** Automates `.Z` → `.gz` recompression with optional validation/rollback.
- **Important symbols/config:** Unsets `GZIP` to avoid suffix side effects, option normalization, backup temp files for `-t`/`-K`, disk-block-size comparison heuristic for `-K`, test via `gzip -t`.
- **Dependencies:** `gzip`, `cp`, `mv`, `wc`, `expr`, `mktemp`, shell traps.
- **Integration role:** Batch conversion helper preserving originals on failure/size regression policies.
- **Risks/study notes:** Relies on shell arithmetic/`expr`; recovery logic depends on temp-file creation and rename success; block-based “smaller” heuristic is approximate by design.

