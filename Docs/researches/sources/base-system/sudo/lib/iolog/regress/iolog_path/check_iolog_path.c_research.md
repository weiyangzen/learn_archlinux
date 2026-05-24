# Research: sources/base-system/sudo/lib/iolog/regress/iolog_path/check_iolog_path.c

Source group: `group-008269-37962532754a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/iolog/regress/iolog_path/check_iolog_path.c`

**Purpose**
- Regression test driver for sudo I/O log path expansion (`expand_iolog_path`), validating escape handling in both directory and file templates.
- Reads structured test vectors from a data file and reports pass/fail counts.

**Important symbols and configuration**
- `struct iolog_escape_data escape_data`: global per-test context for `%{...}` substitutions.
- Escape filler callbacks: `fill_seq`, `fill_user`, `fill_group`, `fill_runas_user`, `fill_runas_group`, `fill_hostname`, `fill_command`.
- `path_escapes[]`: mapping of escape names to callbacks; note comment requiring `"seq"` first.
- `MAX_STATE = 12`: fixed parser state machine for 12-line test records.
- `do_check(...)`: core validator; performs `strftime` expansion for expected outputs, then calls:
  - `expand_iolog_path(dir_in, ..., &path_escapes[1], NULL)` for dir (excludes `seq`)
  - `expand_iolog_path(file_in, ..., &path_escapes[0], dir)` for file (includes `seq`, uses dir context)
- `SUDO_ERROR_WRAP 0`: disables sudo error wrapping in this test binary.

**Dependencies**
- Sudo internal libraries: `sudo_util.h`, `sudo_fatal.h`, `sudo_iolog.h`, `sudo_compat.h`.
- C/POSIX APIs: `fopen/fgets`, `strdup/free`, `strftime`, `localtime_r`, `getopt`, `PATH_MAX`.

**Integration role**
- Part of `lib/iolog` regression suite; verifies iolog path template semantics used by logging code.
- Ensures parser/expander behavior remains stable for literal `%`, unknown escapes, path joins, and selected `%{token}` substitutions.

**Risks / edge cases**
- Time-dependent expectations: `do_check` uses current local time for `strftime`; tests must avoid brittle time outputs (or compare literal `%` forms).
- `sessid` copied into 7-byte buffer; overlong input truncates silently via `strlcpy`.
- Strict 12-line framing; malformed/truncated input can misalign states and invalidate subsequent cases.
- `fill_seq` assumes 6 chars in `sessid` for `xx/xx/xx` formatting.

**Study notes**
- Good reference for sudo’s escape callback pattern and template expansion API usage.
- Important behavioral detail: directory and file templates are expanded with different escape sets and context arguments.


### `sources/base-system/sudo/lib/iolog/regress/iolog_path/data`

**Purpose**
- Test vector corpus consumed by `check_iolog_path.c`.
- Encodes multiple 12-line cases: input identity/context fields, dir/file templates, expected expanded dir/file, then blank separator.

**Important contents**
- Validates literal handling:
  - `%%{bogus}` and `%%{seq}` stay literal (`%` escaping behavior).
- Validates real escape expansion:
  - `%{seq}` → `00/00/01` for session `000001`.
  - `%{user}`, `%{runas_user}`, `%{command}` substitutions.
- Validates path composition quirks:
  - Collapsing/retaining leading slashes and joining with directory context.
  - Cases with root dir `/var/log/sudo-io`, multiple slashes (`////////`), and nested templates.
- Includes `%Y%m%s_%H%M` patterns in expected outputs as literals in some cases (paired with command expansion), intentionally not requiring full-time expansion in output text for those cases.

**Dependencies**
- Implicit contract with parser in `check_iolog_path.c`: exact line ordering and blank-line separator.
- Relies on escape names defined in `path_escapes[]`.

**Integration role**
- Acts as regression spec for iolog path semantics; changing this file adjusts expected behavior coverage without code edits.

**Risks / gaps**
- Coverage is focused on a small token set; does not exercise all possible escapes or extreme path lengths.
- No malformed-record tests beyond what fixed-state parser naturally encounters.
- Time-format behavior is only partially stressed; locale/timezone-specific strftime edge cases are not broadly covered.

**Study notes**
- Read this file together with `state` cases (`0..11`) in the C harness to understand how each line maps to fields.
- Useful as a template for adding new regression cases: preserve exact 12-line structure.

