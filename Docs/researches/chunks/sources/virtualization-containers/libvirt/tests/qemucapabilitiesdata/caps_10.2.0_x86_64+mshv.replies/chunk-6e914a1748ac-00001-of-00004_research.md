## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies` (bytes `0-262144`)

### Purpose
- Captured QMP reply fixture (inferred from `tests/qemucapabilitiesdata/*.replies`) for a QEMU instance reporting:
  - version `10.2.0` (`package: v10.2.0`)
  - target arch `x86_64`
  - schema/capability surface including `mshv` accelerator support.
- Used to drive/libvirt capability parsing tests against a fixed, reproducible QMP schema snapshot.

### Important Symbols / Configuration Seen
- Initial handshake flow:
  - `qmp_capabilities`
  - `query-version`
  - `query-target`
  - `query-qmp-schema`
- Large `query-qmp-schema` response includes:
  - `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin` meta-types.
  - Extensive command coverage: block layer (`blockdev-*`, `query-block*`), migration (`migrate*`, `query-migrate*`), device hotplug (`device_add/del`), memory/NUMA, CPU model queries, SEV/SGX, CXL injection commands, networking (`netdev_add/del`), display/VNC, tracing, stats, etc.
- Feature flags embedded in schema entries:
  - `unstable` and `deprecated` markers are frequent and important for capability gating.
- Accelerator enum includes: `hvf`, `kvm`, `mshv`, `nvmm`, `qtest`, `tcg`, `whpx`, `xen`.

### Dependencies
- QEMU QMP protocol and QAPI schema shape for `v10.2.0`.
- Libvirt test code that parses these replies and maps schema presence/flags to internal `qemuCaps` decisions.
- Host/accelerator build options influence which commands/types are present (here includes `mshv` path).

### Integration Role
- Acts as a golden-input artifact for regression testing of libvirt’s capability detection logic.
- Provides deterministic coverage for version/arch/accelerator-specific behavior without requiring live QEMU during unit-style parsing tests.

### Risks
- High churn risk: QMP schema evolves frequently; command/type additions/removals can invalidate expectations.
- `unstable`/`deprecated` entries can cause fragile tests if assertions are too strict.
- Environment skew risk: this fixture is specific to `x86_64+mshv`; using it for other accelerators/arches may mislead capability assumptions.
- This chunk is partial and ends mid-structure, so complete type graph/closure is not yet visible.

### Study Notes
- Treat numeric type names (`"185"`, `"307"`, etc.) as schema-internal references in this capture; follow `arg-type`/`ret-type` links to resolve command semantics.
- For capability research, prioritize:
  1. `query-accelerators` and accelerator enum/types.
  2. Migration + block job commands/events (common libvirt gating points).
  3. Security/attestation surfaces (`query-sev*`, `query-sgx*`).
- When comparing with other fixtures, diff by:
  - command presence
  - enum values
  - feature tags (`unstable`/`deprecated`)
  - architecture/accelerator-specific branches.
