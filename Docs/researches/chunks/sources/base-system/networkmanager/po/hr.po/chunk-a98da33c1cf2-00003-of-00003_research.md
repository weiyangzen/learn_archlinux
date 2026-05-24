## `sources/base-system/networkmanager/po/hr.po` (chunk `00003/00003`)

### Purpose
Croatian (`hr`) gettext catalog for NetworkManager user-facing strings, mainly `nmcli` and `nmtui` UI/CLI text. This chunk is the later portion of the catalog, covering command help, errors, connection editing flows, protocol labels, and many network-type-specific UI terms.

### Important symbols / configuration
- `msgid` / `msgstr`: source English string to Croatian translation.
- Source refs like `#: src/nmcli/nmcli.c:243` map each string back to C sources.
- `msgctxt` is used to disambiguate same words in different contexts (e.g., Wi-Fi, seconds, overview).
- Pluralization appears via `msgid_plural` + `msgstr[0..2]` (Croatian has 3 plural forms).
- Obsolete strings are prefixed with `#~`; kept for history, not active at runtime.
- At least one untranslated entry is visible: `msgid "Fwmark"` has empty `msgstr ""`.

### Dependencies
- Gettext toolchain/runtime (`msgfmt`, locale loading) and NetworkManager i18n hooks.
- Depends on string keys emitted by `nmcli`/`nmtui` source; correctness is tightly coupled to upstream `msgid` stability.

### Integration role
- Loaded when system/user locale is Croatian.
- Affects operator-facing output for:
  - CLI usage/help and validation errors (`nmcli`).
  - Interactive TUI labels, actions, dialogs, and network security/settings terminology (`nmtui`).
- No business logic; purely presentation/localization layer.

### Risks
- Translation quality issues can mislead users in operational contexts (network/security settings).
- Partial untranslated terms (`Fwmark`) reduce UI consistency.
- Terminology drift vs upstream features (WireGuard/WPA3/etc.) can create confusion.
- Obsolete `#~` blocks are large; maintainers may mistakenly edit inactive entries.

### Study notes
- Prioritize review of high-impact strings: authentication, routing, activation/deactivation, deletion confirmation.
- Run `msgfmt --check` and translation QA (`msgattrib`/`msgcmp`) to catch format/plural/context issues.
- Compare key terms with current upstream glossary for consistency (especially VPN/Wi-Fi security and WireGuard terms).

