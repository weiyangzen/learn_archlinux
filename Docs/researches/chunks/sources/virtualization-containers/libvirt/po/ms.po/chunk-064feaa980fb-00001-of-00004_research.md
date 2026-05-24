### CHUNK Research Notes — [sources/virtualization-containers/libvirt/po/ms.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/ms.po)

**Purpose**
- This is a GNU gettext PO catalog for Malay (`Language: ms`) translations of libvirt user-facing strings (CLI help, status text, errors, warnings).
- The chunk includes the file header plus a very large early segment of `msgid`/`msgstr` entries covering many libvirt components.

**Important symbols / configuration**
- Header metadata indicates template generation is current (`POT-Creation-Date: 2026-01-09`) while translation revision metadata is old (`PO-Revision-Date: 2015-02-27`), suggesting translation drift.
- `Plural-Forms: nplurals=1; plural=0;` is critical for Malay plural handling.
- Many entries are marked `#, c-format` and use positional placeholders (`%1$s`, `%2$d`, etc.); these must be preserved exactly in translations.
- Several entries are marked `#, fuzzy` or have empty `msgstr`, indicating untranslated or uncertain strings.

**Dependencies**
- Depends on gettext/libintl PO/MO tooling and libvirt i18n loading at runtime.
- String correctness depends on C format semantics and translator handling of specifiers.
- Content is sourced from libvirt codebase message catalogs (daemon, drivers, virsh/virt tools).

**Integration role**
- Provides localization layer for nearly all operational surfaces: daemon startup/help text, domain/network/storage operations, migration, security/auth, error reporting.
- Affects UX and diagnostics for Malay-speaking users without changing core behavior.

**Risks**
- Empty/fuzzy translations lead to mixed-language output and inconsistent operator experience.
- Placeholder mismatch in translated `c-format` strings can cause runtime formatting errors or incorrect diagnostics.
- Outdated translation status vs. recent POT date implies many new/changed strings are likely untranslated.
- Operationally sensitive messages (security warnings, migration/storage errors) remaining untranslated can increase misinterpretation risk.

**Study notes**
- Prioritize auditing `c-format` entries for placeholder parity before translation completeness.
- Track fuzzy/empty coverage and high-impact domains first: auth/TLS, migration, storage, domain lifecycle failures.
- Compare this PO against current POT in subsequent chunks to estimate churn and translation debt across the full file.
