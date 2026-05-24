## `sources/base-system/networkmanager/po/zh_HK.po` (chunk 1/2)

**Purpose**
- Traditional Chinese (Hong Kong) gettext catalog for NetworkManager user-facing strings.
- Localizes policy prompts, device/connection labels, validation errors, crypto/cert errors, nmcli/nmtui prompts, and settings documentation text.

**Important symbols/configuration**
- Standard PO header metadata:
  - `Language: zh_HK`, `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2022-08-15`, but `PO-Revision-Date: 2017-04-21` (staleness signal).
- Uses gettext features:
  - `#, fuzzy` marks uncertain/outdated translations.
  - `msgctxt` for context-specific keys (for example connection-id fallback formatting).
  - `#, c-format` for `%s/%d/%u`-style placeholders.
- Source references (`#:`) show broad coverage across:
  - Core daemon (`src/core/*`)
  - Client/core libs (`src/libnm-*`)
  - CLI/TUI (`src/nmcli/*`, `src/nmtui/*`)
  - Policy file (`data/org.freedesktop.NetworkManager.policy.in.in`)
  - Generated settings docs (`src/libnmc-setting/settings-docs.h.in`)

**Dependencies**
- Gettext/msgfmt toolchain and NetworkManager i18n build integration.
- Runtime dependency on exact msgid stability from upstream C sources and generated docs.
- Translational correctness depends on placeholder/format compatibility with original strings.

**Integration role**
- Supplies locale text shown in:
  - Authorization/polkit actions.
  - Connection activation/failure diagnostics.
  - Network setting validation and parser errors.
  - nmcli/nmtui interactive labels, prompts, and help text.
- Acts as the zh_HK UX layer across daemon, libraries, and CLI/TUI surfaces.

**Risks observed in this chunk**
- Large number of empty `msgstr ""` entries: significant untranslated surface area.
- Many `fuzzy` entries and legacy wording reused in wrong contexts (for example multiple new connection types mapped to older VPN-like text).
- Date mismatch (2017 revision vs 2022 template) suggests drift from current code paths/features (WireGuard, OVS, SR-IOV, MPTCP, etc.).
- Potential runtime formatting risk if translated `c-format` placeholders diverge from source.
- Inconsistent terminology across “network/networking/connection” and mixed locale style may reduce clarity.

**Study notes**
- Treat this file as partially localized and likely outdated; prioritize security/policy and error-path strings first.
- Validate with `msgfmt --check --statistics` to catch format and completeness issues.
- Diff against newer upstream `zh_HK.po` and neighboring locales (`zh_TW`, `zh_CN`) for terminology and missing entries.
- Because this is chunk 1/2, final conclusions on completeness should wait until the remaining tail of the file is reviewed.
