## `sources/base-system/networkmanager/po/gu.po` (chunk 1/2)

- **Purpose**
  - Gujarati (`Language: gu`) gettext catalog for NetworkManager UI/CLI/polkit/runtime messages.
  - Maps English `msgid` strings from core daemon, `libnm*`, `nmcli`, `nmtui`, crypto, VPN/plugin loading, and settings docs to Gujarati `msgstr`.

- **Important symbols/configuration**
  - Standard PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Many entries carry `#, fuzzy` and many newer strings are untranslated (`msgstr ""`), indicating partial/stale localization.
  - `#, c-format` and `msgctxt` entries are present; placeholder fidelity matters (examples include `%s`, `%u`, `%ld`, `%c`).
  - Source references (`#:`) point directly to originating files/lines across the codebase, useful for tracing behavior.

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and NetworkManager i18n build flow.
  - Runtime consumers: NetworkManager daemon logs/errors, polkit prompts, nmcli/nmtui prompts, VPN/plugin and crypto error paths.

- **Integration role**
  - User-facing localization layer for operational messages, validation errors, security/auth prompts, and settings help text.
  - Bridges low-level validation logic (in C sources) to Gujarati operator/admin UX across CLI and TUI.

- **Risks**
  - **Staleness risk:** Header revision is old relative to POT date; many new features (WireGuard, OVS, MACsec, MPTCP, etc.) appear untranslated/fuzzy.
  - **Consistency risk:** Fuzzy or outdated translations may fall back to English or convey incorrect meaning.
  - **Format-string risk:** Any incorrect placeholder translation in non-fuzzy entries can cause malformed output or runtime formatting issues.
  - **UX/security risk:** Ambiguous translation in auth/error prompts can mislead troubleshooting or credential handling.

- **Study notes**
  - Run strict checks (`msgfmt -c`) and placeholder audits for all `c-format` entries.
  - Quantify untranslated/fuzzy coverage before release gating.
  - Prioritize high-impact domains for translation refresh: authentication, VPN, certificate/crypto, device-state reasons.
  - This chunk ends mid-entry (partial file view); final assessment should include chunk 2 before concluding completeness.
