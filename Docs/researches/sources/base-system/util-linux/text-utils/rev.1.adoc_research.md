# Research: sources/base-system/util-linux/text-utils/rev.1.adoc

Source group: `group-009513-395d62393d14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/text-utils/pg.c`

- **Purpose**: Implements `pg`, a System V-style pager for interactive page-wise text browsing. Marked deprecated/maintenance-only in-file.
- **Important symbols/config**:  
  `READBUF`, `CMDBUF`, `PG_TABSIZE`; command parser state machine (`COUNT`, `SEARCH`, etc.); global runtime flags (`cflag`, `eflag`, `fflag`, `nflag`, `rflag`, `sflag`); file navigation state (`files`, `nextfile`); search state (`regex_t re`, `remembered`, `searchdisplay`); terminal sizing (`pagelen`, `ttycols`, `getwinsize()`).
- **Dependencies**: POSIX I/O/signals/termios (`read`, `fgets`, `sigaction`, `tcsetattr`), regex API, curses/terminfo (`setupterm`, `tputs`, `vidputs`), util-linux helpers (`xalloc`, `all-io`, `strutils`, NLS macros).
- **Integration role**: Standalone util-linux text utility binary; uses common util-linux infra for i18n, robust allocation, and output handling; participates in multi-file command-line workflow (`n`/`p` commands, file list iteration).
- **Risks/edge cases**:  
  Very stateful global logic and `setjmp/longjmp` signal flow make maintenance risky; heavy temp-file/index usage for random access/search over large files; wide-char and visual-width handling is complex and terminal-dependent; command parser compatibility behavior is nontrivial and easy to regress.
- **Study notes**:  
  Core loop is `pgfile()`; understand line/index model (`line`, `fline`, `bline`, `eofline`) before changing behavior. Search behavior is split forward/backward with remembered regex. Prompt editor has its own syntax-aware state machine.

---

## `sources/base-system/util-linux/text-utils/rev.1.adoc`

- **Purpose**: Man page for `rev`; documents character-wise line reversal.
- **Important symbols/config**: Option `-0/--zero` switches separator to NUL; explicitly warns about whole-line in-memory buffering in wide-char mode.
- **Dependencies**: AsciiDoc manpage includes shared util-linux man fragments (`help-version`, `bugreports`, `footer`, optional translation include).
- **Integration role**: User-facing contract for behavior and limitations of `rev`.
- **Risks/edge cases**: Documentation highlights potential allocation failure on huge unbroken input lines.
- **Study notes**: Keep docs aligned with `rev.c` behavior around separators and memory growth strategy.

---

## `sources/base-system/util-linux/text-utils/rev.c`

- **Purpose**: Reads lines, reverses characters per line, writes output (`rev` command), with multibyte/wide-char correctness.
- **Important symbols/config**:  
  `reverse_str()`, `read_line()`, `write_line()`; separator `sep` defaults to `L'\n'`, set to `L'\0'` via `-0`; dynamic buffer growth (`bufsiz *= 2`) for long lines.
- **Dependencies**: wide-char stdio (`fgetwc_or_err`, `fputwc`, `wchar_t`), util-linux support (`xreallocarray`, NLS, close-stream helpers), getopt long options.
- **Integration role**: Simple filter utility in text-utils suite; consumes stdin/files and emits transformed text to stdout.
- **Risks/edge cases**:  
  Unbounded memory growth for very long lines (documented); signal handlers exit immediately (`_exit`) which favors quick termination over graceful cleanup; correctness depends on locale/wide-char conversion behavior.
- **Study notes**:  
  Separator is preserved at line end (reverse excludes trailing separator). Error reporting includes line counter and filename; multi-file loop continues after open failures with nonzero exit.

---

## `sources/base-system/util-linux/text-utils/ul.1.adoc`

- **Purpose**: Man page for `ul`; describes translating backspace/underscore-style underlining into terminal capabilities.
- **Important symbols/config**: Options `-i/--indicated` and `-t/-T/--terminal`; `TERM` environment handling and fallback behavior context.
- **Dependencies**: AsciiDoc includes shared manpage fragments and references to `terminfo(5)` and related tools.
- **Integration role**: Defines expected terminal-dependent behavior and historical compatibility semantics.
- **Risks/edge cases**: Behavior depends heavily on terminal capability database and legacy nroff overstrike conventions.
- **Study notes**: `BUGS` section signals non-optimized backward-motion handling; useful when evaluating performance/format fidelity reports.

---

## `sources/base-system/util-linux/text-utils/ul.c`

- **Purpose**: Implements `ul` filter that interprets overstrike/escape formatting and renders underline/bold/reverse using terminfo or fallback strategies.
- **Important symbols/config**:  
  Mode flags (`UNDERLINE`, `BOLD`, `ALTERNATIVE_CHARSET`, etc.); `struct term_caps` capability cache; `struct ul_ctl` state (`column`, `half_position`, `must_use_uc`, `must_overstrike`, buffer); main pipeline `filter()` → `flush_line()` → terminal output.
- **Dependencies**: terminfo (`setupterm`, `tigetstr`, `tigetflag`, `tputs`), wide-char APIs (`wcwidth`, `fgetwc_or_err`), util-linux libs (NLS, allocation, error helpers).
- **Integration role**: Terminal-format translation utility in text-utils; bridges legacy formatted text streams (nroff-style) to modern terminal capabilities.
- **Risks/edge cases**:  
  Terminal capability variance drives many fallbacks; mixed-width character handling is complex (`c_width`, continuation slots `-1`); unknown escape sequences are fatal; overstrike mode may produce surprising output on unusual terminals.
- **Study notes**:  
  Key behavior hinges on `init_term_caps()` capability substitution rules and `handle_escape()` half-line motion emulation. `-i` bypasses live attribute switching and emits annotation lines instead.

