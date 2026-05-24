# Research: sources/base-system/coreutils/src/octhexdigits.h

Source group: `group-001162-892c392ef9e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/src/numfmt.c`
- **Purpose:** Implements `numfmt`, converting numeric text between raw and human-readable units (SI/IEC), with field-based line processing, locale-aware parsing, rounding, padding, and error-policy control.
- **Important symbols/config:** `scale_from/scale_to`, `round_style`, `inval_style`, `suffix`, `unit_separator`, `from_unit_size/to_unit_size`, `delimiter`, `header`, `padding_width`, `grouping`, `format_str`, `conv_exit_code`; enums for scale/round/invalid behavior.
- **Core flow:** `main` parses options -> per-token parsing via `simple_strtod_*` -> scaling/rounding via `double_to_human` -> field routing via `next_field/include_field/process_field` -> output with optional prefix/suffix formatting and padding.
- **Dependencies:** Coreutils infra (`xstrtol`, `argmatch`, `set-fields`, `mbswidth`, `mcel`, `skipchars`, i18n/error helpers); locale (`nl_langinfo`) for decimal/thousands separators.
- **Integration role:** Shared CLI behavior pattern used by other coreutils; interacts with locale, UTF-8/multibyte delimiters, and `set-fields` range parsing to process structured text streams.
- **Risks:** Precision/overflow edge cases are partly acknowledged (`TODO` comments); custom math/parsing avoids `libm` but is intentionally limited; global mutable state makes control flow dense and harder to reason about for future changes.
- **Study notes:** Good file to study GNU style for robust CLI parsing, conversion warning modes (`abort/fail/warn/ignore`), and locale/multibyte-safe token handling.

## FILE: `sources/base-system/coreutils/src/octhexdigits.h`
- **Purpose:** Tiny macro header for octal/hex digit classification and conversion.
- **Important symbols:** `isoct(c)`, `fromoct(c)`, `fromhex(c)`.
- **Dependencies:** None beyond C character semantics.
- **Integration role:** Utility-style include likely reused where fast inline digit decoding is needed.
- **Risks:** Macro argument re-evaluation and no input validation in `fromhex`; callers must ensure operand is a valid hex digit.

## FILE: `sources/base-system/coreutils/src/od.c`
- **Purpose:** Implements `od` byte-dump utility with modern and traditional syntax, multiple numeric/character/float formats, width control, skip/read limits, duplicate suppression, and strings mode.
- **Important symbols/config:** `struct tspec` (format descriptor), `decode_one_format/decode_format_string`, `width_bytes`, `bytes_per_block`, `abbreviate_duplicate_blocks`, `input_swap` (`--endian`), `n_bytes_to_skip/end_offset`, `flag_dump_strings`.
- **Core flow:** Parse options -> decode output formats -> open/skip across concatenated file list -> `dump()` block reader/writer or `dump_strings()` -> final address emission.
- **Dependencies:** Coreutils parsing/printing helpers (`xstrtol`, `xprintf`, `ftoastr`, `argmatch`, `quote`, binary I/O helpers), libc file/stat APIs.
- **Integration role:** One of the more architecture-sensitive tools (type widths, endianness, float support macros), balancing portability and precise binary formatting.
- **Risks:** Complexity around mixed traditional/modern argument rules; heavy global state; tricky boundary logic for partial blocks, LCM alignment, and cross-file skipping.
- **Study notes:** Strong example of format-decoding architecture (`tspec` + function pointers) and careful per-platform type selection (`integral_type_size`, `fp_type_size`).

## FILE: `sources/base-system/coreutils/src/operand2sig.c`
- **Purpose:** Shared converter from user signal operand (number or name) to canonical signal number.
- **Important symbols:** `operand2sig`, `str2sig`, `SIGNUM_BOUND`; numeric path with masking for shell/wait encoding quirks; name path uppercases in C-locale style and strips optional `SIG` prefix.
- **Dependencies:** `sig2str.h`/`str2sig`, coreutils error/quote helpers, ctype wrappers.
- **Integration role:** Reused by commands that accept signal operands (`kill`, `timeout`, etc.), centralizing compatibility behavior.
- **Risks:** Input normalization handles historical shell conventions but may surprise users expecting strict raw integers; mutates interpretation with bitmasking intentionally.
- **Study notes:** Good reference for portable signal parsing across OS/shell differences.

## FILE: `sources/base-system/coreutils/src/operand2sig.h`
- **Purpose:** Declares `operand2sig` interface.
- **Important symbols:** `extern int operand2sig (char const *operand) _GL_ATTRIBUTE_NONNULL ();`
- **Integration role:** Thin shared contract between signal-consuming utilities.

## FILE: `sources/base-system/coreutils/src/paste.c`
- **Purpose:** Implements `paste` in parallel and serial modes, merging file lines with cyclic delimiters (including multibyte delimiters and escaped forms).
- **Important symbols/config:** `serial_merge`, `delims/delim_lens/num_delims`, `collapse_escapes`, `paste_parallel`, `paste_serial`, `line_delim` (`-z`).
- **Dependencies:** Coreutils system/error wrappers, `mcel` for multibyte character boundaries, `fadvise`.
- **Integration role:** Stream-merging utility with explicit stdin handling safety and delimiter processing that supports empty delimiter slots (`\0` escape semantics).
- **Risks:** Parallel-mode logic is stateful (open/closed files, delayed delimiters); delimiter buffer sizing assumes `(nfiles-1)*MB_CUR_MAX` which is tied to max multibyte width assumptions at runtime.
- **Study notes:** Clear implementation split between parallel vs serial algorithms; `collapse_escapes` is the key parser to understand behavior differences from simpler `paste` implementations.

## FILE: `sources/base-system/coreutils/src/pathchk.c`
- **Purpose:** Validates pathnames for local validity and/or POSIX portability constraints.
- **Important symbols/config:** `validate_file_name`, `no_leading_hyphen`, `portable_chars_only`, `component_start/component_len`; flags `-p`, `-P`, `--portability`.
- **Dependencies:** `pathconf`, `lstat`, locale-aware multibyte decoding (`mbrlen`) for diagnostics.
- **Integration role:** Diagnostic tool for build/distribution portability checks and path sanity enforcement.
- **Risks:** Behavior depends on filesystem/pathconf responses and existence of path prefixes; portability mode intentionally stricter than local filesystem constraints.
- **Study notes:** Good example of layered validation: syntax chars, emptiness/prefix policy, whole-path length, per-component dynamic limits.

## FILE: `sources/base-system/coreutils/src/pinky.c`
- **Purpose:** Lightweight `finger`-style user info tool with short and long output modes.
- **Important symbols/config:** Output toggles (`include_idle`, `include_heading`, `include_fullname`, etc.), `do_lookup` DNS canonicalization, `short_pinky/long_pinky`, `print_entry`, `print_long_entry`.
- **Dependencies:** `readutmp`, passwd DB (`getpwnam`), device stat (`fstatat`), hostname canonicalization (`canon_host`), locale/time formatting.
- **Integration role:** Bridges session data (utmp) with account metadata and optional per-user files (`.project`, `.plan`).
- **Risks:** Potentially blocking hostname lookups with `--lookup`; mutates strings returned from system structs in-place in a few paths; output fields are width-limited and format-sensitive.
- **Study notes:** Useful for understanding utmp traversal and legacy Unix user-report formatting tradeoffs.

## FILE: `sources/base-system/coreutils/src/pr.c`
- **Purpose:** Large pagination/columnation engine for `pr`, handling headers, page ranges, multi-column layouts (across/down), parallel file merge, numbering, tab expansion/tabification, separators, and FF-aware pagination.
- **Important symbols/config:** Massive global state; `COLUMN` struct state machine (`OPEN/FF_FOUND/ON_HOLD/CLOSED`), `print_page/read_line/print_stored`, option-translation logic for old/new semantics (`-w/-W`, `-s/-S`, `-J`), page selection via `first_last_page`.
- **Dependencies:** Coreutils formatting/parsing/time helpers (`xstrtol`, `xdectoint`, `mbswidth`, `strftime` wrapper, `fadvise`), locale/timezone APIs.
- **Integration role:** One of the most feature-dense legacy-compatible text layout tools; encodes many POSIX and historical behavior interactions.
- **Risks:** File itself warns about unchecked integer overflows; extensive mutable globals and intertwined mode flags make regressions likely; complex FF interactions and compatibility translations are hard to modify safely.
- **Study notes:** Read in slices: option normalization -> parameter init -> column/file init -> per-page pipeline. Add targeted tests before any refactor.

## FILE: `sources/base-system/coreutils/src/printenv.c`
- **Purpose:** Implements `printenv`: print full environment or specific variable values, with optional NUL terminator.
- **Important symbols/config:** `--null/-0`, `PRINTENV_FAILURE=2`, scan over `environ`, variable-name filtering that ignores operands containing `=`.
- **Dependencies:** Minimal coreutils runtime/init and i18n helpers.
- **Integration role:** Simple diagnostic/pipe-friendly utility; behavior aligns with shell scripting expectations.
- **Risks:** Specific-variable lookup is O(vars * args) linear scan; semantics intentionally strict (`a=b` operand is ignored).
- **Study notes:** Compact example of coreutils command skeleton and exit-status policy (`0/1/2`) with minimal parsing complexity.

