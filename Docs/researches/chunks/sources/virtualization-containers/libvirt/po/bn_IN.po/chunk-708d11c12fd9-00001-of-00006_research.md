### `sources/virtualization-containers/libvirt/po/bn_IN.po` (Chunk `00001/00006`)

**Purpose**
- Bengali (India) gettext catalog for libvirt user-facing text: CLI help, daemon/runtime errors, validation errors, and operational status messages.
- Localizes strings used across `virsh`, admin tools, drivers (QEMU/Xen/VirtualBox/etc.), network/storage/device management paths.

**Important symbols / configuration**
- PO header metadata present:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2020-06-24`
  - `Language: bn_IN`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Heavy use of `#, c-format` with positional specifiers (`%1$s`, `%2$d`, `%1$llu`) and escaped multiline text.
- Many entries are `#, fuzzy` or have empty `msgstr ""` (untranslated in this chunk).
- Includes option/help literals and path/env literals (`$XDG_CONFIG_HOME`, `$XDG_RUNTIME_DIR`) that must stay exact.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `msgmerge`) and libvirt i18n plumbing (`gettext`/`libintl` usage in C code).
- Depends on source `msgid` stability from libvirt templates (`.pot` generation).

**Integration role**
- Runtime localization layer for libvirt diagnostics and command help.
- Affects operator UX, troubleshooting clarity, and script-facing message consistency for bn_IN locale users.

**Risks**
- Placeholder/tag mismatch in translated `c-format` strings can break formatting or fail validation.
- Stale translation base (`PO-Revision-Date` much older than POT date) suggests feature drift; many new strings likely untranslated.
- `fuzzy` entries may be semantically wrong; observed command-help phrasing inconsistencies.
- Empty translations fallback to English, producing mixed-language output.

**Study notes**
- For updates, prioritize `msgfmt --check-format` safety and preserve placeholders, XML-like fragments, option flags, and numeric ranges exactly.
- Start with high-impact domains in this chunk: migration, auth/TLS, disk/network/device lifecycle, and failure-path messages.
- This is only chunk 1; final quality assessment needs cross-check against remaining chunks for consistency and completion.
