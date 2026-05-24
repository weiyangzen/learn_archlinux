# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.xml

Source group: `group-029762-87223edbd586`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.xml`

**Purpose**
- Golden capability snapshot for libvirt QEMU capability tests (`qemucapabilitiesdata`) targeting QEMU `v7.2.0` on `x86_64`.
- Encodes expected probe results so parser/feature-gating logic can be regression-tested without live probing.

**Important symbols / configuration**
- Root metadata: `<qemuCaps>`, `<emulator>/usr/bin/qemu-system-x86_64</emulator>`, `<version>7002000</version>`, `<package>v7.2.0</package>`, `<arch>x86_64</arch>`.
- Global feature surface: large `<flag name='...'>` set covering accel, devices, storage/network, memory backends, migration, security, confidential guest support, stats/QMP APIs.
- CPU capability matrices:
  - `<hostCPU type='kvm' ...>` with many `<property>` flags and migratability markers.
  - `<hostCPU type='tcg' ...>` separate emulated CPU capability profile.
  - `<cpu type='kvm|tcg' name='...'>` entries with `usable='yes|no'` and `<blocker>` reasons.
- Machine type catalog:
  - Extensive `<machine type='kvm'>` and `<machine type='tcg'>` lists.
  - Default aliases: `pc-i440fx-7.2` (`alias='pc'`) and `pc-q35-7.2` (`alias='q35'`), plus `microvm`, `isapc`, `x-remote`.

**Dependencies**
- Depends on QEMU 7.2.0 capability schema and naming conventions.
- Captures host-influenced KVM CPU reality (here AMD host: `AuthenticAMD`, model-id Ryzen 9 3900X) and TCG-emulated profile.
- Consumed by libvirt test code that parses capability XML and validates feature/model/machine decisions.

**Integration role**
- Acts as fixture input for unit/integration tests of:
  - capability parsing,
  - CPU model usability/blocker handling,
  - machine-type availability/default selection,
  - feature flags that drive domain XML validation and command-line generation paths.

**Risks / maintenance concerns**
- High churn risk: tightly coupled to exact QEMU version/feature names.
- Host-specific KVM details (microcode, CPU flags, migratability) can make fixture updates noisy.
- Very large file increases review difficulty; repeated blocker entries can hide accidental regressions.
- Divergence risk between `kvm` and `tcg` sections if updates are partial.

**Study notes**
- Clear split between acceleration modes: many models usable under KVM but not under TCG (or blocked for different reasons).
- Intel server/client model families are mostly `usable='no'` on this AMD snapshot due to missing Intel-centric features (`pcid`, `invpcid`, AVX-512 variants, `spec-ctrl`, etc.).
- `cpu type='tcg' name='host'` is explicitly unusable with blocker `kvm`, confirming host passthrough semantics differ for TCG.
- Machine catalog preserves broad backward compatibility across many historical `pc-i440fx-*` and `pc-q35-*` versions, including deprecated entries.

