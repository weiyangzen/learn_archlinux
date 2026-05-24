### CHUNK Notes: [`sources/security/gnupg/po/tr.po`](/home/sansha/Github/learn_archlinux/sources/security/gnupg/po/tr.po) (bytes 262144-267313)

**Purpose**
- Turkish (`tr`) gettext catalog entries for GnuPG user-facing CLI/help/error text.
- This slice primarily localizes `gpgconf`, `gpg-check-pattern`, and smartcard/YubiKey-related command messages.

**Important Symbols / Configuration**
- `msgid`/`msgstr` pairs, including many `#, c-format` entries that require placeholder fidelity (`%s`, `%d`).
- Autoconf-style placeholders appear in help text: `@GPGCONF@`, `@GNUPG@`.
- Command/help strings indicate supported operations such as:
  - component listing/checking/updating/reloading/launch/kill
  - global config listing/checking
  - software version DB query
  - smartcard auth/reset/KDF/PIN and key/cert object operations
  - YubiKey management command group
- One obsolete translation is present (`#~ msgid "GPG_TTY has not been set..."`), indicating historical message retention.

**Dependencies**
- GNU gettext toolchain and runtime message lookup.
- Upstream GnuPG command modules that emit these exact `msgid` strings.
- Locale/runtime environment selecting Turkish translations.

**Integration Role**
- Bridges core GnuPG operational flows to Turkish UI/CLI output.
- Affects interactive prompts and irreversible-operation warnings (e.g., User Interaction Flag/factory reset warning), so translation clarity directly impacts operator decisions.

**Risks**
- `c-format` placeholder mismatch risk can cause runtime formatting issues if not preserved exactly.
- Terminology consistency risk across security-critical prompts (key replacement, card operations, reset warnings).
- Minor localization quality issues can alter usability in high-stakes flows (card key overwrite, irreversible UIF change).

**Study Notes**
- Verify all `c-format` entries with `msgfmt --check-format`.
- Review smartcard/YubiKey prompts for unambiguous Turkish phrasing, especially confirmation prompts and irreversible warnings.
- Track obsolete (`#~`) strings separately to avoid reintroducing deprecated runtime text.
