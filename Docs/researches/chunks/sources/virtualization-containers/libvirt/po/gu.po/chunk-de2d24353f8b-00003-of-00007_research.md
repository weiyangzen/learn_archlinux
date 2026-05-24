## File: `sources/virtualization-containers/libvirt/po/gu.po` (chunk 3/7, bytes 524288–786432)

- **Purpose**: Gujarati localization catalog (`gettext` PO) for libvirt/virsh/admin error messages, command help text, and status output. This chunk covers a large mid-file span (roughly `Read...` through `Volume name...`), heavily focused on runtime diagnostics.
- **Important symbols/configuration**: Repeated `msgid`/`msgstr` pairs, `#, c-format` placeholders (`%1$s`, `%1$d`, etc.), and many `#, fuzzy` flags indicating uncertain/outdated translations. Includes many untranslated entries (`msgstr ""`), which will fall back to English at runtime.
- **Dependency surface**: Depends on libvirt source message keys staying stable, gettext toolchain (`msgfmt`/`xgettext` workflow), and placeholder-order correctness for formatted strings. Also implicitly tied to driver-specific subsystems (QEMU, VZ, VirtualBox, CH, VFIO, TLS, migration, storage, network, node devices).
- **Integration role**: User-facing text layer for CLI/daemon interactions, especially authorization failures, capability checks, migration compatibility mismatches, device model support constraints, and extensive `Unable to ...` failure paths.
- **Risks observed in this chunk**:
  - High volume of `fuzzy`/empty translations can produce mixed-language UX and unclear operator guidance.
  - `c-format` strings are error-prone; placeholder mismatch/order mistakes can break formatting or produce misleading errors.
  - Security/ops-critical messages (TLS cert handling, authz requirements, secure boot, VFIO, migration safety) require precise translation to avoid misconfiguration.
  - Terminology consistency risk across similar errors (`Unsupported`, `Unknown`, `Unable to`) may affect troubleshooting quality.
- **Study notes**:
  - This is localization data, not control-flow logic; research value is in mapping operational domains and error taxonomies.
  - Chunk content suggests broad libvirt feature coverage in Gujarati, including newer capabilities (threadpool/client limits, passt backend, launch security, dirty-rate, resctrl, TLS cert validation guidance).
  - Follow-up review should prioritize `fuzzy` + empty `msgstr` entries and validate format-string correctness with `msgfmt --check-format`.
