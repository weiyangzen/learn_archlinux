### `sources/base-system/networkmanager/po/hr.po` (chunk 1/3)

**Purpose**
- Croatian (`hr`) gettext catalog for NetworkManager UI/CLI/daemon text.
- Localizes policy descriptions, runtime errors, validation messages, device/connection type labels, and interactive prompts.

**Important symbols / configuration**
- PO header metadata is present and meaningful:
  - `Language: hr`, `Plural-Forms: nplurals=3; ...`
  - `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2022-03-31`
- Uses gettext constructs heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., context-specific IDs like fallback connection naming)
  - flags like `#, c-format` (printf placeholders must match)
  - `#, fuzzy` markers (translation may be stale/needs review)
- Source references (`#:`) map each string to exact NM source files (core, libnm, nmcli, nmtui, crypto, VPN, settings docs).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `msgmerge`) and locale runtime loading.
- Tight coupling to NetworkManager string keys from many modules (policy, config parsing, validation, secrets, crypto, VPN plugins, device state reasons).

**Integration role**
- Runtime user-facing text layer across:
  - daemon/log/config errors,
  - nmcli/nmtui prompts and status labels,
  - policykit action descriptions,
  - setting validation errors and documentation help text.
- Acts as a cross-module “surface map” of what users/operators actually see.

**Risks**
- `fuzzy` entries indicate potential semantic drift (example: PAN/NAP wording shifts).
- Placeholder integrity risk (`%s`, `%u`, `%lld`, etc.); bad translation can break formatting or clarity.
- Some entries are untranslated/empty (`msgstr ""` appears in this chunk), causing fallback to English and mixed-language UX.
- Security/ops impact: mistranslated policy or validation text can mislead troubleshooting and permission decisions.

**Study notes**
- This chunk already exposes large functional coverage: Wi-Fi auth rules, IP/VLAN/VXLAN/VRF/WireGuard validation, OVS/team/bond logic, crypto/cert parsing, VPN plugin loading, and nmcli help docs.
- For later chunks, prioritize:
  1. untranslated + fuzzy entries,
  2. format-string parity checks,
  3. high-impact strings (auth, certs, policy, destructive/network-state messages).
