## CHUNK Notes: `sources/base-system/networkmanager/po/eo.po` (chunk-cce69298bd3c-00002-of-00002)

**Purpose**
- Esperanto gettext catalog entries for NetworkManager user-facing text.
- This chunk is the latter half of the file and covers long-form property documentation plus many `nmcli`/`nmtui` CLI and TUI strings.

**Important symbols/configuration observed**
- Standard PO structure: `#: source-ref`, `msgid`, `msgstr`.
- `#, fuzzy` markers appear frequently, indicating tentative/outdated translations.
- `msgstr ""` appears for many entries, meaning untranslated strings (fallback to source language at runtime).
- Obsolete entries are present with `#~`, showing historical strings retained for translator context.
- Source-reference coverage is broad: `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`.

**Dependencies**
- Depends on GNU gettext PO/MO pipeline and NetworkManager i18n loading.
- Tightly coupled to upstream message IDs from NetworkManager source; any `msgid` change invalidates prior translation match.
- Large blocks come from command help/man-style strings (`nmcli connection/device/general/...`) and settings descriptions.

**Integration role**
- Provides Esperanto localization for:
- Network setting/property docs (VPN, VXLAN, WireGuard, Wi‑Fi security, MAC randomization, routing, hostname policy).
- Interactive `nmcli` editor prompts, errors, warnings, and command usage text.
- `nmtui` labels/buttons/forms (connection edit, Wi‑Fi, bridge/bond/team, IP config, hostname, WireGuard peer UI).

**Risks**
- High untranslated surface in this chunk can yield mixed-language UX.
- `fuzzy` entries can ship stale or semantically wrong text if not reviewed.
- Networking/security terminology is dense; mistranslation can cause misconfiguration (WEP/WPA/PMF/FILS/WireGuard route behavior).
- Consistency risk across interfaces (`nmcli` vs `nmtui`) due to repeated terms with variant translations.

**Study notes**
- Prioritize reviewing untranslated and `fuzzy` entries in high-impact flows: connection activation, Wi‑Fi onboarding, VPN/WireGuard, destructive actions.
- Validate long usage/help blocks carefully; formatting/newlines and placeholders (`%s`, `%d`, plural forms) must remain exact.
- Keep an eye on deprecated text and legacy protocols (WiMAX, WEP, LEAP) to avoid spending effort on low-value strings unless required by scope.
