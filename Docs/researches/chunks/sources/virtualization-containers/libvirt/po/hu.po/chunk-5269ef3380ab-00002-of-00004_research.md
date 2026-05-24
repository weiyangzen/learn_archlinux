## `sources/virtualization-containers/libvirt/po/hu.po` (chunk `chunk-5269ef3380ab-00002-of-00004`)

### Purpose
Hungarian gettext catalog segment for libvirt user-facing text: runtime errors, virsh/virt-admin help text, status messages, and authorization prompts.

### Important symbols / configuration
- `msgid` / `msgstr`: source English vs Hungarian translation.
- Flags:
  - `#, fuzzy`: translation likely stale/needs review.
  - `#, c-format`, `#, sh-format`: formatted strings with placeholders/shell vars.
- Heavy use of positional placeholders (`%1$s`, `%2$d`, `%1$zu`, etc.) and escaped newlines (`\n`), which must be preserved exactly.
- Many entries in this chunk have empty `msgstr` (untranslated), while some are translated.

### Dependencies
- Standard GNU gettext PO pipeline (`xgettext/msgmerge/msgfmt` behavior implied by structure/flags).
- Libvirt components emitting these strings (QEMU/Xen/VZ drivers, networking/storage subsystems, virsh/virt-admin CLIs).

### Integration role
- Provides localized output across:
  - Network/filter/port operations
  - Domain lifecycle and migration
  - Storage pool/volume actions
  - Security/auth/TLS/polkit messages
  - Capability/unsupported-feature diagnostics
- If untranslated, UI falls back to English `msgid`; translated `msgstr` is shown for Hungarian locale.

### Risks in this chunk
- `fuzzy` entries can carry incorrect/obsolete wording.
- Placeholder mismatch risk in formatted strings (type/order/count) can cause runtime formatting failures or wrong output.
- Inconsistent localization quality: mixed translated/untranslated messages.
- Chunk is partial (starts/ends mid-entry), so neighboring context and continuity checks are incomplete.

### Study notes
- This segment is dense with operational diagnostics; prioritize correctness over style.
- High-value review targets:
  - All `#, c-format` and `#, sh-format` entries.
  - Entries with `fuzzy`.
  - Long help/usage texts with multiline escapes.
- Useful verification step for full file later: run `msgfmt --check-format` and review untranslated/fuzzy counts.
