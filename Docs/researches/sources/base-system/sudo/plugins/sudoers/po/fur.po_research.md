# Research: sources/base-system/sudo/plugins/sudoers/po/fur.po

Source group: `group-008341-30a6c32548a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/fur.po`

- **Purpose**
  - Friulian (`fur`) gettext catalog for `sudoers` messages (policy, parsing, logging, TLS/logsrvd, auth backends, visudo/sudoreplay/cvtsudoers).
  - Acts as the editable source localization file (`.po`) before compilation to `.mo`.

- **Important symbols / configuration**
  - Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Source references (`#:`) map each msgid to originating C/Lex/Yacc files.
  - Format-sensitive entries marked `#, c-format` require strict placeholder preservation (`%s`, `%d`, `%zu`, `%m`, etc.).
  - Contains pluralized entries (`msgid` / `msgid_plural`) and obsolete entries (`#~`).

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, `msgmerge`) and sudo i18n loading via locale.
  - Tight coupling to upstream msgids from many sudo components (`plugins/sudoers/*`, `logsrvd/*`, `lib/eventlog/*`, parser files).

- **Integration role**
  - Provides runtime localized UI/error/audit text for Friulian users when locale resolves to `fur`.
  - Any upstream msgid changes require catalog refresh/merge to keep coverage.

- **Risks**
  - Multiple visible empty `msgstr ""` entries indicate untranslated strings; runtime will fall back to English for those.
  - Placeholder mismatch risk in `c-format` strings can cause runtime formatting errors or broken diagnostics.
  - Security-critical wording (auth/TLS/audit failures) must stay precise; weak translation can mislead operators.

- **Study notes**
  - Run `msgfmt --check-format` and translation completeness checks.
  - Audit untranslated entries and high-impact strings first (password prompts, denial/audit/TLS errors).
  - Compare against current POT version for drift (header shows `sudoers-1.9.16b1` with a later POT date).

---

## FILE: `sources/base-system/sudo/plugins/sudoers/po/hr.mo`

- **Purpose**
  - Compiled Croatian gettext catalog (`.mo`) for sudoers; machine-consumable runtime artifact.

- **Important symbols / configuration**
  - Binary MO structure (magic/header + string tables) is visible as non-text bytes followed by embedded msgids/msgstrs.
  - Embedded metadata shows Croatian locale and plural rule:
    - `Language: hr`
    - `Plural-Forms: nplurals=3; ...`
    - `Project-Id-Version: sudoers-1.9.18b1`
  - Includes extensive translated sudoers/logsrvd/auth/CLI help strings.

- **Dependencies**
  - Loaded by gettext/libintl at runtime; typically produced from corresponding `hr.po` using `msgfmt`.
  - Depends on exact msgid identity from sudo build.

- **Integration role**
  - This is the deployed localization payload used directly by sudo at runtime for `hr` locale.
  - Unlike `.po`, it is not intended for manual editing or human diff review.

- **Risks**
  - Binary artifacts are hard to review in code diffs; translation regressions can hide until runtime.
  - If `.mo` is stale relative to source `.po`/POT, users may get missing or outdated translations.
  - Some embedded help text appears to retain English fragments or possible option-name typos in translation strings; should be validated against source PO.

- **Study notes**
  - Verify provenance: regenerate `.mo` from `hr.po` and compare checksums.
  - Use `msgunfmt` to inspect full textual catalog for QA/review.
  - Run functional locale smoke tests (`visudo`, `sudo -l`, auth failure paths, logsrvd errors) to confirm plural forms and placeholder correctness.

