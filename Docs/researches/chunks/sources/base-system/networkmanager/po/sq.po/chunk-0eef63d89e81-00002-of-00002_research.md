## `sources/base-system/networkmanager/po/sq.po` (chunk `0eef63d89e81-00002-of-00002`)

- **Purpose**
  - Albanian (`sq`) gettext catalog entries for NetworkManager user-facing text.
  - This chunk is dominated by long-form setting documentation (`settings-docs.h.in`) plus CLI/TUI strings from `nm-online`, `nmcli`, and `nmtui`.

- **Important symbols / configuration surfaced in this chunk**
  - Network settings docs for WireGuard (`ip4-auto-default-route`, `listen-port`, `peer-routes`, `private-key` flags), Wi-Fi (`band`, `bssid`, `hidden`, MAC randomization, PMF/FILS, WPA/WEP/OWE/SAE), WPAN, bond/veth, hostname policy.
  - `nmcli` command grammar/help text for `connection`, `device`, `general`, `networking`, `radio`, including argument contracts and error strings.
  - `nmtui` labels and menus for connection editing/activation and per-technology editors.
  - `#, fuzzy` markers indicate uncertain/outdated translations.
  - Many `msgstr ""` entries indicate untranslated strings in this segment.

- **Dependencies**
  - Generated from source message IDs in C files and docs templates (e.g., `src/nmcli/*.c`, `src/nmtui/*.c`, `src/libnmc-setting/settings-docs.h.in`).
  - Consumed by gettext/libintl at runtime via locale selection (`sq`).

- **Integration role**
  - Provides localized UX text across CLI (`nmcli`, `nm-online`) and TUI (`nmtui`) without changing logic.
  - Acts as a compatibility layer for translated help/error output while source code continues to emit canonical `msgid`s.

- **Risks**
  - High untranslated/fuzzy density likely causes English fallback and inconsistent Albanian UX.
  - Placeholder-sensitive strings (`%s`, `%d`, plural forms, escaped newlines) are fragile; mistranslation can break formatting or clarity.
  - Some messages are script-sensitive in practice (even when comments warn not to change source wording); translation quality can still affect user automation expectations in localized environments.
  - Security/network-policy docs are complex; inaccurate translation may lead to misconfiguration (routing, Wi-Fi auth, key handling).

- **Study notes**
  - Prioritize review of fuzzy/untranslated operational errors and command usage blocks first (highest user impact).
  - Validate format specifiers and plural handling (`msgid_plural` entries) before semantic polishing.
  - Treat settings-doc entries as technical docs translation: preserve enum names, property keys, and quoted literals exactly.
