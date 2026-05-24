## CHUNK: `sources/virtualization-containers/libvirt/po/ka.po` (bytes `0-262144`)

**Purpose**
- Georgian (`ka`) gettext catalog for libvirt UI/CLI/help/error strings.
- Localizes messages across multiple libvirt tools and daemons (seen in chunk: `virsh`-style help, `virtlockd`, `virtlogd`, migration/network/storage/domain errors).

**Important Symbols / Configuration**
- PO header metadata:
  - `Project-Id-Version: libvirt 8.4.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-03-03`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Weblate 5.16.1`
- Extensive use of `#, c-format` and positional placeholders (`%1$s`, `%2$d`, `%1$llu`), which must stay format-compatible.
- Translation status in this chunk is mixed: many entries translated, many `msgstr ""` still untranslated.

**Dependencies**
- GNU gettext toolchain (`po` -> compiled `mo`).
- Libvirt source POT extraction/update workflow.
- Translation platform workflow (Weblate/Fedora localization pipeline indicated by header/team fields).

**Integration Role**
- Runtime localization layer for libvirt messages without changing core logic.
- Affects user-facing diagnostics, command help text, and operational warnings across virtualization features (CPU, NUMA, network, migration, storage, security/auth, etc.).

**Risks**
- Placeholder mismatch risk in translated `c-format` strings can cause runtime formatting errors or broken output.
- Untranslated `msgstr ""` entries lead to partial English UX.
- Terminology/style inconsistencies in translated entries can reduce operator clarity.
- Security-sensitive messages (SSH key verification, auth, TLS/cert errors) require precise translation to avoid user misinterpretation.
- Chunk is truncated mid-entry, so completeness/consistency cannot be judged for full file from this fragment alone.

**Study Notes**
- Prioritize QA on:
  - All `c-format` entries (placeholder count/order/type).
  - High-impact operational/security messages.
  - CLI help blocks with options/path examples.
- Run `msgfmt --check` and placeholder-focused lint before release.
- Track untranslated entries and consistency for recurring technical terms (domain, pool, snapshot, migration, network, auth).
