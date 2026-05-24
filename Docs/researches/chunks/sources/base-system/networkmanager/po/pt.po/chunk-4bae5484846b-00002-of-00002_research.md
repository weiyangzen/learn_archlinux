## `sources/base-system/networkmanager/po/pt.po` (chunk `00002-of-00002`)

- **Purpose**
  - Portuguese gettext catalog for NetworkManager user-facing text.
  - This chunk is dominated by `msgid` entries from `settings-docs.h.in` (property documentation) plus `nm-online`, `nmcli`, and `nmtui` CLI/TUI help, prompts, statuses, and errors.

- **Important symbols / configuration**
  - Standard gettext constructs: `msgid`, `msgstr`, `msgid_plural`, `msgctxt`.
  - Source mapping comments (`#: src/...`) tie each string to specific C sources.
  - Format-sensitive markers appear: `#, c-format` and `#, fuzzy`.
  - Many entries in this chunk have empty `msgstr` (not translated yet); some fuzzy mappings are present.

- **Dependencies**
  - Gettext i18n pipeline (`po` catalog compilation and runtime lookup).
  - Upstream string emitters in:
    - `src/libnmc-setting/settings-docs.h.in`
    - `src/nm-online/*.c`
    - `src/nmcli/*.c`
    - `src/nmtui/*.c`
  - Runtime consumers are NetworkManager CLI tools and TUI screens.

- **Integration role**
  - Provides localized UX for:
    - Connection property docs (MAC randomization, WireGuard, Wi‑Fi security/options, hostname policy, etc.).
    - `nmcli` command usage/help text, validation errors, activation/deactivation feedback.
    - `nmtui` labels, menus, dialogs, and connection editor fields.

- **Risks**
  - Large untranslated surface (`msgstr ""`) likely causes fallback to English and inconsistent UX.
  - `fuzzy` entries can be semantically wrong (example in chunk: “Connecting” mapped to VPN-related text).
  - `c-format` strings require exact placeholder preservation (`%s`, `%d`, `%u`, positional formats); translation mistakes can break output or cause runtime format issues.
  - Long technical help strings are high-churn; drift from source can make localized docs inaccurate.

- **Study notes**
  - Prioritize review of:
    - `#, c-format` + plural/context entries first (highest breakage risk).
    - Security/networking semantics (WPA/WEP/OWE/PMF/FILS, MAC policies, WireGuard routing/fwmark) for terminology consistency.
    - `nmcli` usage blocks, since they are frequently copied into scripts/docs and must stay precise.
  - This chunk appears to be the “operations/help/UI text” heavy half of the file rather than low-level daemon logs.
