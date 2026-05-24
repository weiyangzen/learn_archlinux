## `sources/base-system/networkmanager/po/or.po` (CHUNK `00001-of-00002`)

### Purpose
- Oriya (`or`) gettext catalog for NetworkManager UI/CLI/policy/error text.
- Localizes messages from many components: daemon core, `libnm*`, `nmcli`, `nmtui`, crypto backends, VPN/plugin loaders, and settings documentation help text.

### Important symbols/configuration
- PO header metadata:
  - `Language: or`, `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (translation appears older than template)
- Key gettext mechanics in use:
  - `msgid`/`msgstr` pairs, with many `#, fuzzy` markers.
  - `msgctxt` for disambiguation (e.g., `"connection id fallback"`, `"long device name"`).
  - `#, c-format` for printf-style placeholders (`%s`, `%u`, `%d`, etc.).
  - Source references (`#:`) tie each string to exact C source locations.
- Visible untranslated entries (`msgstr ""`) and many fuzzy mappings indicate partial/stale localization.

### Dependencies
- Depends on GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- Consumes strings extracted from NetworkManager source tree and policy templates.
- Runtime usage depends on locale environment and NetworkManager/nmcli/nmtui linking against gettext catalogs.

### Integration role
- User-facing text layer for:
  - Polkit authorization prompts (`org.freedesktop.NetworkManager.policy` actions).
  - Connection/device type labels and state reasons.
  - Validation and parse errors across settings (`nm-setting-*`, keyfile, IP rules/routes, WireGuard, OVS, MACsec, SR-IOV, etc.).
  - Secret prompts and authentication dialogs in CLI/TUI.
  - Generated docs/help strings for setting properties.
- Critical to operational UX: this file is where low-level network/crypto/validation errors become readable to Oriya users.

### Risks
- Staleness risk: 2017 revision vs 2022 POT implies many newer features may be untranslated or inaccurately translated.
- `fuzzy` risk: semantically wrong strings (especially for security/network errors) can mislead troubleshooting.
- Format-string risk: translated `c-format` entries must preserve placeholder count/order/type; mismatches can cause runtime formatting issues.
- Consistency risk: same concept appears across many modules; mixed translated/untranslated text degrades clarity.

### Study notes
- This chunk is effectively a cross-module “message index” for NetworkManager behavior.
- Useful research slicing by source-path group:
  - `data/org.freedesktop.NetworkManager.policy.in.in` (authorization surface),
  - `src/libnm-core-impl/nm-setting-*` (schema/validation rules),
  - `src/libnmc-base/*` and `src/libnmc-setting/*` (nmcli/nmtui UX),
  - `src/libnm-crypto/*` (cert/key parsing and crypto failures).
- Because this is chunk `1/2`, final coverage/completeness should be validated against the second chunk before drawing full-file conclusions.
