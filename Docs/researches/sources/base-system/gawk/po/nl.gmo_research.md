# Research: sources/base-system/gawk/po/nl.gmo

Source group: `group-002156-197b95ae536b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/po/nl.gmo`

- **Purpose:** Compiled GNU gettext catalog (`.gmo`) for gawk’s Dutch (`nl`) localization, used at runtime for translated CLI/help/errors/debugger text.
- **Important symbols/config:**
  - Contains message catalog metadata visible in dump: `Project-Id-Version: gawk 5.0.64`, `Language: nl`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Includes a large set of translatable runtime strings (option help, parser/runtime errors, debugger UI messages).
- **Dependencies:** Generated from `nl.po` via gettext tooling (`msgfmt`); consumed by gawk through gettext/libintl locale loading.
- **Integration role:** Runtime artifact shipped with gawk locale files; maps English msgids to Dutch msgstr without requiring source `.po` parsing at execution time.
- **Risks:**
  - Binary format is not human-review-friendly; drift can occur if `.po` changes but `.gmo` is not regenerated.
  - Header/version metadata suggests potential lag vs newer source strings; missing entries fall back to English at runtime.
- **Study notes:** For deeper diff/validation, inspect with `msgunfmt` and compare against `nl.po` for fuzzy/untranslated coverage.

## FILE: `sources/base-system/gawk/po/nl.po`

- **Purpose:** Source translation catalog for gawk Dutch localization; authoritative editable file for message translations.
- **Important symbols/config:**
  - Standard PO header fields: language/team/translator, `Plural-Forms`, encoding, bug-report metadata.
  - Source references (`#: file:line`) tie strings to gawk subsystems (`awkgram.y`, `builtin.c`, `debug.c`, `io.c`, `main.c`, etc.).
  - Contains `#, fuzzy` markers and several empty `msgstr ""`, indicating incomplete or uncertain translations.
  - Includes obsolete history entries (`#~ msgid ...`) preserving prior strings.
- **Dependencies:** Maintained against POT template updates (`POT-Creation-Date: 2026-02-22` shown); compiled into `nl.gmo` by gettext tools.
- **Integration role:** Primary localization maintenance surface; translators update this file, build pipeline compiles it for runtime use.
- **Risks:**
  - `PO-Revision-Date` is older (2020) than POT creation date (2026), so catalog likely has stale/newly introduced untranslated strings.
  - Fuzzy entries can reduce translation quality/consistency if shipped without review.
  - Large error/debug string surface increases chance of partial localization in uncommon code paths.
- **Study notes:** Prioritize auditing `fuzzy` + empty `msgstr` entries, then regenerate `.gmo`; verify high-impact paths first (CLI help, fatal errors, debugger prompts).

