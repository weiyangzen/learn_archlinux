## CHUNK: `sources/desktop/gnome-control-center/po/my.po` (bytes `0-262144`)

### Purpose
Burmese (`my`) localization catalog for `gnome-control-center`, mapping English UI/source strings (`msgid`) to Burmese translations (`msgstr`) across many Settings panels (Applications, Network, Power, Privacy, Printers, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2023-11-25`
  - `PO-Revision-Date: 2024-02-01`
  - `Language: my`
  - `Plural-Forms: nplurals=1; plural=0;`
- Core gettext constructs present:
  - `msgid` / `msgstr`
  - plural forms: `msgid_plural` + `msgstr[0]`
  - context keys: `msgctxt` (disambiguation by UI domain)
  - source refs (`#:`) to `.c`, `.ui`, `.desktop.in`, `.policy.in`, XML shortcut definitions.
- UI-sensitive content appears frequently:
  - mnemonic markers (`_Open`, `_Cancel`, etc.)
  - inline markup (`<b>`, `<a href=...>`)
  - format specifiers (`%s`, `%d`, `%u`, `%1$s`).

### Dependencies
- GNU gettext toolchain and GNOME i18n pipeline (`po`/`msgfmt`/domain loading).
- Tight coupling to upstream source/UI files listed in references.
- Runtime dependency on locale selection (`my`) in GNOME session/settings.

### Integration role
This file is a cross-panel localization layer for GNOME Settings, enabling Burmese UX text in:
- Panel labels/descriptions
- Dialog actions/errors
- Security/privacy guidance
- Networking, power, printer, and accessibility flows.

### Risks / quality concerns
- Placeholder and markup integrity risks:
  - Format placeholders and XML/HTML tags must remain exact.
  - Mnemonic underscores can collide or be misplaced.
- Terminology consistency risk:
  - Mixed transliteration/translation styles across technical terms (e.g., VPN/WireGuard/security terms).
- Potential wording/typo issues visible in sample strings; requires linguistic QA and functional UI review.
- Very broad surface area: one catalog impacts many settings panels, increasing regression blast radius.

### Study notes
- Validate mechanically with `msgfmt -c` (format/tag/placeholder checks).
- Run accelerator conflict checks in GTK UI where possible.
- Compare against upstream `.pot` for fuzzy/missing/obsolete entries.
- In chunk 2, focus on whether late-file entries keep the same placeholder/tag discipline and terminology consistency.
