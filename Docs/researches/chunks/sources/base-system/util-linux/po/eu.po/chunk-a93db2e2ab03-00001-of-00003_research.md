## CHUNK: `sources/base-system/util-linux/po/eu.po` (bytes 0–262144)

### Purpose
- Basque (`eu`) gettext catalog for util-linux user-facing strings.
- Maps `msgid` (English source text) to `msgstr` (Basque translation) for many tools (notably `disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*` in this chunk).

### Important symbols / configuration
- PO header fields:
  - `Project-Id-Version: util-linux-ng 2.17.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2010-02-16`
  - `Content-Type: text/plain; charset=iso-8859-1`
- Frequent markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - Many `msgstr ""` entries indicate untranslated strings.
- Source references (`#:`) tie each string to concrete C files/lines across util-linux.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale lookup via libc/gettext).
- Upstream source string stability: any `msgid` change invalidates translation reuse.
- Runtime locale environment (`LANG`, `LC_MESSAGES`) determines whether this catalog is used.

### Integration role
- Acts as the Basque localization layer for CLI help text, warnings, prompts, and errors.
- Heavily impacts safety-critical UX in partitioning/filesystem commands (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `fsck`, etc.) where precise wording matters.

### Risks
- Header/version drift: very old `PO-Revision-Date` vs very new `POT-Creation-Date` suggests catalog lag.
- High `fuzzy` + empty translations can cause mixed-language output and potentially ambiguous guidance.
- Charset is `iso-8859-1`; if surrounding tooling assumes UTF-8, encoding/display issues are possible.
- Inconsistent terminology across many low-level storage/admin tools can increase operator error risk.

### Study notes
- This chunk is a partial view (chunk 1/3) but already shows broad coverage of disk, mount, and login subsystems.
- Priority audit targets:
  - `fuzzy` entries in destructive-operation prompts (write/erase/partition warnings).
  - Untranslated help/option text for `fdisk`/`sfdisk`/`mkswap`.
  - Encoding handling in build/install/runtime locale tests.
