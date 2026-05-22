# histfile.c Research

## Purpose
Reads, writes, appends, truncates, and safely rotates history files (default `~/.history`), including optional timestamps and multiline history entry reconstruction.

## Important Symbols / Config
- Exported knobs/counters:
  - `history_file_version`
  - `history_write_timestamps`
  - `history_multiline_entries`
  - `history_lines_read_from_file`, `history_lines_written_to_file`
- Main APIs:
  - `read_history`, `read_history_range`
  - `write_history`, `append_history`
  - `history_truncate_file`
- Internal mechanics:
  - `history_filename`, `history_tempfile`
  - `history_do_write`, `history_write_slow`
  - `histfile_restore`/`history_rename` for atomic-ish replacement.
- Optional mmap path under `HISTORY_USE_MMAP`.

## Dependencies
- History list operations (`add_history`, `add_history_time`, `_hs_append_history_line`).
- Shell env helper `sh_get_env_value` for home path selection.
- Platform/FS APIs: `open/read/write/fstat`, `rename`, `chown`, `mmap`.

## Integration Role
- Persistence layer for GNU History state.
- Interprets timestamp-prefixed lines and reconstructs multiline entries when enabled.
- Used by shell session startup/shutdown and explicit history commands.

## Risks
- Non-regular file rejection is intentional; callers must handle `EINVAL/EFTYPE`-style failures.
- Large-file overflow checks are present but still sensitive to platform type widths.
- Atomicity depends on temp-file rename semantics and platform behavior.
- Symlink-target handling is nuanced and can surprise users expecting symlink-level operations.

## Study Notes
- Reader heuristically sets `history_comment_char` to `#` if file begins with `#<digit>` when unset.
- Writer batches output into one large buffer (or mmap) for efficiency.
