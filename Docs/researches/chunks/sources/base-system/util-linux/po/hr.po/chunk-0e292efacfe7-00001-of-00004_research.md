## `sources/base-system/util-linux/po/hr.po` (chunk `00001/00004`)
### Purpose
Croatian gettext catalog for `util-linux` user-facing strings. This chunk covers a large cross-section of CLI/help/error text for disk/partition tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkfs*`, `mkswap`, `fsck*`) plus shared libs (`libfdisk`, `libmount`, common `include/*.h`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux 2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-16`
  - `Language: hr`, `charset=UTF-8`
  - `Plural-Forms: nplurals=3; ...`
- `msgid` / `msgstr` pairs keyed by source references (e.g., `disk-utils/fdisk.c:...`).
- `#, fuzzy` markers indicate uncertain/outdated translations.
- Some entries are untranslated (`msgstr ""`) in this chunk (e.g., a few newer strings), signaling pending localization work.

### Dependencies
- GNU gettext toolchain semantics (`xgettext`, `msgmerge`, `msgfmt`).
- Tight coupling to upstream source paths and format strings (`%s`, `%ju`, `%<PRIu64>`, etc.).
- Runtime consumers: many `util-linux` binaries and shared libraries that emit these strings.

### Integration role
Acts as the Croatian localization layer across core system utilities, especially high-risk storage workflows. It influences:
- interactive confirmations and warnings,
- command usage/help output,
- error diagnostics from low-level disk/filesystem operations.

### Risks
- **Safety/UX risk:** mistranslated or fuzzy prompts in destructive tools (`fdisk`/`sfdisk`) can cause operator mistakes.
- **Formatting risk:** any placeholder mismatch in translated strings can break output or crash formatting paths.
- **Drift risk:** `POT` is newer than `PO`; new upstream messages may remain untranslated or fuzzy.
- **Terminology inconsistency:** mixed borrowing/transliteration (`bootable`, `layout`, `IOCTL`, etc.) may reduce clarity.

### Study notes
- Prioritize review of:
  - destructive-action confirmations,
  - partition-table warnings,
  - `libmount` failure diagnostics.
- Run `msgfmt --check-format` and fuzzy/untranslated audits before release.
- For future research chunks, track consistency of key terms across all `disk-utils` and `libfdisk` families.
