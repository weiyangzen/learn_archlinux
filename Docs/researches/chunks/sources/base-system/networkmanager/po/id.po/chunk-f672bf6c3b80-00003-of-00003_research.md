## `sources/base-system/networkmanager/po/id.po` (chunk `f672bf6c3b80-00003-of-00003`)

- **Purpose**
  - Indonesian (`id`) gettext catalog entries for NetworkManager CLI/TUI user-facing text.
  - This chunk is heavily focused on `nmcli`/`nmtui` help text, status labels, errors, prompts, and network type/configuration UI strings.

- **Important symbols/configuration**
  - Core gettext fields: `msgid`, `msgstr`, plus translator metadata markers like `#, fuzzy`, `#, c-format`, `msgctxt`, and plural blocks (`msgid_plural`, `msgstr[0/1]`).
  - Many strings are tied to specific source locations (`src/nmcli/*.c`, `src/nmtui/*.c`), including command usage text (`nmcli general`, `networking`, `radio`, `monitor`) and runtime errors.
  - Contains historical/obsolete translations marked `#~ msgid/#~ msgstr`, which are retained but inactive in runtime catalogs.

- **Dependencies**
  - Depends on gettext tooling and PO/MO compilation pipeline.
  - Semantically coupled to upstream source strings in `nmcli` and `nmtui`; any source `msgid` change invalidates translation matching.
  - `c-format` strings depend on placeholder integrity (`%s`, `%d`, `%lld`) between source and translation.

- **Integration role**
  - Provides localized Indonesian UX for NetworkManager command-line and text UI flows.
  - Supports both operational workflows (activation/deactivation, hostname, logging, reload flags) and interactive editors (Wi-Fi, WireGuard, VLAN, bond/bridge/team, IP config).

- **Risks observed in this chunk**
  - Multiple `#, fuzzy` entries indicate potentially stale/unreviewed translations.
  - A few untranslated or partially translated strings remain (for example empty `msgstr` on some newer WireGuard fields), causing mixed-language UI.
  - High risk of format/semantic drift in long help text blocks (usage syntax, option names, signal behavior), especially when English source changes.
  - Terminology inconsistency risk (`Networkmanager` vs `NetworkManager`, mixed technical borrowing) may reduce UI coherence.

- **Study notes**
  - Prioritize review of `fuzzy` and empty `msgstr` entries first; they are likely newest or most uncertain.
  - Validate all `c-format` entries with automated checks (`msgfmt --check-format`) to prevent runtime formatting errors.
  - Compare long help blocks against current upstream `msgid` to ensure option lists and behavior descriptions (e.g., `reload` flags) are still accurate.
  - Obsolete `#~` entries are useful for translation memory but should not be treated as active behavior.
