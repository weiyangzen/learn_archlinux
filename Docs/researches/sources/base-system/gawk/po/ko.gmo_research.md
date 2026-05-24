# Research: sources/base-system/gawk/po/ko.gmo

Source group: `group-002154-ce8ec6806707`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/po/ka.gmo`
- **Purpose:** Compiled Georgian gettext catalog (`.gmo`) for gawk runtime localization.
- **Important symbols/config:** Embedded catalog header shows `Project-Id-Version: gawk 5.3.66`, `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`, UTF-8 encoding, Poedit generator metadata.
- **Dependencies:** Consumed by GNU `gettext`/`libintl`; produced from `ka.po` via `msgfmt` during build/package steps.
- **Integration role:** Provides Georgian translations for parser/runtime/debugger/help strings in gawk (errors, warnings, debugger commands, CLI help).
- **Risks:** Binary catalogs are hard to review directly; placeholder correctness (`%s`, `%d`, `%ld`, etc.) and translation completeness must be validated against source `.po`.
- **Observed signals:** Dump contains both msgids and Georgian msgstrs, indicating normal compiled MO layout with string table + metadata.
- **Study notes:** Validate with `msgunfmt ka.gmo` and `msgfmt --check --check-format ka.po`; compare against upstream POT for stale/missing entries.

### `sources/base-system/gawk/po/ka.po`
- **Purpose:** Source Georgian translation file for gawk messages; authoritative editable localization source.
- **Important symbols/config:** Header includes `POT-Creation-Date: 2026-02-10`, `PO-Revision-Date: 2026-04-16`, `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`, UTF-8, translator/team metadata.
- **Dependencies:** Built into `ka.gmo` by `msgfmt`; references gawk source locations (`array.c`, `awkgram.y`, `debug.c`, etc.) to map msgids to code.
- **Integration role:** Drives Georgian UX for runtime diagnostics, debugger output, option/help text, extension errors, and POSIX/gawk compatibility warnings.
- **Risks:** Multiple entries remain untranslated (`msgstr ""`), so Georgian users will see English fallback for those strings. There are also signs of potential string-quality/consistency issues (terminology and some likely typo-level mismatches).
- **Format-safety concern:** Many entries are `#, c-format`; placeholder/order mismatches can cause runtime format issues if not checked.
- **Study notes:** Run `msgfmt --check-format --statistics ka.po`; prioritize filling empty `msgstr` entries and reviewing high-impact diagnostics/help strings first.

### `sources/base-system/gawk/po/ko.gmo`
- **Purpose:** Compiled Korean gettext catalog for gawk runtime localization.
- **Important symbols/config:** Embedded metadata shows `Project-Id-Version: gawk 5.3.66`, `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`, UTF-8, `PO-Revision-Date: 2026-02-12`.
- **Dependencies:** Runtime dependency is GNU `gettext`/`libintl`; build dependency is `msgfmt` compiling from `ko.po` (not shown here, but implied by `.gmo` format and metadata).
- **Integration role:** Supplies Korean translations across gawk parser/runtime/debugger/help paths, including extensive CLI and error corpus.
- **Risks:** As a binary artifact, direct diff/review is noisy; correctness of format placeholders and translation nuance should be validated at `.po` source level.
- **Observed signals:** Catalog appears broad/near-complete from dense Korean msgstr coverage in dump; includes both canonical English msgids and localized strings.
- **Study notes:** Use `msgunfmt ko.gmo` for readable auditing; run automated format checks and optional glossary consistency checks for debugger/CLI terminology.

