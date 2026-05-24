## `sources/base-system/util-linux/po-man/cs.po` (chunk `c0685d2b55f3-00006-of-00006`)

### Purpose
This chunk is a **GNU gettext PO catalog segment** for Czech manpage translations in util-linux.  
It maps English manpage source strings (`msgid`) to Czech translations (`msgstr`) for many manuals.

### Important symbols / configuration
- `msgid` / `msgstr`: source text vs translated text.
- Many entries are `msgstr ""` (currently untranslated in this segment).
- `#, fuzzy`: translation marked as uncertain/outdated after source changes.
- `#, no-wrap`: preserve exact line wrapping in output.
- `#:` references (for example `../term-utils/agetty.8.adoc:...`) map each string to upstream AsciiDoc manpage sources.
- Includes escaped markup and placeholders that must stay intact:
  - AsciiDoc emphasis (`*...*`, `_..._`)
  - escape sequences (`\\n`, `\\u`, `\\4{iface}`, etc.)
  - CLI option literals (`--foo`, `-x`)
  - manpage cross refs (`*login*(1)`, `*termios*(3)`).

### Dependencies
- Depends on upstream util-linux manpage `.adoc` content and line mapping.
- Processed by gettext tooling (`msgmerge`/`msgfmt`) in documentation localization pipeline.
- Semantic correctness depends on manpage consumers preserving literal option names, escapes, and format tokens.

### Integration role
This file is part of the repository’s **localized documentation layer** (not runtime logic).  
It affects generated Czech manpages/help text for:
- `term-utils` (`agetty`, `mesg`, `script*`, `setterm`, `wall`, `write`)
- `text-utils` (`col*`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`, `bits`)
- `liblastlog2` and `pam_lastlog2` manpages.

### Risks
- High untranslated volume (`msgstr ""`) means fallback to English or incomplete Czech docs.
- `fuzzy` entries can silently ship stale/incorrect option descriptions.
- Any mistranslation of security-sensitive text (`agetty --login-options`, `script` input logging, `scriptlive` execution warning, PAM return codes) may cause unsafe admin usage.
- Breaking markup/placeholders/options in translation can corrupt rendered manpages or command examples.

### Study notes
- This chunk starts mid-string and is the tail of the PO file; context before this chunk is missing.
- Content is heavily option-dense; reviewers should prioritize:
  1. option semantics and defaults,
  2. security warnings,
  3. literal token fidelity (`--`, `\u`, `%d`, escape codes).
- Obsolete entries (`#~`) appear at the end, indicating historical strings retained for translator reference.
