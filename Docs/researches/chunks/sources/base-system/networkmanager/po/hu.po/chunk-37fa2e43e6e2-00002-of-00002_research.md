## `sources/base-system/networkmanager/po/hu.po` (chunk 2/2)

**Purpose**
- Hungarian gettext catalog for NetworkManager, mapping English `msgid` strings to Hungarian `msgstr`.
- This chunk mainly covers:
  - Long setting/property documentation strings from `src/libnmc-setting/settings-docs.h.in`.
  - User-facing CLI/TUI text for `nm-online`, `nmcli`, and `nmtui` (`usage`, prompts, errors, state labels).

**Important symbols / configuration**
- PO mechanics: `msgid`, `msgstr`, source references (`#:`), `c-format`, and plural entries (`msgid_plural` + `msgstr[0/1]`).
- Many `settings-docs.h.in` entries in this chunk are still untranslated (`msgstr ""`), while most `nmcli`/`nmtui` operational strings are translated.
- Embedded constants and modes in documentation strings are important compatibility anchors, e.g. `NM_SETTING_*`, `NM_TERNARY_*`, WireGuard, VLAN, Wi-Fi security modes, routing/policy options.

**Dependencies**
- Depends on gettext tooling/runtime (`msgfmt`, locale loading) and NetworkManager source string extraction.
- Tight coupling to referenced source modules: `libnmc-setting`, `nm-online`, `nmcli/*`, `nmtui/*`.
- Relies on placeholder correctness for runtime formatting (`%s`, `%d`, positional `%1$s`, etc.).

**Integration role**
- Controls Hungarian UX across documentation-like property descriptions and interactive command flows.
- Affects CLI stability for users/scripts expecting specific localized messages, especially `usage` and error output in `nmcli`.
- Serves as localization layer only; behavior comes from referenced C sources.

**Risks**
- Untranslated `msgstr ""` for many setting docs leads to mixed-language UX.
- Placeholder/order mistakes in `c-format` lines can cause runtime formatting errors or misleading output.
- Large, option-dense help text can drift from real command behavior when upstream options change.
- Terminology inconsistency across nmcli/nmtui sections can reduce usability.

**Study notes**
- Treat this as a localization artifact, not logic; verify behavior in referenced `.c`/`.h.in` files.
- Prioritize audit of:
  - `c-format` and plural forms.
  - Newly added settings help (especially networking/security/routing options).
  - Consistency between `nmcli` command syntax text and actual parser behavior.
