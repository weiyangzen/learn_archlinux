# Research: sources/virtualization-containers/libvirt/po/ka.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/ka.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ka.po/chunk-fe0736d66f5a-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ka.po/chunk-fe0736d66f5a-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ka.po/chunk-fe0736d66f5a-00003-of-00004_research.md` |
| 4 | 786432-791711 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ka.po/chunk-fe0736d66f5a-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fe0736d66f5a-00001-of-00004`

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

### Chunk 2: `chunk-fe0736d66f5a-00002-of-00004`

## `sources/virtualization-containers/libvirt/po/ka.po` (chunk `00002/00004`)

- **Purpose**
  - Georgian (`ka`) gettext catalog for libvirt user-facing text.
  - This chunk is dominated by `msgid`/`msgstr` pairs for runtime errors, capability/validation messages, and virsh/virt-admin command help text.

- **Important symbols / format rules**
  - `msgid` = source English string; `msgstr` = Georgian translation (many still empty in this chunk).
  - `#, c-format` / `#, sh-format` markers indicate printf/shell placeholders must be preserved exactly (e.g., `%1$s`, `%2$d`, `%1$llu`).
  - Many strings are strict validation text (`Only ... supported`, `Unable to ...`, `Unsupported ...`, `cannot ...`) and migration/device compatibility diagnostics.
  - Some entries already translated, confirming active but incomplete localization coverage.

- **Dependencies**
  - GNU gettext localization pipeline (`po` files compiled to `.mo`).
  - Libvirt codebase message emission sites (virsh CLI, daemon, drivers such as QEMU/Xen/VZ/network/storage/security paths).

- **Integration role**
  - Provides localized output for CLI/help/errors when Georgian locale is active.
  - Central to operator UX: storage, networking, migration, snapshots, security/TLS, authorization, and device hotplug flows.

- **Risks**
  - Empty `msgstr` entries fall back to English, causing mixed-language UX.
  - Placeholder/order mistakes in translated `c-format` strings can cause runtime formatting issues.
  - High-density technical wording increases risk of mistranslation (especially constraints/ranges and negations like “not supported” vs “required”).
  - Chunk boundary truncation means context for adjacent entries is incomplete here; avoid over-interpreting missing neighbors.

- **Study notes**
  - This segment is useful for subsystem mapping: recurring terms expose libvirt surface areas (migration, CPU topology, PCI/SCSI/USB, auth/TLS, snapshots, network filters).
  - Prioritize review of formatted and safety-critical strings first (`authorization`, `TLS`, `migration`, `cannot/unsupported` families).
  - Keep positional placeholders unchanged and verify with gettext checks (`msgfmt --check-format`) during localization QA.

### Chunk 3: `chunk-fe0736d66f5a-00003-of-00004`

## CHUNK Research Notes: `sources/virtualization-containers/libvirt/po/ka.po` (bytes 524288–786432)

**Purpose**
- Georgian (`ka`) gettext catalog segment for libvirt/virsh runtime and CLI text.
- This slice is dominated by error/reporting strings (`failed`, `invalid`, `missing`, `unsupported`, `unknown`) plus command help text.

**Important symbols/configuration**
- PO structure: `msgid` (source English), `msgstr` (Georgian translation).
- `#, c-format` markers indicate positional format tokens like `%1$s`, `%2$d`, `%1$zu`; translations must preserve token count/order.
- Many `msgstr ""` entries here are untranslated; some are translated (e.g., `failed`, `network`, `operation failed`, `unknown error`, etc.).
- Includes CLI option/help phrasing (`--wait`, `--active`, migration/storage/network verbs), so wording affects operator UX.

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and libvirt’s i18n loading at runtime.
- Tight coupling to libvirt subsystems surfaced in messages: QEMU, Xen/libxenlight, LXC, storage backends (RBD/iSCSI/NFS/gluster), networking, migration, security (SELinux/AppArmor), guest agent/QMP.

**Integration role**
- Central localization layer for diagnostics and `virsh` command guidance.
- Bridges low-level subsystem failures into user-visible Georgian text across daemon, drivers, and tools.

**Risks**
- Placeholder corruption risk in translated `c-format` strings (can cause runtime formatting errors or misleading diagnostics).
- Large untranslated surface means mixed-language UX and weaker operability for Georgian users.
- Chunk boundary shows truncation mid-entry (`"zero-copy ... მ"`), so this is not a self-contained semantic unit.
- Inconsistent terminology risk across repeated concepts (`domain`, `pool`, `snapshot`, `network`, `hostdev`).

**Study notes**
- Prioritize auditing `c-format` entries first (token safety over style).
- Normalize glossary for frequent infra terms (domain/guest, pool/volume, snapshot/checkpoint, migration flags).
- Keep XML/CLI literals and option names unmodified in translation.
- For future passes, group by error families (`failed to`, `invalid`, `missing`, `unsupported`) to improve consistency and review speed.

### Chunk 4: `chunk-fe0736d66f5a-00004-of-00004`

## CHUNK Notes: `sources/virtualization-containers/libvirt/po/ka.po` (bytes `786432-791711`)

- **Purpose**
  - Georgian (`ka`) gettext catalog content for libvirt user-facing strings.
  - This chunk is the file tail and starts mid-entry (`"ხოლოდ, პარალელური მიგრაციისთვის"`), so some context is intentionally missing due to chunk boundary.

- **Important symbols/configuration**
  - Standard PO fields: `msgid` (source string), `msgstr` (translation), flags like `#, c-format`, `#, fuzzy`, and obsolete marker `#~`.
  - Active network/firewalld error string present:
    - `zone %1$s requested for network %2$s but firewalld is not active` has Georgian translation.
    - BSD variant has empty `msgstr` (currently untranslated in this chunk).
  - Many entries are `#~ msgid/...` (obsolete historical strings, including virsh help text and legacy errors).

- **Dependencies**
  - GNU gettext PO processing (`msgfmt`/translation pipeline).
  - Libvirt runtime/CLI codepaths that emit these message IDs.
  - Firewalld-related network management logic (for the shown zone messages).

- **Integration role**
  - Provides localization for libvirt diagnostics and CLI text in Georgian.
  - `c-format` positional tokens (`%1$s`, `%2$s`, `%3$d`) align with source formatting contracts.

- **Risks**
  - Empty non-obsolete `msgstr` may fall back to English at runtime.
  - Placeholder mismatch risk in translated `c-format` strings can cause formatting/runtime issues.
  - `fuzzy` entries indicate review-needed translations; obsolete (`#~`) entries can hide translation drift over time.

- **Study notes**
  - Prioritize audit of non-obsolete entries with empty `msgstr`.
  - Validate `c-format` placeholder consistency via gettext checks.
  - Treat `#~` blocks as historical reference only unless reintroduced upstream.
