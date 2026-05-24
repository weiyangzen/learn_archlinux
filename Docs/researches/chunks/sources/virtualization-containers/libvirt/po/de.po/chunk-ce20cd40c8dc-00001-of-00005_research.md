## `sources/virtualization-containers/libvirt/po/de.po` (chunk `00001/00005`)

### Purpose
German localization catalog (`.po`) for libvirt UI/CLI/help/error strings.  
This chunk covers file header metadata plus a large early body of `msgid`/`msgstr` pairs, including virsh command help, daemon usage text, and runtime error messages across domains/network/storage/QEMU paths.

### Important symbols/configuration
- PO header fields:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-02-19`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Weblate 5.10`
- Formatting-critical entries:
  - `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
  - Preserved newline/layout blocks for help text.
- Translation state markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - Many entries have empty `msgstr ""` (untranslated in this chunk).

### Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, runtime locale loading).
- libvirt source strings (`msgid`) generated from C and CLI/help code.
- Weblate/Fedora translation workflow (from metadata).

### Integration role
Provides German output for:
- virsh/admin help screens and command usage.
- daemon startup/config guidance (`virtlockd`, `virtlogd` paths/options).
- runtime diagnostics (migration, storage, networking, auth, domain lifecycle, etc.).
Affects operator UX, troubleshooting clarity, and scripted output expectations in `de` locale.

### Risks observed in this chunk
- Placeholder safety risk: any mismatch in `%n$` specifiers can break formatting at runtime.
- Semantic drift risk in fuzzy/legacy strings.
- Concrete likely translation defects visible here:
  - `virtlogd` default-path translations incorrectly mention `virtlockd` paths (copy/paste mismatch).
  - `%1$s: must be run as root` translated as “must **not** be run as root” (meaning inversion).
- Coverage risk: untranslated `msgstr ""` entries leave mixed-language UX.

### Study notes
- Validate with `msgfmt --check-format` and placeholder audits.
- Prioritize review of `#, fuzzy` and empty translations.
- Specifically re-check daemon path/help blocks and security-sensitive messages for semantic correctness.
- Chunk ends mid-message (`Host CPU...`), so full-context validation requires later chunks.
