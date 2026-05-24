### CHUNK `chunk-002dcd94c8e6-00001-of-00002` (`gd.po`)
**Source file:** [sources/base-system/networkmanager/po/gd.po](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/po/gd.po)

- **Purpose**
  - Scottish Gaelic (`gd`) gettext catalog for NetworkManager user-facing text.
  - Localizes daemon, library, `nmcli`, `nmtui`, policy, validation, and error/help messages.

- **Important symbols / configuration**
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2016-01-29`, translator/team fields.
  - Plural rule is explicitly defined: `nplurals=4` with Gaelic-specific formula.
  - Uses gettext markers: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, and `#, fuzzy`.
  - `#: path:line` references map each string to upstream C/source templates for traceability.

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and NetworkManager POT generation.
  - Runtime localization path via libc/gettext locale resolution (`LANG`/`LC_MESSAGES`).
  - Tight coupling to many modules (`src/core`, `libnm-*`, `nmcli`, `nmtui`, policy files).

- **Integration role**
  - Central locale asset consumed across CLI/UI/auth flows.
  - Includes high-impact domains: connection validation failures, auth prompts, VPN/WireGuard secrets, device type names, and policy authorization messages.

- **Risks**
  - Large number of empty `msgstr ""` entries implies fallback to English and partial localization.
  - Many `fuzzy` entries suggest stale or uncertain translations.
  - Header dates show likely drift (catalog revision much older than template date), increasing mismatch risk.
  - `c-format` strings require strict placeholder compatibility; bad translations can cause runtime formatting issues.

- **Study notes**
  - This chunk is a **partial view** (first half) and already shows broad coverage of errors/config docs.
  - Prioritize auditing: policy/auth text, secrets prompts, and `c-format` validation errors.
  - Run translation QA (`msgfmt --check-format --statistics`) and re-merge against latest POT.
  - Compare with a fully maintained locale to fill untranslated/fuzzy entries consistently for technical terms.
