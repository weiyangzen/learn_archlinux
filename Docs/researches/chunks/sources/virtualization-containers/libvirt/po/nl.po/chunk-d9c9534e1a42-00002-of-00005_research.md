## `sources/virtualization-containers/libvirt/po/nl.po` (chunk `chunk-d9c9534e1a42-00002-of-00005`)

**Purpose**
- This chunk is part of libvirt’s Dutch (`nl`) gettext catalog, mapping English `msgid` runtime strings to Dutch `msgstr`.
- Content is heavily error/status/help text for many subsystems (migration, storage, network, auth/TLS, QEMU, device models, NUMA, snapshots, permissions).

**Important symbols/configuration**
- `msgid` / `msgstr`: source string and Dutch translation.
- Flags:
  - `#, c-format` and `#, sh-format`: string uses printf/shell interpolation and must preserve placeholders.
  - `#, fuzzy`: translation is approximate/outdated and needs review.
- Positional placeholders like `%1$s`, `%2$d`, `%1$zu` are common and must be preserved exactly.
- Many entries have empty `msgstr ""` (untranslated).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and libvirt i18n loading.
- Exact coupling to source-code literals in libvirt/virsh/daemon modules; changed `msgid` requires catalog update.

**Integration role**
- Used at runtime when locale is Dutch to localize CLI and daemon diagnostics.
- Spans cross-cutting operational paths: command help, authorization failures, capability checks, migration compatibility, and low-level device errors.

**Risks**
- Placeholder mismatch in translated strings can cause formatting errors or incorrect diagnostics.
- `fuzzy` and empty translations reduce localization coverage and may silently fall back to English.
- This is a mid-file chunk (starts/ends mid-entry), so review must consider neighboring chunks for full message integrity.

**Study notes**
- High-frequency prefixes (`Invalid`, `Missing`, `Unsupported`, `Unable to`, `Unknown`) mirror libvirt’s error taxonomy; useful for tracing upstream call sites.
- Prioritize QA on `c-format`/`sh-format` entries and `fuzzy` markers before release.
