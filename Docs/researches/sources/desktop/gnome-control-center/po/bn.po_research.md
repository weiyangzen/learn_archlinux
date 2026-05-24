# Research: sources/desktop/gnome-control-center/po/bn.po

Source group: `group-010159-9d43767f7dc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/bn.po`

- **Purpose**
  - Bengali (`bn`) gettext catalog for GNOME Control Center UI strings.
  - Localizes labels, errors, dialogs, panel metadata/keywords, and legacy strings across many control-center modules (network, display, users, sound, power, etc.).

- **Important symbols and configuration**
  - Standard PO structure: `msgid` (source), `msgstr` (translation), with source refs via `#:` to C/UI/XML files.
  - Header metadata defines translation behavior and provenance:
    - `Language: bn`, `Content-Type: UTF-8`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
    - Revision timestamps/translators and generator (`Translate Toolkit 1.3.0`).
  - Uses advanced gettext features:
    - `msgctxt` for disambiguation (e.g., printer state, password strength, contrast context).
    - `msgid_plural` + `msgstr[0/1]` for plural forms.
    - `c-format` strings with placeholders (`%s`, `%d`, `%u`, `%.1f`).
    - Mnemonic accelerators (`_`) in many UI strings.
  - Contains many obsolete entries prefixed with `#~` (historical/removed strings).

- **Dependencies**
  - Gettext toolchain/runtime (`libintl`) for loading `.mo` compiled from this `.po`.
  - GNOME control-center source domains and panel UI definitions referenced by path comments.
  - Build/i18n tooling that extracts POT and merges updates into this PO.

- **Integration role**
  - Acts as locale resource for Bengali users when GNOME session locale is `bn`.
  - Tightly coupled to UI keys in control-center code; string identity and format placeholders must match source exactly.
  - Also powers search/discovery keywords in `.desktop` panel metadata via translated keyword lists.

- **Risks / maintenance concerns**
  - **Format-string safety risk:** any mismatch in `%` placeholders or ordering can break runtime formatting.
  - **Accelerator collisions/usability:** translated `_` mnemonics may conflict or be awkward in Bengali UI.
  - **Context-sensitive ambiguity:** same English source with different meanings requires preserving `msgctxt`.
  - **Staleness risk:** file is dated around 2011; likely diverges from modern GNOME strings and terminology.
  - **Quality consistency issues:** mixed translation quality, occasional awkward phrasing/spacing, and untranslated or partially translated legacy segments.
  - **Obsolete-string noise:** large `#~` block increases review burden and can hide active issues.

- **Study notes**
  - Validate with `msgfmt --check` and placeholder-focused QA before shipping.
  - Review plural and numeric-language style consistency across active entries.
  - Audit translated keywords for discoverability in shell search.
  - Keep markup/escape fidelity (`<span>`, newlines, punctuation, Unicode multiplication sign) exactly aligned with source.
  - Separate active vs obsolete entries during analysis to avoid false findings.

