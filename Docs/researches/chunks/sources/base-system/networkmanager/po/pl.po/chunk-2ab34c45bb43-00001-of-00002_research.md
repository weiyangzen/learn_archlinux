## `sources/base-system/networkmanager/po/pl.po` (chunk `00001/00002`, bytes `0-262144`)

- **Purpose**: Polish (`pl`) gettext catalog for NetworkManager; maps English `msgid` strings to Polish `msgstr` for daemon logs, `nmcli`/`nmtui` UI text, policy prompts, validation errors, and settings documentation.
- **Scope in this chunk**: Header metadata plus a very large body of translated runtime/user-facing strings, including:
- PolicyKit action descriptions (`org.freedesktop.NetworkManager.policy.in.in`).
- Device/connection type names and activation-state reasons.
- Validation/error strings across `libnm-core`, keyfile parsing, WireGuard, VPN plugins, crypto, and routing rules.
- Long help/docs text pulled from `settings-docs.h.in`.

- **Important symbols/configuration**:
- Gettext primitives: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`.
- Locale metadata: `Language: pl`, `Content-Type: UTF-8`, and Polish plural rule:
  `nplurals=3; plural=n%10==1 && n%100!=11 ? 0 : ...`.
- Source references (`#:`) tie each string to exact C/header files and line numbers.
- `#, c-format` marks format-sensitive entries where placeholder fidelity (`%s`, `%u`, `%d`, etc.) is critical.

- **Dependencies**:
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and NetworkManager i18n build flow.
- Upstream source-string extraction from many modules (`src/core`, `libnm-*`, `nmcli`, `nmtui`, generated docs headers).

- **Integration role**:
- Provides Polish localization at runtime across CLI, TUI, policy authorization prompts, and diagnostics.
- Serves as the translation layer for fast-moving validation/feature surfaces (MPTCP, WireGuard, OVS, SR-IOV, MACsec, routing-policy features, etc.).

- **Risks observed in this chunk**:
- Multiple `#, fuzzy` entries indicate uncertain/outdated translations (possible semantic drift).
- Some new `msgid` entries have empty `msgstr` (untranslated strings likely fall back to English).
- Header dates show potential lag (`PO-Revision-Date: 2020-04-12` vs `POT-Creation-Date: 2022-08-15`), increasing mismatch risk.
- High placeholder density (`c-format`) raises runtime formatting-risk if placeholders/order are altered incorrectly.
- Very long technical help strings are fragile for punctuation/wrapping consistency.

- **Study notes**:
- Treat this as a **data file**, not logic; correctness is linguistic + format-compatibility.
- Prioritize review of `fuzzy` and empty `msgstr` entries first.
- Validate with format checks (`msgfmt --check-format`) and placeholder parity audits.
- Because this is chunk `1/2`, final translation completeness and global consistency require reading chunk `2/2` before concluding.
