## File: `sources/base-system/networkmanager/po/hi.po` (chunk `1/3`, bytes `0-262144`)

### Purpose
Hindi (`hi`) gettext catalog for NetworkManager. It localizes:
- Polkit action descriptions (permissions/policy prompts)
- Device/connection type names
- Validation and error messages from `libnm`, `nmcli`, `nmtui`, core daemons
- Long settings/help text used by CLI editors/docs

### Important symbols/configuration in this chunk
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (notably older than POT)
  - `Language: hi`, `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `X-DamnedLies-Scope: partial`
- Gettext markers heavily used:
  - `#, fuzzy` (needs review/possibly stale)
  - `#, c-format` (format placeholders must match exactly)
  - `msgctxt` (context-specific translation, e.g. connection-id fallback)
- Broad domain coverage from source refs:
  - `data/org.freedesktop.NetworkManager.policy.in.in` (polkit)
  - `src/core/*`, `src/libnm-core-impl/*`, `src/libnm-client-impl/*`
  - `src/libnmc-base/*`, `src/libnmc-setting/*`, `src/nmcli/*`, `src/nmtui/*`
  - includes modern features (WireGuard, OVS, VRF, VXLAN, MACsec, SR-IOV, MPTCP)

### Dependencies and integration role
- Depends on gettext toolchain (`msgid`/`msgstr`, compiled to `.mo`).
- Depends on message extraction from many C modules (`#: path:line` references).
- Runtime integration: all localized user-facing diagnostics/prompts in NM daemon, client libraries, nmcli/nmtui, and policy authorization dialogs.

### Risks observed in this chunk
- **Staleness risk**: PO revision predates POT; many new strings are untranslated (`msgstr ""`) or fuzzy.
- **Format safety risk**: fuzzy entries with changed specifiers (e.g. `%u` vs `%d`) can break formatting if not corrected.
- **Policy/UX clarity risk**: untranslated/fuzzy polkit strings may degrade admin decisions in privileged operations.
- **Consistency risk**: mixed terminology and partially translated advanced networking concepts can confuse operators.
- **Scope risk**: file is marked partial, so coverage gaps are expected.

### Study notes / next checks
- For remaining chunks, verify whether untranslated/fuzzy density persists in newer sections.
- Run `msgfmt --check` and `msgfmt --check-format` on `hi.po`.
- Quantify:
  - fuzzy count
  - empty `msgstr` count
  - `c-format` entries with specifier divergence
- Prioritize review of security-sensitive prompts and auth/secret-related strings first.
