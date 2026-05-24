### Chunk Notes: `sources/virtualization-containers/libvirt/po/gu.po` (bytes 262144–524288)

**Purpose**
- This chunk is part of libvirt’s Gujarati (`gu`) gettext catalog, mapping English `msgid` runtime/CLI strings to Gujarati `msgstr`.
- It heavily covers operational/error text: `Failed to ...`, `Invalid ...`, `Missing ...`, `No ...`, plus virsh help/authorization text.

**Important symbols / configuration details**
- `msgid` / `msgstr`: source text and Gujarati translation.
- Flags:
  - `#, c-format`: string contains C `printf` placeholders.
  - `#, sh-format`: shell-style placeholders (e.g., `$guest`, `$uri`).
  - `#, fuzzy`: translation is approximate/needs review.
- Positional format specifiers are common (`%1$s`, `%2$d`, `%1$zu`), meaning argument order is explicit and must be preserved.
- Many entries have empty `msgstr ""` (untranslated).
- Some entries include embedded newlines (`\n`) and must preserve formatting exactly.

**Dependencies**
- GNU gettext tooling (`xgettext/msgmerge/msgfmt`) and libvirt i18n build flow.
- Runtime locale selection in libvirt/virsh.
- Source code message IDs in libvirt drivers/CLI (QEMU, Xen, network, storage, auth, migration paths).

**Integration role**
- Provides localized diagnostics and command help across libvirt subsystems.
- Impacts operator-facing UX in CLI and daemon error reporting, including permission/authorization flows and migration/storage/network troubleshooting.

**Risks**
- `fuzzy` or empty translations can cause mixed-language UX and reduce supportability.
- Placeholder mismatches (`%1$s` vs `%1$d`, missing specifiers, bad order) can cause malformed output or runtime formatting issues.
- Truncated multibyte text at chunk boundaries (visible mojibake at chunk start) shows this is a partial byte slice; review should be done on whole-file UTF-8 content.
- Inconsistent translation of security-critical prompts/errors (auth, certs, migration safety) may mislead operators.

**Study notes**
- Prioritize QA on:
  - all `fuzzy` entries,
  - all empty `msgstr`,
  - all formatted strings (`c-format`/`sh-format`),
  - entries with policy/authorization wording.
- Run `msgfmt --check-format` and diff against upstream English changes after `msgmerge`.
- Treat this chunk as lexical mid-section (mostly “F/I/M/N” prefixes), not a complete semantic unit of the file.
