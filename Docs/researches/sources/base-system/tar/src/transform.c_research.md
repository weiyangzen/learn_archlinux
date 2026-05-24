# Research: sources/base-system/tar/src/transform.c

Source group: `group-009196-57b18be56764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/tar/src/tar.c`
- **Purpose**: Main program entry and CLI orchestration for GNU tar: defines global option state, parses `TAR_OPTIONS` + argv, validates option combinations, sets runtime defaults, and dispatches to subcommands (`create`, `extract`, `list`, `update`, etc.).
- **Important symbols/config**:
  - Global option variables declared from `common.h` (e.g., `subcommand_option`, `archive_format`, `xattrs_option`, `acls_option`, `selinux_context_option`, `old_files_option`, `use_compress_program_option`).
  - `options[]` (`argp_option`) is the canonical CLI spec and help grouping.
  - `parse_opt()` is the central option decoder and immediate side-effect handler.
  - Conflict tracking via `option_class[]`, `optloc_save`, `option_set_in_cl`, `optloc_eq`.
  - `decode_options()` performs post-parse consistency checks and derived defaults.
- **Dependencies**: Heavy use of gnulib/system helpers (`argp`, `xstrtol`, `parse_datetime`, `savedir`, `quotearg`, `wordsplit`, `priv-set`, etc.) and tar internals (`create_archive`, `read_and`, `extract_archive`, `xheader_set_option`, `xattrs_mask_add`, `set_transform_expr`).
- **Integration role**: Central control-plane; all modules depend on globals and invariants established here (format constraints, fd flags, warning modes, name transforms, xattr/ACL policy, overwrite behavior).
- **Risks**:
  - High complexity in option interactions (many mutually exclusive/conditional paths).
  - Global mutable state increases coupling and regression risk.
  - Some behavior differs by option source (env vs command line), which is subtle.
  - Signal + stdio + deferred cleanup paths can be hard to reason about.
- **Study notes**:
  - Best reading path: `main` → `decode_options` → `parse_opt` → subcommand switch.
  - Track option classes (`OC_*`) to understand conflict semantics.
  - Focus on post-parse validation block in `decode_options`; that is where most behavioral rules live.

## `sources/base-system/tar/src/tar.h`
- **Purpose**: Core archive format/type definitions and shared data structures for tar headers, sparse metadata, archive formats, and per-entry runtime state.
- **Important symbols/config**:
  - Header structs: `posix_header`, `oldgnu_header`, `star_header`, sparse extension structs.
  - Type flags (`REGTYPE`, `DIRTYPE`, `XHDTYPE`, GNU-specific `GNUTYPE_*`).
  - `enum archive_format` and block constants `BLOCKSIZE`/`LG_BLOCKSIZE`.
  - `struct tar_stat_info`: central per-member metadata object used across create/extract/list flows.
  - `union block`: raw 512-byte block view as multiple header layouts.
- **Dependencies**: Consumed broadly across modules (`xheader.c`, `update.c`, extraction/creation code, xattrs, sparse handling).
- **Integration role**: Data contract layer across parser, serializer, and archive processing stages.
- **Risks**:
  - Binary-layout sensitivity; field size/offset assumptions are critical.
  - Multiple historical formats increase compatibility edge cases.
  - `tar_stat_info` lifecycle must be consistent (ownership/freeing discipline).
- **Study notes**:
  - Memorize `tar_stat_info` fields by concern: names, ownership, times, sparse, xattrs/ACL/SELinux, IO handles.
  - Keep POSIX vs OLDGNU vs STAR differences explicit during debugging.

## `sources/base-system/tar/src/transform.c`
- **Purpose**: Implements `--transform`/`--xform` name rewriting engine (sed-like `s/regex/repl/flags`) with GNU-specific case-conversion escapes.
- **Important symbols/config**:
  - `struct transform` linked list of rules; global `transform_head/tail`.
  - Replacement AST via `struct replace_segm` (`literal`, `backref`, `case_ctl`).
  - Parser: `parse_transform_expr`, `set_transform_expr`.
  - Executor: `_single_transform_name_to_obstack`, `transform_name_fp`, `transform_name`.
  - Scope flags: `XFORM_REGFILE`, `XFORM_LINK`, `XFORM_SYMLINK`, and global/default `transform_flags`.
- **Dependencies**: `regex` API, multibyte/case helpers (`mcel_scan`, `c32toupper/c32tolower`), obstack, warning system (`WARN_EMPTY_TRANSFORM`).
- **Integration role**: Applied during member-name/link-name normalization in archive read/write paths; affects matching, extraction paths, and user-visible names.
- **Risks**:
  - Complex escape semantics (`\L`, `\U`, `\E`, backrefs, `&`) are error-prone.
  - Regex and replacement behavior across multibyte chars can be subtle.
  - Empty transformation result is possible and only warned/skipped.
- **Study notes**:
  - Treat parser and executor separately; many bugs hide at their boundary.
  - Test global vs first-match behavior and `match_number` interactions.

## `sources/base-system/tar/src/unlink.c`
- **Purpose**: Deferred unlink/rmdir queue used during archive updates/extractions to delete files/directories safely at appropriate times.
- **Important symbols/config**:
  - Queue node: `struct deferred_unlink` with `dir_idx`, `file_name`, `is_dir`, `records_written`.
  - Core operations: `queue_deferred_unlink`, `flush_deferred_unlinks`, `finish_deferred_unlinks`.
  - Reuse pool via `dunlink_avail` to reduce allocations.
- **Dependencies**: Directory-context machinery (`chdir_current`, `chdir_do`, `tar_dirname`), fd-base helpers (`fdbase`, `unlinkat`), error reporters.
- **Integration role**: Cleanup/backing behavior used after write/extract/update operations; cooperates with archive progress (`records_written`) and working-directory stack.
- **Risks**:
  - Ordering logic for directories (especially cwd-like entries) is delicate.
  - Reliance on mutable cwd index and delayed execution can cause edge-case failures.
  - Platform errno differences (`EEXIST` vs `ENOTEMPTY`) explicitly handled.
- **Study notes**:
  - Follow `records_written` gating: queue entries are flushed when safe relative to archive output.
  - Understand `is_cwd()` special-case insertion/removal ordering first.

## `sources/base-system/tar/src/update.c`
- **Purpose**: Implements `-r` (append), `-u` (update newer), and `-A` (concatenate tar archives).
- **Important symbols/config**:
  - `update_archive()` main state machine over existing archive headers.
  - `append_file()` raw block append for `-A`.
  - `remove_exact_name()` and name-list interactions for `-u`.
  - Globals: `time_to_start_writing`, `output_start`, `acting_as_filter`.
- **Dependencies**: Header read/decode APIs (`read_header`, `decode_header`, `skim_member`), name subsystem (`name_scan`, `addname`, `remname`), filesystem stat/time comparison (`tar_timespec_cmp`), transform hooks.
- **Integration role**: Bridges read-old-archive and write-new-members flow; reuses common archive/block pipeline and deferred unlink finalization.
- **Risks**:
  - Recovery from malformed headers is best-effort and stateful.
  - `-u` logic combines archive metadata, filesystem stat, wildcard name expansion, and time compare.
  - Acting as filter (`-f -`) changes behavior and constraints.
- **Study notes**:
  - Read loop statuses (`HEADER_*`) carefully; behavior differs by previous status.
  - For `-u`, focus on directory handling path (`tar_savedir` + dynamic name expansion).

## `sources/base-system/tar/src/utf8.c`
- **Purpose**: Charset conversion helper between locale charset and UTF-8 for pax/xheader string fields.
- **Important symbols/config**:
  - Lazy iconv descriptors `conv_desc[2]` keyed by direction (`to_utf`).
  - `utf8_convert()` conversion routine with conservative failure semantics.
  - `string_ascii_p()` quick ASCII check utility.
- **Dependencies**: `localcharset`, optional `iconv`; fallback stubs when iconv unavailable.
- **Integration role**: Used by `xheader.c` string coders/decoders to encode archive metadata text and decode back to locale.
- **Risks**:
  - `iconv` return handling is strict: non-zero treated as failure (including non-identical conversions).
  - Behavior differs when iconv is missing (`false`/pass-through paths).
- **Study notes**:
  - Verify conversion direction at call sites (`true` => locale→UTF-8, `false` => UTF-8→locale).
  - Failure fallback strategy in callers is important for user-visible metadata fidelity.

## `sources/base-system/tar/src/warning.c`
- **Purpose**: Central warning-category parsing and gated warning emission.
- **Important symbols/config**:
  - Keyword table `warning_args[]` ↔ bitmask table `warning_types[]` with `ARGMATCH_VERIFY`.
  - Global `warning_option` default mask.
  - `set_warning_option()` supports `none`, `no-<keyword>`, and additive enable.
  - `warnopt()` checks `warning_enabled(opt)` and emits via `verror`.
- **Dependencies**: `argmatch`, global `error_hook`, common warning bit definitions (`WARN_*`).
- **Integration role**: Shared diagnostics policy control used by many modules (`transform.c`, `xattrs.c`, `xheader.c`, etc.).
- **Risks**:
  - Misconfigured warning mask can hide significant issues.
  - Depends on consistent `WARN_*` bit assignments across codebase.
- **Study notes**:
  - Track which warnings are default-off (`WARN_VERBOSE_WARNINGS`, `WARN_MISSING_ZERO_BLOCKS`).
  - `error_hook` invocation before emit is relevant to checkpoint/flush behavior.

## `sources/base-system/tar/src/xattrs.c`
- **Purpose**: Extended attributes, POSIX ACLs, and SELinux metadata capture/restore plus include/exclude mask filtering.
- **Important symbols/config**:
  - Xattr prefix mapping: `SCHILY.xattr.`.
  - Map lifecycle: `xattr_map_init/free/add/copy`.
  - Mask config: `xattrs_mask_add`, include/exclude fnmatch maps.
  - ACL paths: `xattrs_acls_get/set`, text cleanup/fixup helpers.
  - SELinux paths: `xattrs_selinux_get/set`.
  - Raw xattr paths: `xattrs_xattrs_get/set`, including two-pass `security.capability` handling via `later_run`.
  - Verbose output helpers: `xattrs_print_char`, `xattrs_print`.
- **Dependencies**: Platform feature macros (`HAVE_XATTRS`, `HAVE_POSIX_ACLS`, SELinux headers), `*-at` wrappers, `fnmatch`, warning framework.
- **Integration role**: Metadata subsystem connected to archive entry stat info and pax/xheader serialization (`xheader.c` decoders/coders for ACL/xattr keys).
- **Risks**:
  - Strong platform variance; many conditional compile/runtime fallbacks.
  - Attribute filtering semantics differ for archiving vs extracting (`user.*` default behavior on extract path).
  - Capability restoration ordering is intentionally split and fragile.
- **Study notes**:
  - Separate concerns: ACL text conversion, SELinux context, generic xattrs.
  - Pay attention to warning-only failures (non-fatal metadata restore issues).

## `sources/base-system/tar/src/xattrs.h`
- **Purpose**: Public interface for xattr/ACL/SELinux metadata operations and mask configuration.
- **Important symbols/config**:
  - Getter/setter APIs for ACL, SELinux, and xattrs.
  - `xattrs_mask_add` for include/exclude masks.
  - Verbose print helpers.
- **Dependencies**: `tar_stat_info` and typeflag usage from core tar headers/common.
- **Integration role**: Thin contract used by archive read/write/extract flows to invoke metadata subsystem.
- **Risks**:
  - Header guard typo-like naming (`GUARD_XATTTRS_H`) is unusual; consistency matters to avoid duplicate include bugs.
- **Study notes**:
  - Use as the authoritative call surface; implementation complexity remains in `xattrs.c`.

## `sources/base-system/tar/src/xheader.c`
- **Purpose**: POSIX pax extended header framework: build, encode, decode, override, and write per-file/global extended headers; also hosts GNU sparse/xattr keyword handlers.
- **Important symbols/config**:
  - Keyword override lists (`delete`, global/local override, decoded global overrides).
  - Template-driven names for `x`/`g` headers (`exthdr_name`, `globexthdr_name`, `%d/%f/%p/%n` expansion).
  - Decode pipeline: `xheader_read` → `decode_record` → handlers via `xhdr_tab`.
  - Encode pipeline: `xheader_store`/`xheader_print_n`/`xheader_finish`/`xheader_write`.
  - Protected/global keyword control (`XHDR_PROTECTED`, `XHDR_GLOBAL`).
  - Massive `xhdr_tab[]` mapping pax keywords to coder/decoder functions, including sparse, volume, ACL, SELinux, and `SCHILY.xattr.*`.
- **Dependencies**: UTF-8 conversion (`utf8_convert`), obstack, number/time codec helpers, fnmatch, tar metadata structures, warning system.
- **Integration role**: Metadata translation hub between in-memory `tar_stat_info` and on-archive pax records; critical for long names, high-resolution times, sparse maps, and security metadata.
- **Risks**:
  - Parser robustness: malformed record handling is complex and security-relevant.
  - Override/deletion interactions can silently alter metadata semantics.
  - Sparse keyword backward-compat support carries historical quirks/conflicts.
  - Global header naming/count logic has known FIXME around multi-volume uniqueness.
- **Study notes**:
  - Start with `xhdr_tab[]` to understand supported keywords and protection rules.
  - Then trace one full path: `xheader_store` (write) and `xheader_decode` (read).
  - Keep `xattr_encode_keyword`/`xattr_decode_keyword` in mind for `=`/`%` escaping semantics.

