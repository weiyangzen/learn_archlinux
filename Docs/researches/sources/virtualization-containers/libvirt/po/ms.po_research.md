# Research: sources/virtualization-containers/libvirt/po/ms.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/ms.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ms.po/chunk-064feaa980fb-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ms.po/chunk-064feaa980fb-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ms.po/chunk-064feaa980fb-00003-of-00004_research.md` |
| 4 | 786432-792847 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ms.po/chunk-064feaa980fb-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-064feaa980fb-00001-of-00004`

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

### Chunk 2: `chunk-064feaa980fb-00002-of-00004`

### File: `sources/virtualization-containers/libvirt/po/ms.po` (Chunk `00002/00004`)

**Purpose**
- Malay (`ms`) gettext catalog segment for libvirt user-facing text.
- This chunk is dominated by runtime error messages, virsh/virt-admin help text, and status/event strings.

**Important symbols / localization mechanics**
- `msgid` = source English string; `msgstr` = Malay translation target.
- Format flags are frequent and critical:
  - `#, c-format` for C placeholders like `%1$s`, `%2$d`.
  - `#, sh-format` for shell placeholders like `$name`, `$uri`.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
- Many `msgstr ""` entries in this chunk indicate untranslated strings.

**Subsystem coverage visible in this chunk**
- QEMU/Xen/VZ/VirtualBox driver capability and compatibility errors.
- Domain lifecycle, migration, snapshot/checkpoint, block I/O, storage pool/volume operations.
- Security/auth/TLS/SASL/SELinux/AppArmor/polkit messaging.
- Network/interface/bridge/VFIO/USB/PCI/SCSI configuration and validation paths.
- virsh command descriptions/options and event output formatting.

**Dependencies**
- GNU gettext/libintl pipeline (PO -> MO at build/install).
- Tight coupling to libvirt C code message templates and argument ordering.
- Runtime consumers include libvirtd, virsh, virt-admin, and driver backends.

**Integration role**
- Central i18n layer for operational diagnostics and CLI UX.
- Message consistency here directly affects troubleshooting quality for Malay users.
- Placeholder-preserving translations are required for safe formatting at runtime.

**Risks in this chunk**
- High untranslated volume (`msgstr ""`) means English fallback or incomplete localization.
- `fuzzy` entries can ship stale/incorrect wording.
- Placeholder mismatch risk (`%1$s`, `%1$d`, shell vars) can cause broken or misleading output.
- Terminology drift across similar errors (same concept, multiple phrasings) can reduce clarity.

**Study notes**
- A large cluster of `Target ... does not match source ...` indicates migration compatibility validation paths.
- Repeated `Unable to ...` / `cannot ...` families map to low-level OS/syscall wrappers and backend failures.
- Authorization lines (`requires authorization`) expose access-control boundaries worth cross-referencing with polkit/ACL code paths in other sources.
- For translation QA, prioritize:
  1. `c-format`/`sh-format` entries,
  2. high-frequency operational errors,
  3. `fuzzy` lines and truncated/incomplete phrasing.

### Chunk 3: `chunk-064feaa980fb-00003-of-00004`

### File: `sources/virtualization-containers/libvirt/po/ms.po` (chunk `00003/00004`)

**Purpose**
- Malay (`ms`) gettext catalog for libvirt/virsh user-facing strings.
- This chunk is a large error/diagnostic and CLI-help block (roughly `failed...`, `invalid...`, `missing...`, `unknown...`, `unsupported...` families), so it directly affects runtime operability and supportability for Malay users.

**Important symbols / configuration**
- `msgid` = source English string; `msgstr` = Malay translation.
- Many entries are marked `#, fuzzy` (tentative/outdated translations).
- Positional format placeholders are heavily used (`%1$s`, `%2$d`, `%1$llu`), requiring exact preservation.
- Obsolete history appears as `#~ msgid` / `#~ msgstr` at the end of the chunk (kept for translator reference, not active output).
- Many `msgstr ""` are untranslated in this range, implying fallback to English at runtime.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and libvirt i18n loading via locale.
- Tight coupling to libvirt source error catalog and virsh command help text; message changes upstream drive fuzzy/untranslated states.

**Integration role**
- Used across:
  - daemon/hypervisor error paths,
  - virsh command usage/help text,
  - validation and migration/storage/network diagnostics.
- Because this chunk contains many low-level failures and parameter errors, translation quality here strongly impacts debugging workflows.

**Risks**
- Placeholder corruption risk: any mismatch in specifier type/order can cause malformed output or runtime formatting issues.
- `fuzzy` entries may be semantically stale after upstream msgid edits.
- Untranslated high-frequency errors reduce locale consistency (mixed Malay/English UX).
- Minor wording inconsistency in legacy strings (e.g., mixed capitalization in obsolete entries) can propagate if reused.
- Diagnostic ambiguity risk if translated text drops key technical tokens (option names, XML tags, protocol names).

**Study notes**
- Prioritize QA on high-frequency prefixes in this chunk: `failed to`, `invalid`, `missing`, `unsupported`, `unknown`.
- Run `msgfmt --check-format` on `ms.po` to validate format placeholders.
- Triage `fuzzy` entries touching CLI options/flags first (they are easiest to mistranslate).
- Keep protocol keywords, XML element names, and command-line flags untranslated where needed for operator fidelity.

### Chunk 4: `chunk-064feaa980fb-00004-of-00004`

### `sources/virtualization-containers/libvirt/po/ms.po` (chunk `786432-792847`)

**Purpose**
- This is part of libvirt’s Malay (`ms`) gettext catalog.
- The chunk is dominated by **obsolete/fuzzy translation entries** (`#~`, `#, fuzzy`) for error/status strings.

**Important symbols/configuration seen in chunk**
- `msgid` / `msgstr`: source English string and Malay translation.
- `#~`: obsolete entry (kept for translator history, not active in normal runtime lookup).
- `#, fuzzy`: translation marked uncertain/inexact.
- Format placeholders that must stay compatible with code: `%s`, `%d`, `%o`, and embedded newline (`\n`).

**Dependencies**
- GNU gettext PO workflow (`xgettext`, `msgmerge`, `msgfmt`-style semantics).
- Upstream libvirt message extraction from C sources and CLI/daemon components.

**Integration role**
- Provides localized output for libvirt/virsh-related diagnostics (domain lifecycle failures, device/model parsing, security/filesystem/cgroup/gluster errors).
- Because entries here are mostly obsolete/fuzzy, this chunk appears to be translation history/backlog rather than currently authoritative active strings.

**Risks**
- High stale-string density can hide real coverage gaps in active catalog.
- Fuzzy/incorrect mappings can produce misleading Malay output if promoted without review.
- Placeholder mismatch risk (`%s/%d/%o`) can break formatting or cause runtime issues if edited incorrectly.
- Repeated generic translation (`"arahan tidak diketahui: '%s'"`) across many distinct `msgid`s suggests possible semantic drift.

**Study notes**
- Cross-check against current POT to separate active vs removed messages.
- Validate placeholder parity for any entry moved from fuzzy to active.
- Prioritize review of heavily reused generic Malay translations for semantic accuracy by error category.
- If maintaining catalog quality, consider pruning long-obsolete entries after confirming translator workflow policy.
