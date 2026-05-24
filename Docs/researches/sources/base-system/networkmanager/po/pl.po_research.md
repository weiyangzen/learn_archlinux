# Research: sources/base-system/networkmanager/po/pl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/pl.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/pl.po/chunk-2ab34c45bb43-00001-of-00002_research.md` |
| 2 | 262144-500578 | `Docs/researches/chunks/sources/base-system/networkmanager/po/pl.po/chunk-2ab34c45bb43-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2ab34c45bb43-00001-of-00002`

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

### Chunk 2: `chunk-2ab34c45bb43-00002-of-00002`

### `sources/base-system/networkmanager/po/pl.po` (chunk `2ab34c45bb43-00002-of-00002`)

**Purpose**
- Polish (`pl`) gettext catalog for NetworkManager user-facing text.
- This chunk is the latter part of the file and includes:
  - long property descriptions from `src/libnmc-setting/settings-docs.h.in`
  - CLI/TUI strings from `nmcli`, `nm-online`, and `nmtui`.

**Important symbols / configuration surfaces**
- Standard PO constructs: `msgid`, `msgstr`, source refs `#:`, flags like `#, fuzzy`.
- Pluralization entries present (`msgid_plural`, `msgstr[0..2]`), showing Polish plural handling is active.
- Context-sensitive entries exist (`msgctxt`), e.g. Wi-Fi/security labels.
- Obsolete strings at end (`#~`) indicate historical/deprecated messages retained by gettext tooling.
- Many `msgstr ""` in this chunk indicate untranslated/new strings, especially around newer features (e.g., WireGuard/checkpoint/migrate flows).

**Dependencies**
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and NetworkManager i18n extraction pipeline.
- Runtime localization via locale environment (`LANG`, `LC_MESSAGES`) used by `nmcli`, `nmtui`, and related binaries.
- Tight coupling to upstream source keys: refs include `src/libnmc-setting/...`, `src/nmcli/...`, `src/nmtui/...`.

**Integration role**
- Provides Polish UX for command help, errors, prompts, and network setting descriptions.
- Covers broad feature surface: IP config/DNS/split DNS, tunnels, VLAN/VXLAN, VPN, SR-IOV, OVS, Wi-Fi security, WireGuard, device/general commands in `nmcli`.

**Risks / quality concerns observed in this chunk**
- High count of `fuzzy` and empty translations can degrade UX (English fallback, inaccurate Polish wording).
- Newly added command paths (e.g., `connection migrate`, `device checkpoint`, `general reload`, WireGuard UI terms) appear partially translated.
- String drift risk: very long technical `msgid` blocks are hard to keep synchronized with upstream behavior.
- Some source text includes typos (e.g., “writting”, “exernal-ids”); translators may propagate or inconsistently “fix” these.

**Study notes**
- For localization completeness audits, prioritize:
  1. `#, fuzzy` entries
  2. empty `msgstr`
  3. recently introduced feature domains (WireGuard, checkpoint/migrate/reload).
- This chunk alone is enough to map where Polish coverage is weakest in modern NetworkManager CLI/TUI features.
