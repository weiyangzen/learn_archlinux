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
