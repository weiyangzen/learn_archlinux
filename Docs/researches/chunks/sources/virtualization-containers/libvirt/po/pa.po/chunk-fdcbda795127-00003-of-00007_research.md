## File: `sources/virtualization-containers/libvirt/po/pa.po` (CHUNK `00003/00007`)

### Purpose
This chunk is part of the Punjabi (`pa`) gettext catalog for libvirt/virsh/virt-admin messages. It maps English `msgid` strings to localized `msgstr` strings used at runtime for CLI output, errors, authorization prompts, migration diagnostics, and capability checks.

### Important Symbols / Configuration
- `msgid` / `msgstr`: canonical source string and Punjabi translation.
- Flags:
  - `#, fuzzy`: translation is tentative/outdated and needs review.
  - `#, c-format`, `#, sh-format`: format-placeholder compatibility is required.
- Positional format tokens like `%1$s`, `%2$d`, `%1$llu` are heavily used and must be preserved exactly.
- Multi-line and escaped content appears (`\n`, wrapped help text), including virsh usage blocks and command descriptions.
- Many entries have empty `msgstr ""` (untranslated in this locale segment).

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, `msgmerge`) for catalog validation/build.
- libvirt source message IDs in C code and shell helpers; this file depends on exact ID stability.
- Runtime locale selection (`pa`) in libvirt clients/daemons.

### Integration Role
- Provides end-user localization for:
  - Driver capability/unsupported-feature messages (notably `vz`, `qemu`, `vbox`, `bhyve`, Xen, VFIO, TPM, USB, migration).
  - Auth/policy/authorization messages (“requires authorization” class).
  - Snapshot/storage/network/domain lifecycle operations.
  - Extensive “Unable to …” operational error surface.
- This chunk appears in the `S`/`T`/`U`/`V`/`W`/`X` and early `a`/`b`/`c` lexical region of the catalog.

### Risks
- High count of `fuzzy` entries suggests stale or low-confidence translations.
- Empty `msgstr` entries cause fallback to English, reducing localization coverage.
- Placeholder mismatch risk in formatted strings (`c-format`/`sh-format`) can cause runtime formatting errors.
- Inconsistent Punjabi phrasing/terminology across similar error families may hurt operator comprehension.
- Chunk ends mid-entry, so local completeness cannot be assumed from this slice alone.

### Study Notes
- Prioritize review of `fuzzy` + `c-format` entries first (highest breakage/usability risk).
- Run strict checks: `msgfmt --check --check-format` on full `pa.po`.
- Diff against current POT and a mature locale to find untranslated or drifted strings.
- Cluster-review repeated families (“Target ... does not match source”, “Unable to ...”) for terminology consistency.
- Verify shell-format variables (`$name`, `$uri`) remain intact in Punjabi strings.
