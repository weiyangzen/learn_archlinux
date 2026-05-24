# Research: sources/base-system/gawk/po/pl.gmo

Source group: `group-002157-0126c5b7fb0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/po/pl.gmo`

**Purpose**
- Compiled GNU gettext catalog for Polish (`pl`) translations of gawk messages.
- Runtime-facing artifact (machine object catalog), not source-editable like `.po`.

**Important symbols/configuration**
- Contains gettext header metadata (project/version, translator/team, charset UTF-8, plural rule with `nplurals=3`).
- Encodes a large set of gawk UI/CLI/debug/error strings with printf-style placeholders (`%s`, `%d`, `%ld`, `%.*s`, `%Rg`, `%Zd`, etc.).
- Includes option/help text (`--posix`, `--csv`, `--sandbox`, debugger commands, profiling/debug output labels).

**Dependencies**
- Produced from translation source catalogs (notably `pl.po`) via gettext tooling (`msgfmt` pipeline).
- Consumed by gawk internationalization layer (gettext/libintl), keyed by original English `msgid`.

**Integration role**
- Ships localized runtime messages for Polish users across parser, evaluator, debugger, I/O, extensions, MPFR, and regex subsystems.
- Acts as the executable translation index used when locale resolves to Polish.

**Risks**
- Binary artifact is hard to review directly; translation/placeholder regressions are difficult to spot without source `.po`.
- Any drift from current POT/msgids can silently fall back to English at runtime.
- Format-string mismatch risk exists if `%` specifiers diverge from source expectations.

**Study notes**
- Treat as generated build output; validate via `msgfmt --check-format` against `pl.po`.
- Review missing/fuzzy coverage at `.po` layer, not in `.gmo`.



## `sources/base-system/gawk/po/pl.po`

**Purpose**
- Human-maintained Polish translation source catalog for gawk 5.3.66.
- Maps English `msgid` messages to Polish `msgstr` across nearly all subsystems.

**Important symbols/configuration**
- Header defines locale and behavior: `Language: pl`, UTF-8 encoding, and Polish plural rule:
  - `nplurals=3; plural=(n==1 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);`
- Rich source mapping (`#:`) ties entries to exact gawk files (e.g., `awkgram.y`, `builtin.c`, `debug.c`, `io.c`, `main.c`, `printf.c`, `support/*`).
- Many `c-format` entries require strict placeholder parity with upstream strings.
- Includes translator-maintenance signals (e.g., `# FIXME: ngettext`), indicating known follow-up areas.

**Dependencies**
- Depends on upstream POT extraction from gawk source and gettext toolchain for compilation to `.gmo`.
- Depends on gawk source stability: changed msgids in code invalidate prior translations.

**Integration role**
- Primary localization source for Polish; compiled into `pl.gmo` for runtime use.
- Affects user-visible output for command help, diagnostics, debugger interaction, runtime warnings/errors, and extension messages.

**Risks**
- `PO-Revision-Date` predates `POT-Creation-Date`, suggesting potential staleness against latest extracted template.
- Placeholder safety is critical; any mismatch can break formatting or produce incorrect diagnostics.
- Terminology consistency risks across very large surface area (debugger terms, parser errors, I/O semantics).

**Study notes**
- Run gettext QA checks (`msgfmt --check --check-format`) and compare against current POT for untranslated/fuzzy entries.
- Prioritize review of high-frequency/critical paths: option parsing, parser errors, debugger commands, and format-heavy messages.
- Verify consistency of specialized terminology (`sandbox`, `breakpoint/watchpoint`, `namespace`, `two-way pipe`) across modules.

