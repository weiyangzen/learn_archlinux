# Research: sources/virtualization-containers/libvirt/po/bg.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/bg.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/bg.po/chunk-bfbbad549f3b-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/bg.po/chunk-bfbbad549f3b-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/bg.po/chunk-bfbbad549f3b-00003-of-00004_research.md` |
| 4 | 786432-938783 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/bg.po/chunk-bfbbad549f3b-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bfbbad549f3b-00001-of-00004`

## `sources/virtualization-containers/libvirt/po/bg.po` (CHUNK `00001/00004`)

### Purpose
Bulgarian (`bg`) gettext catalog for libvirt user-facing text: CLI help, daemon usage output, runtime errors/warnings, and status messages across tools/drivers.

### Important symbols/configuration observed
- PO header metadata:
  - `Language: bg`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2021-01-04`
  - `X-Generator: Weblate 4.4`
- Many `#, c-format` entries with positional placeholders (`%1$s`, `%2$d`, etc.).
- Multiple `#, fuzzy` entries (translation may be outdated/uncertain).
- Many `msgstr ""` entries are untranslated in this chunk.
- Includes formatted multiline help/usage blocks (newlines and indentation are semantically important).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime `libintl` loading of `.mo` files).
- Libvirt codebase message IDs (`msgid`) generated from current source/POT.
- Formatting safety relies on gettext format checks (`c-format` correctness).

### Integration role
- Locale layer for libvirt components (e.g., virsh/admin CLI, virtlockd/virtlogd, domain/network/storage operations, migration/checkpoint/snapshot flows).
- If translation is missing/fuzzy, users may see English fallback while still using localized surrounding text.

### Risks in this chunk
- **Placeholder mismatch risk** in `c-format` strings (can cause runtime formatting issues or dropped translations).
- **Staleness risk**: PO revision is much older than POT date; likely drift vs newer libvirt messages.
- **Coverage risk**: high number of empty `msgstr` means partial localization quality.
- **Fuzzy entries** may carry incorrect semantics in critical error/help output.
- **CLI help block integrity** risk if whitespace/newlines are altered.

### Study notes
- Prioritize QA on:
  - `c-format` entries with reordered placeholders.
  - `fuzzy` entries and empty `msgstr`.
  - Daemon path/help blocks (`virtlockd`, `virtlogd`) and security-sensitive warnings (SSH host key verification, auth errors).
- For later chunks, track whether untranslated/fuzzy density stays high and whether terminology is consistent across domain/network/storage/migration verbs.

### Chunk 2: `chunk-bfbbad549f3b-00002-of-00004`

## `sources/virtualization-containers/libvirt/po/bg.po` (chunk `00002/00004`)

**Purpose**
- Bulgarian gettext catalog content for libvirt/virsh/virt-admin user-facing text.
- This chunk is heavily error/validation/help messaging, especially around migration, device models, networking, storage, auth/TLS, and QEMU capability checks.

**Important symbols/configuration**
- `msgid` = source English key; `msgstr` = Bulgarian translation (many still empty in this chunk).
- Flags:
  - `#, c-format` and `#, sh-format` indicate printf/shell-style placeholders must be preserved.
  - `#, fuzzy` marks uncertain/outdated translations.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu` are common and order-sensitive.
- Contains literal XML/CLI tokens (`<source>`, `<nat>`, `--option`, URI schemes) that must remain exact.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, fuzzy handling, msgfmt validation).
- Runtime consumers are libvirt daemons and CLI tools (virsh/virt-admin), across QEMU/Xen/VZ/bhyve-related code paths.
- Relies on correct format-string compatibility with C code emitting these messages.

**Integration role**
- Provides localized diagnostics and command help for operational flows: migration safety checks, domain/network/pool lifecycle ops, permissions/auth failures, TLS cert handling, and device compatibility constraints.
- This chunk reflects broad cross-module integration because messages reference many subsystems (NUMA, NVMe, PCI/USB/SCSI, snapshots, secrets, network filters, etc.).

**Risks**
- High untranslated volume (`msgstr ""`) means fallback to English, reducing localization coverage.
- `fuzzy` entries risk stale or semantically wrong Bulgarian text.
- Placeholder mismatch risk is critical (`%N$...` ordering/type); can cause broken output or runtime format issues.
- Technical terms and strict tokens (XML elements, option names, URI schemes) are easy to mistranslate and must not be altered.

**Study notes**
- Prioritize QA on `c-format`/`sh-format` entries first (automated placeholder checks).
- Review fuzzy entries in this chunk before filling empty strings.
- Keep canonical terms consistent for repeated patterns (`Missing`, `Unable to`, `Unsupported`, `Unknown`, `cannot ...`), since this chunk is dominated by structured diagnostics.

### Chunk 3: `chunk-bfbbad549f3b-00003-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/po/bg.po` (bytes `524288-786432`)

### Purpose
This chunk is part of libvirt’s Bulgarian gettext catalog (`.po`) and localizes user-facing strings (mostly errors/help text) for virsh/libvirt workflows.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source English string vs Bulgarian translation.
- `#, c-format`: string contains printf-style placeholders; many use positional forms like `%1$s`, `%2$d`.
- `#, fuzzy`: translation is tentative/outdated and not fully trusted.
- Many entries have empty `msgstr ""`, meaning untranslated in this segment.
- Includes multiline strings and newline-sensitive output text (event/log formatting).

### Dependencies
- GNU gettext tooling and runtime locale loading.
- Upstream libvirt message keys must remain stable enough for translation mapping.
- Formatting safety depends on `msgfmt` checks for placeholder compatibility.

### Integration Role
- Consumed by libvirt/virsh at runtime to present localized CLI/help/error output.
- This chunk specifically covers broad operational surfaces: CPU/memory tuning, migration, snapshots/checkpoints, disk/network/pool/device handling, QEMU/Xen/agent paths, and event reporting.

### Risks
- High untranslated volume in this chunk implies frequent fallback to English.
- `fuzzy` entries can produce semantically wrong guidance in failure paths.
- Placeholder mismatch risk (`%1$s` etc.) can cause runtime formatting errors or broken output.
- Inconsistent terminology across domain/network/pool/snapshot/device messages can confuse operators during incident response.

### Study Notes
- Prioritize review of high-impact strings: migration, storage, snapshot deletion, auth/security, and fatal errors.
- Run strict validation (`msgfmt --check-format`) after edits.
- Preserve positional placeholders and newline structure exactly.
- Build/maintain a Bulgarian glossary for recurring libvirt terms to improve consistency and reduce fuzzy churn.

### Chunk 4: `chunk-bfbbad549f3b-00004-of-00004`

## `sources/virtualization-containers/libvirt/po/bg.po` (chunk `00004/00004`)

### Purpose
This chunk is the tail of libvirt’s Bulgarian gettext catalog (`.po`), mainly covering `msgid` strings alphabetically around `r` through `z`. It localizes CLI/help text, validation errors, and runtime failures across libvirt subsystems.

### Important Symbols / Configuration
- PO mechanics:
  - `msgid` = source English string, `msgstr` = Bulgarian translation.
  - `#, c-format` marks strings with printf-style placeholders (often positional: `%1$s`, `%2$d`).
  - `#, fuzzy` indicates tentative/outdated translations needing review.
  - `#~` marks obsolete/removed historical entries.
- Content patterns in this chunk:
  - Capability/compatibility checks: “not supported with this QEMU binary”.
  - Strict validation rules: ranges, device types, URI schemes, vCPU limits, storage/network constraints.
  - Virsh command/help phrases: start/stop/reset/snapshot/save/restore/report/etc.
  - Remote/RPC guardrails: “returned number ... exceeds limit”.

### Dependencies
- GNU gettext/msgfmt tooling and locale runtime (`bg` locale).
- Upstream libvirt source strings (the `msgid` keys).
- Correct formatting compatibility with C/libvirt logging and error APIs (placeholder count/order must match source).

### Integration Role
- User-facing localization layer for libvirt/virsh errors and help output.
- Bridges many components (QEMU driver, storage pools/volumes, networking, migration, security labeling, CPU/vCPU topology, virtio/vhost/swtpm), but contains no executable logic itself.

### Risks
- Many entries remain untranslated (`msgstr ""`), causing English fallback and mixed-language UX.
- `fuzzy` translations may be semantically stale.
- `c-format` placeholder mismatch risk (wrong specifier/order) can produce incorrect output or runtime formatting issues.
- Obsolete `#~` entries can confuse reviewers if mistaken for active strings.

### Study Notes
- This chunk is useful as a cross-cut index of libvirt failure modes (migration, snapshot, storage, network, security, virtio, vCPU hotplug).
- For code tracing, search source by exact `msgid` text to locate emitting paths and validation logic.
- Prioritize QA on:
  - `c-format` + untranslated/fuzzy entries.
  - High-impact operational messages (migration, storage corruption/snapshot warnings, security context failures).
