## `sources/virtualization-containers/libvirt/po/fr.po` (chunk `53fed22f3cfd-00003-of-00006`)

### Purpose
French localization catalog (`gettext` `.po`) for libvirt user-facing text: runtime errors, capability/validation failures, and CLI help/usage strings. This chunk is a mid-file slice, not a full file view.

### Important symbols/configuration
- `msgid`/`msgstr` pairs map English source strings to French translations.
- `#, c-format` and placeholders like `%1$s`, `%1$zu`, `%1$lld` indicate positional C `printf` formatting that translations must preserve exactly.
- Empty `msgstr ""` entries indicate untranslated strings in this locale chunk.

### Dependencies
- GNU gettext toolchain (`xgettext`/`msgfmt`) and libintl runtime locale loading.
- Upstream libvirt source strings (errors/help emitted by drivers, migration logic, virsh/virt-admin commands).

### Integration role
- Directly affects operator UX in French for:
  - Domain migration compatibility checks (`Target domain ... does not match source`).
  - Device/backend support validation (QEMU, VFIO, USB, TLS, storage, network).
  - Authorization and policy prompts.
  - Virsh/virt-admin help/usage text.
- No control-flow logic here, but this file strongly affects diagnosability and supportability.

### Risks
- Placeholder mismatch risk: any wrong `%...` token/order can cause malformed output or runtime formatting faults.
- Coverage gaps: several untranslated `msgstr ""` entries reduce localization completeness.
- Terminology quality risk: some translated strings appear awkward/inconsistent, which can confuse troubleshooting.
- Upstream churn risk: newly added `msgid`s (e.g., newer backend/features) may lag translation and create mixed-language output.

### Study notes
- This chunk is heavily clustered around:
  - Migration/device equivalence checks.
  - “Unable to …” system/IO/network/crypto failures.
  - “Unknown/Unsupported/Unexpected …” validation categories.
  - CLI usage/help and authorization requirements.
- Good audit targets for later passes:
  - Untranslated entries.
  - Consistency of technical nouns (domain, backend, controller, snapshot, checkpoint).
  - Strict verification of all positional format specifiers in translated strings.
