## `sources/desktop/gnome-control-center/po/hu.po` (CHUNK `00001/00002`)

**Purpose**
- Hungarian (`hu`) gettext catalog for `gnome-control-center`.
- Maps English UI strings (`msgid`) to Hungarian translations (`msgstr`) across many GNOME Settings panels (Applications, Network, Privacy, Power, Printers, System, etc.).
- This chunk is the first half of the file and ends mid-entry, so analysis is partial.

**Important symbols/configuration**
- Header metadata defines localization behavior:
  - `Project-Id-Version: gnome-control-center master`
  - `POT-Creation-Date: 2026-03-04`
  - `PO-Revision-Date: 2026-03-08`
  - `Language: hu`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO constructs present:
  - `msgid` / `msgstr`
  - plural pairs: `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - contextual keys: `msgctxt`
  - source references: `#:` to `.blp`, `.c`, `.ui`, `.desktop.in`, `.policy.in`
  - translator notes/comments (`Translators:` / `TRANSLATORS:`).
- High-sensitivity string patterns:
  - printf-style placeholders (`%s`, `%d`, `%u`, `%1$s`, `%.2lf`)
  - mnemonic markers (`_`) for keyboard accelerators
  - markup/escaped content (`<b>`, `<a href=...>`, `&amp;`, `\n`).

**Dependencies**
- Depends on gettext/i18n pipeline and GNOME build/runtime loading of locale catalogs.
- Tightly coupled to upstream source string keys from GNOME Control Center UI/code files referenced in `#:` lines.
- Correctness depends on placeholder, markup, and accelerator compatibility with calling C/UI code.

**Integration role**
- Provides end-user Hungarian text for almost all major Settings surfaces.
- Central i18n layer bridging:
  - Blueprint/UI templates (`.blp`, `.ui`)
  - C logic and status/error messages
  - desktop metadata/search keywords (`.desktop.in`)
  - policy/auth prompts (`.policy.in`).

**Risks**
- Placeholder mismatch risk (crashes or malformed runtime strings if `%` specifiers diverge).
- Mnemonic conflicts/omissions (`_`) can break or duplicate shortcuts in dialogs.
- Markup or entity errors can cause rendering issues or literal tag display.
- Terminology consistency risk across panels (same concept translated differently).
- Chunk ends abruptly in fingerprint-daemon message, so full-file validation is not possible from this partial view.

**Study notes**
- For review/QA, prioritize automated checks:
  - `msgfmt --check --check-format` on full file.
- Manual audit focus:
  - placeholder parity between `msgid` and `msgstr`
  - accelerator uniqueness in same dialog scope
  - XML/markup balance in translated strings
  - plural forms applied correctly for Hungarian rules.

