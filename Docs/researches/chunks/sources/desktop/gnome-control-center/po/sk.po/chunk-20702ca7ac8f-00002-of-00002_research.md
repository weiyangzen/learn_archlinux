## CHUNK Notes: `sources/desktop/gnome-control-center/po/sk.po` (bytes `262144-462746`)

### Purpose
This chunk is part of the Slovak (`sk`) gettext catalog for GNOME Control Center. It localizes user-facing strings across multiple panels and dialogs, including remote access, users/accounts, accessibility, Wacom, wellbeing, WWAN/mobile network, and shell metadata/help text.

### Important symbols/configuration
- `msgid` / `msgstr`: source English string to Slovak translation mapping.
- `msgctxt`: disambiguates same English text in different UI contexts (for example password mode, shortcuts dialog, network mode).
- `msgid_plural` + `msgstr[0..2]`: Slovak plural handling appears in multiple entries (tries left, pixel(s), output/input counts).
- `#, c-format`: format placeholders must remain structurally correct (`%s`, `%d`, `%u`, `%ld`, positional `%1$u`).
- `#:` source references map each string to concrete code/UI files (`.blp`, `.c`, `.desktop.in`, `.policy.in.in`, `.gschema.xml`).
- Many `#~` entries at the end are obsolete translations retained for history and should not be treated as active runtime strings.

### Dependencies
- GNU gettext toolchain (`po` processing, merge/update/compile).
- GNOME Control Center modules referenced by path:
  - `panels/system/*` (remote desktop/SSH/users)
  - `panels/universal-access/*`
  - `panels/wacom/*`
  - `panels/wellbeing/*`
  - `panels/wwan/*`
  - `shell/*`
  - `subprojects/gvc/*`
- Polkit policy strings (`*.policy.in.in`) and desktop/appstream metadata are also localized here.

### Integration role
This file is the localization boundary between core GNOME Settings code and Slovak UI output. Any change in panel source strings, placeholders, or context must be reflected here to keep GNOME Settings fully localized and semantically accurate.

### Risks
- Placeholder breakage risk in `c-format` strings (runtime format errors or incorrect text rendering).
- Accelerator conflicts from `_` mnemonics in translated labels/buttons.
- Plural-form correctness risk (Slovak uses 3 plural forms; index/grammar mismatches can produce wrong UI text).
- Consistency drift across similar security/account strings (password, fingerprint, domain login, SIM lock).
- Obsolete `#~` entries can mislead reviewers if mistaken for active strings.

### Study notes
- This chunk heavily covers security-sensitive and UX-critical flows (remote login, account auth, fingerprint enrollment, SIM unlock), so translation precision matters.
- Accessibility text is extensive; terminology consistency is important for assistive-feature discoverability.
- WWAN section has large enumerations of network mode labels; good candidate for consistency checks against generated option lists.
- Because this is only chunk `00002-of-00002`, global PO header settings (for example full metadata/plural header) are not visible in this view and should be checked in the full file when validating catalog integrity.
