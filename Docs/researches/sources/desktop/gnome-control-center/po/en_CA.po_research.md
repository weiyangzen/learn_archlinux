# Research: sources/desktop/gnome-control-center/po/en_CA.po

Source group: `group-010166-96901e78475b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/en_CA.po`

- **Purpose:** Canadian English localization catalog for `gnome-control-center` (GNOME 2 era). It mostly preserves source English while applying locale preferences (`colour`, `dialogue`, punctuation/style).
- **Important symbols/configuration:**
  - PO header: `Language: en_CA`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Many `#, c-format` entries with `%s/%d/%u` placeholders.
  - UI accelerator markers via `_` in labels (`_Open`, `Change Passwo_rd...`).
  - References span many subsystems (`capplets/*`, `gnome-settings-daemon/*`, `schemas/*`, `typing-break/*`, `vfs-methods/*`).
- **Dependencies:** GNU gettext toolchain, msgfmt validation, and string extraction from C/Glade/schema sources noted in `#:` comments.
- **Integration role:** Provides locale-specific strings at runtime for the control-center domain; affects visible UI text, warnings, dialogs, and schema descriptions.
- **Risks:**
  - Placeholder/format drift (`c-format`) can break runtime formatting if mismatched.
  - Underscore accelerator collisions can create conflicting mnemonics.
  - Markup-bearing strings (`<b>`, `<small>`) must remain structurally valid.
  - This file is dated (POT 2006), so terminology may diverge from newer GNOME panels.
- **Study notes:** Treat this as legacy GNOME 2 localization coverage; useful for historical string mapping and compatibility checks, less useful for modern panel wording.

## FILE: `sources/desktop/gnome-control-center/po/et.po`

- **Purpose:** Estonian localization for a newer `gnome-control-center` generation (header dates 2014), covering modern panels (network, power, privacy, online accounts, users, wacom, etc.).
- **Important symbols/configuration:**
  - PO header: `Language: et`, `Plural-Forms: nplurals=2; plural=(n!=1);`, `X-Generator: Poedit 1.5.4`.
  - Heavy use of `msgctxt` (disambiguation: e.g., `background, style`, `printer state`, `Password hint`).
  - Format-sensitive entries: `#, c-format`, `%s/%d/%i`, and date/time formats (`%e %B %Y`, `%R`, `UTC%:::z`).
  - Contains obsolete translations prefixed with `#~` (historical/deleted strings retained in file).
- **Dependencies:** gettext/msgfmt, GNOME i18n extraction pipeline, and upstream source identifiers across many control-center modules.
- **Integration role:** Main locale payload for Estonian UI/UX text, including accessibility, security prompts, networking, printer state, and account management flows.
- **Risks:**
  - Context-sensitive strings can be mistranslated if `msgctxt` is ignored.
  - Format/date/time tokens are fragile; incorrect edits can break rendering.
  - Obsolete `#~` entries can confuse manual maintenance if mistaken for active strings.
  - High-density security/authentication messaging requires terminology consistency.
- **Study notes:** This file is suitable for modern GNOME control-center behavior analysis; prioritize checking placeholder integrity, mnemonic uniqueness, and context consistency when reviewing changes.

