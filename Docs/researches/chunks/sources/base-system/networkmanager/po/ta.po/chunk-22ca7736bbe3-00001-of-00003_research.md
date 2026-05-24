## `sources/base-system/networkmanager/po/ta.po` (Chunk 1/3)

- **Purpose**
  - Tamil (`ta`) GNU gettext catalog for NetworkManager, translating user-facing strings from daemon, libnm/libnmc, `nmcli`, `nmtui`, policykit prompts, validation errors, and settings documentation text.

- **Important symbols / configuration**
  - PO header metadata is key: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Language: ta`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Uses gettext markers: `msgid`/`msgstr`, `msgctxt`, flags like `#, fuzzy` and `#, c-format`.
  - Source references (`#:`) map each string to exact C source locations across many modules.

- **Dependencies**
  - Depends on gettext toolchain and NetworkManager i18n extraction/merge flow (`.pot` -> `.po`).
  - Runtime consumers include NetworkManager core, `libnm`/`libnmc`, `nmcli`, `nmtui`, and policykit auth dialogs.

- **Integration role**
  - Central locale file for Tamil UX consistency across CLI, TUI, daemon diagnostics, and policy/security prompts.
  - Covers modern feature surface in this chunk (e.g., WireGuard, OVS, MACsec, SR-IOV, MPTCP, Wi-Fi P2P, VRF), indicating wide UI/error-path coverage.

- **Risks observed in this chunk**
  - **Staleness risk:** PO revision is much older than POT date, suggesting drift.
  - **Quality risk:** many `fuzzy` and empty `msgstr` entries imply fallback to English or outdated wording.
  - **Format-safety risk:** `c-format` entries need strict placeholder parity (type/order/count); fuzzy entries around `%u/%d` are especially sensitive.
  - **Domain accuracy risk:** security/networking terms (WPA/WireGuard/OVS/policy errors) can be mistranslated and mislead troubleshooting.
  - Chunk ends mid-doc string, so full-file consistency cannot be confirmed from this partial view alone.

- **Study notes**
  - Prioritize review of `fuzzy` + empty translations in policy and validation/error messages first.
  - Run `msgfmt --check --statistics ta.po` to catch format and syntax issues.
  - Diff against current POT and a high-quality peer locale to systematically update new feature strings and reduce semantic drift.
