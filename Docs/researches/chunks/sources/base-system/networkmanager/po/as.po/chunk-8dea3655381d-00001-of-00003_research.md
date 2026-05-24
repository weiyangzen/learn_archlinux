### `sources/base-system/networkmanager/po/as.po` (chunk `00001/00003`)

**Purpose**
- Assamese (`Language: as`) gettext catalog for NetworkManager UI/CLI/policy/error/help strings.
- Maps upstream `msgid` (English) to `msgstr` (Assamese) across daemon, `libnm*`, `nmcli`, `nmtui`, policykit prompts, and settings docs.

**Important symbols / structure**
- PO header metadata: `POT-Creation-Date: 2022-08-15`, but `PO-Revision-Date: 2017-04-21` (likely stale vs source template).
- Core PO constructs heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`)
  - flags: `#, fuzzy`, `#, c-format`
  - plural config: `Plural-Forms: nplurals=2; plural=n != 1;`
- Source references (`#:`) point to many modules, showing broad coverage (core device validation, VPN/plugin loading, crypto errors, nmcli/nmtui prompts, settings docs).

**Dependencies**
- GNU gettext pipeline (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Tight coupling to exact format placeholders and contexts emitted by C sources (`%s`, `%d`, `%u`, `%ld`, etc.).
- Depends on policy strings from `data/org.freedesktop.NetworkManager.policy.in.in` and documentation strings from generated `settings-docs.h.in`.

**Integration role**
- User-facing localization layer for:
  - authorization/polkit messages,
  - connection validation and failure diagnostics,
  - CLI and TUI field labels/prompts,
  - settings guidance text (including long configuration help).
- Impacts usability, operator debugging, and correctness of localized diagnostics.

**Risks observed in this chunk**
- Many entries are marked `fuzzy` or have empty `msgstr` (incomplete/outdated translations).
- Header date gap suggests translation drift from newer source strings.
- `c-format` entries need strict placeholder parity; any mismatch can break formatting or produce wrong output.
- Some translated strings appear semantically reused from unrelated older entries (common symptom around fuzzy merges).

**Study notes**
- In later chunks, verify:
  - unresolved `fuzzy` count and untranslated `msgstr ""` entries,
  - placeholder parity (`%` tokens/order/types) for all `c-format` messages,
  - consistency of key terminology (device types, security/auth terms, policy actions).
- If this repo run includes quality checks, prioritize `msgfmt --check-format` and a fuzzy/untranslated report before downstream packaging.
