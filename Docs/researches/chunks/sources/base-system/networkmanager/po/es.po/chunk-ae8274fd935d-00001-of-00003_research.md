### `sources/base-system/networkmanager/po/es.po` (Chunk 1/3)

**Purpose**
- Spanish gettext catalog for NetworkManager user-facing text: polkit actions, daemon logs, validation errors, `nmcli`/`nmtui` prompts, device/connection type labels, and settings documentation strings.
- This chunk covers a very broad slice of runtime and CLI diagnostics, including newer domains like WireGuard, VRF, Wi‑Fi P2P, OVS, MPTCP-related messages.

**Important symbols / configuration**
- Standard PO header fields are present (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `Plural-Forms`).
- Uses gettext constructs: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, and many `#, fuzzy` markers.
- Source references (`#:`) map each string to concrete C sources and `.policy` files, making this file a cross-module localization index.
- Contains mixed translation provenance comments (manual + TM/auto-merged entries), indicating uneven quality/history.

**Dependencies**
- Depends on gettext toolchain semantics (format placeholders, plural rules, fuzzy handling).
- Depends on upstream string extraction from many NetworkManager components (`src/core`, `libnm-*`, `nmcli`, `nmtui`, policy XML templates).
- Runtime consumers include daemon logs, CLI output, interactive auth prompts, and policy authorization UI text.

**Integration role**
- Central i18n layer for Spanish across NetworkManager stack.
- A single translation file influences behavior visibility for admins/users in debugging, policy prompts, security/auth workflows, and connection setup UX.
- The chunk shows heavy coupling to validation logic: many errors from keyfile parsing, IP rules/routes, crypto/cert handling, VPN/plugin loading, interface naming, and link-layer settings.

**Risks observed in this chunk**
- Many `fuzzy` entries and several untranslated `msgstr ""` entries indicate drift vs current POT.
- Metadata mismatch suggests staleness: `POT-Creation-Date` is newer than `PO-Revision-Date`.
- Potentially risky localization defects in security/network contexts:
  - Terminology drift (e.g., PAN/NAP, newer WireGuard/OVS/MPTCP wording).
  - Placeholder-sensitive strings (`%s`, `%u`, `%d`) must stay format-safe.
  - Some strings appear mistranslated or semantically outdated, which can mislead troubleshooting.
- Chunk ends mid-entry (truncated), so full consistency cannot be assessed from this part alone.

**Study notes / next-pass focus**
- Prioritize auditing all `#, fuzzy` and empty `msgstr` entries in this chunk.
- Validate `c-format` placeholder parity (`msgid` vs `msgstr`) before `msgfmt --check`.
- Focus first on high-impact domains: auth/certs, VPN/WireGuard, IP rule parsing, policy/permission prompts.
- In chunk 2/3 and 3/3, confirm whether header/version staleness and fuzzy density continue, then estimate translation debt.
