## `sources/base-system/networkmanager/po/bs.po` (CHUNK: partial file view)

**Purpose**
- Bosnian (`bs`) gettext catalog for NetworkManager.
- Localizes user-facing strings from daemon, `nmcli`, `nmtui`, policy prompts, validation errors, VPN/crypto messages, and settings documentation text.

**Important symbols/configuration**
- PO header metadata: `Language: bs`, `Plural-Forms: nplurals=3; ...`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `X-Generator: Zanata`.
- Standard gettext entries: `msgid`/`msgstr`, plus `msgctxt` (e.g., connection-id fallback context).
- Flags and format controls: `#, fuzzy`, `#, c-format`.
- Source mapping via `#:` points to many upstream files (core daemon, libnm, nmcli/nmtui, settings docs).

**Dependencies**
- Build/runtime i18n stack using gettext PO/MO processing.
- Tight coupling to upstream NetworkManager message keys from many modules (`src/core/*`, `src/libnm-*`, `src/libnmc-*`, `src/nmcli/*`, `src/nmtui/*`).
- Translation tooling/workflow implied by Zanata metadata.

**Integration role**
- Single localization surface spanning:
  - Authorization/polkit actions.
  - Connection/device type labels.
  - Validation and parse errors for networking settings (IP, VLAN, WireGuard, VPN, MACsec, etc.).
  - Large interactive help/docs text used by nmcli setting descriptors.
- Acts as the Bosnian language layer for both operational errors and configuration guidance.

**Risks**
- Visible staleness risk: PO revision date (2017) vs POT date (2022) suggests drift.
- Many entries in this chunk have empty `msgstr` and/or `fuzzy`, which can cause fallback to English or low-quality translations.
- `c-format` strings are sensitive: placeholder mismatch can break formatting at runtime.
- Incorrect translation of technical constraints (IP ranges, flags, security semantics) can mislead admins.

**Study notes**
- Treat this as a high-impact UX/safety file: prioritize correctness for security/auth/config-validation strings.
- First pass should target `fuzzy` and empty translations in critical paths (auth, VPN, IP config, policy permissions).
- Validate with gettext checks (`msgfmt` format checks) to catch placeholder/plural issues.
- This chunk is partial; trailing content is cut mid-entry, so completeness must be verified against the full file.
