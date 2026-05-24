# Research: sources/base-system/gawk/po/boldquot.sed

Source group: `group-002144-38e38b540f86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/po/bg.po`
**Purpose**
- Bulgarian localization catalog for GNU `gawk` runtime/compiler/debugger messages.
- Maps English source strings (`msgid`) to Bulgarian translations (`msgstr`) across parser, evaluator, I/O, debugger, extensions, and CLI help.

**Important symbols/config**
- Standard PO header metadata: `Project-Id-Version`, revision dates, translator/team, charset UTF-8.
- Plural logic: `Plural-Forms: nplurals=2; plural=(n != 1);` (Bulgarian rule for singular vs non-singular).
- `#, c-format` markers indicate printf-style placeholder validation is required.
- Source references (`#: file.c:line`) tie each string to concrete code locations.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- Tight coupling to gawk source messages in many units (`awkgram.y`, `builtin.c`, `debug.c`, `io.c`, etc.).
- Build/install step likely compiles this PO into binary MO for `bg` locale.

**Integration role**
- User-facing diagnostics/help in Bulgarian for nearly all execution paths: syntax/runtime errors, warnings, sandbox constraints, debugger UX, extension API failures, option usage text.
- Acts as a compatibility layer for translated developer/operator workflows (especially debugger command help and fatal diagnostics).

**Risks**
- **Format-string drift risk**: `c-format` entries must preserve placeholders/order/types exactly.
- **Semantic drift risk**: some translations appear polarity-shifted or awkward (example patterns like “received non-numeric argument” translated as if non-numeric were expected).
- **Potential placeholder mismatch** in at least one visible case:
  - `msgid`: `duplicate 'default' detected in switch body`
  - `msgstr` includes trailing `: %s` though source has no `%s`.
- Very large catalog increases chance of stale strings after upstream message churn.

**Study notes**
- Validate with `msgfmt --check --check-format`.
- Run placeholder diff checks (`msgid` vs `msgstr`) for `%` tokens.
- Prioritize review of high-impact diagnostics (fatal/error/warning prefixes, debugger command help, CLI usage blocks) where mistranslation can mislead operations.

---

### `sources/base-system/gawk/po/boldquot.sed`
**Purpose**
- Post-processing sed script to transform ASCII quotes/backquotes into typographic quotes and add bold ANSI styling around quoted segments.

**Important symbols/config**
- Regex replacements for:
  - `"`…`"` → `“…”`
  - `` `…' `` / `'…'` patterns → `‘…’`
- Cleanup rule: `s/“”/""/g` to avoid empty-quote corruption.
- Styling rules insert literal ANSI escapes (`ESC[1m` / `ESC[0m`) around opening/closing curly quotes.

**Dependencies**
- `sed` with POSIX BRE capture groups `\(...\)`.
- UTF-8-capable environment for curly quotes.
- Terminal/consumer that interprets ANSI control sequences.

**Integration role**
- Likely formatting stage in localization/display pipeline to improve readability of quoted tokens in messages (human-facing CLI output, docs, or generated text artifacts).

**Risks**
- Embedded raw ESC bytes are hard to see/review and can break non-ANSI consumers (logs, plain files, CI diffs).
- Regex patterns are simple and may mis-handle nested/escaped quotes.
- Locale/encoding portability risk if output is consumed outside UTF-8 contexts.

**Study notes**
- Keep a visible/escaped copy for maintainability (e.g., `\x1b` documented equivalent).
- Add fixture-based tests with representative strings (nested quotes, unmatched quotes, empty quotes, already formatted text).
- Verify behavior on both GNU and BSD sed if portability matters.

