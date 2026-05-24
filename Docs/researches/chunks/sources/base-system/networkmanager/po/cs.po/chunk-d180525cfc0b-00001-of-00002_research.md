## Chunk Notes: `sources/base-system/networkmanager/po/cs.po` (partial, bytes `0-262144`)

### Purpose
- Czech gettext catalog for NetworkManager.
- Localizes user-facing text across daemon logs, CLI (`nmcli`), TUI (`nmtui`), policy prompts, validation errors, and crypto/auth flows.

### Important Symbols / Configuration
- PO header metadata is present and current to 2023 (`POT-Creation-Date: 2023-04-06`, `PO-Revision-Date: 2023-04-07`).
- Plural rule is explicitly defined for Czech: `nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`.
- Uses standard gettext markers:
  - `msgid` / `msgstr`
  - `msgctxt` (contextual disambiguation, e.g., connection fallback IDs, long device names)
  - `#, c-format` (format-string safety requirement)
  - `#, fuzzy` (translation uncertain/outdated)
- Source references (`#:`) map strings to many modules (`src/core`, `libnm-core`, `libnmc-*`, `nmcli`, `nmtui`, crypto backends).

### Dependencies
- Depends on GNU gettext tooling and runtime locale loading.
- Indirectly depends on all modules emitting translatable strings (`_()`, `N_()`, plural/context variants) in NetworkManager.
- Format-sensitive entries depend on argument parity with C format specifiers.

### Integration Role
- Central Czech localization layer for:
  - PolicyKit action prompts.
  - Connection/device type names.
  - Validation and parser errors (IP, VLAN, WireGuard, OVS, VPN, certs, etc.).
  - Secret prompts/authentication dialogs.
- Impacts user comprehension and operator troubleshooting in localized environments.

### Risks Observed in This Chunk
- Many `fuzzy` entries indicate potentially stale/incorrect wording.
- Multiple untranslated entries (`msgstr ""`) remain, especially newer/technical messages.
- Some translations appear semantically mismatched (likely legacy copy/paste drift), which can mislead debugging.
- High volume of `c-format` strings raises risk of placeholder/order mistakes during translation updates.

### Study Notes
- This is chunk `1/2`; file is incomplete in this view.
- Prioritize review of:
  - `fuzzy` + empty `msgstr` entries.
  - Security/authentication and policy messages first (highest UX/operational impact).
  - `c-format` entries for placeholder correctness.
- Run gettext QA checks (`msgfmt --check`) and targeted runtime spot checks in `nmcli`/`nmtui` for high-risk strings.
