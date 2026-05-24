## CHUNK Notes: `sources/virtualization-containers/libvirt/po/sv.po` (chunk-8cadaa90d75e-00002-of-00006)

### Purpose
This chunk is a Swedish (`sv`) gettext catalog segment for libvirt user-facing text: runtime errors, validation failures, authorization messages, command help, and status output. It localizes both daemon/API diagnostics and `virsh` CLI text.

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: English source string to Swedish translation mapping.
- Format flags:
  - `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$zu`.
  - `#, sh-format` for shell-script placeholders like `$uri`, `$name`.
- Embedded syntax that must stay intact:
  - CLI flags/options (`--live`, `--type`, `--set`, etc.).
  - XML snippets (`<ip>`, `<forward>`, `<nat>`, `<address>`, etc.).
  - Protocol/driver tokens (`QEMU`, `TLS`, `NUMA`, `SASL`, `SEV`, `TPM`, `NVRAM`).
- Many strings are policy-gated (“requires authorization”), indicating RBAC/polkit surfaced text.

### Dependency and integration role
- Depends on gettext/i18n tooling (`.po` compilation to `.mo`) and libvirt’s runtime locale selection.
- Integrated across:
  - Hypervisor driver layers (QEMU/KVM, Xen/libxenlight, VZ, bhyve, LXC, Cloud Hypervisor references).
  - Device/network/storage management paths.
  - Migration, snapshot, security, and monitoring command flows.
- This file is not logic, but it is operationally critical for diagnostics and operator UX.

### Notable content coverage in this chunk
- Heavy concentration of:
  - `Failed to ...` operational failures.
  - `Invalid ...`, `Missing ...`, `Malformed ...` input/schema validation errors.
  - Capability/compatibility constraints (“not supported by this QEMU binary/platform/driver”).
  - Domain/network/pool lifecycle verbs (start/stop/save/suspend/migrate/snapshot/revert).
  - Source-vs-target mismatch checks for migration compatibility.

### Risks in this chunk
- **Placeholder integrity risk**: any `%` token mismatch, order change, or type mismatch can break formatting at runtime.
- **Semantic drift risk**: security/authorization and migration warnings must stay precise.
- **Terminology consistency risk**: mixed technical terms (e.g., virtio/virio typo in source or translation context) can confuse operators.
- **Escaping/markup risk**: XML tags, quotes, and newline escapes (`\n`) must remain valid.
- **Chunk boundary risk**: this excerpt ends mid-entry (`"Target domain controller count ..."`), so local review cannot confirm completeness around boundary messages.

### Study notes
- Best reviewed by buckets:
  1. Formatting-safe strings (`c-format`, `sh-format`).
  2. Security/policy language.
  3. Migration/source-target diff diagnostics.
  4. CLI help text and option semantics.
- For QA, prioritize automated checks for placeholder parity and manual spot checks on high-impact warnings/errors.
