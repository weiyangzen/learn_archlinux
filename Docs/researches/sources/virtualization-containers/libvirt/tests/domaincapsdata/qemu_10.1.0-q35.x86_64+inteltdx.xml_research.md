# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0-q35.x86_64+inteltdx.xml

Source group: `group-029705-193373aff89e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0-virt.aarch64.xml`
- **Purpose:** Test fixture for libvirt `domainCapabilities` parsing/formatting for QEMU 10.0.0 on `aarch64` (`virt-10.0`, KVM).
- **Important symbols/config:** `vcpu max=512`, EFI-only firmware, `secureBoot`/`enrolledKeys` toggles, `varstore=yes`, CPU modes (`host-passthrough`, `maximum`, `custom`), `host-model` unsupported, GIC v3 supported, launch security features unsupported.
- **Dependencies:** QEMU binary path (`/usr/bin/qemu-system-aarch64`), libvirt domaincaps XML schema, test harness comparing expected capabilities.
- **Integration role:** Baseline ARM virt capability snapshot used to guard regressions in capability detection and XML output.
- **Risks:** Fake firmware paths are placeholders; long `custom` CPU list has `usable='unknown'` (easy to misread as usable); duplicate-like fixtures can drift.
- **Study notes:** Device profile is modern virt-oriented (`virtio`, `nvme`, `virtiofs`, `tpm-tis`, `iommufd yes/no`) with no SEV/TDX/SGX.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0.aarch64.xml`
- **Purpose:** Second ARM64 fixture for QEMU 10.0.0 domaincaps behavior.
- **Important symbols/config:** Content matches the prior ARM64 fixture (`virt-10.0`, EFI-only, `varstore=yes`, GICv3, no launch security).
- **Dependencies:** Same as above: QEMU aarch64 capability probing + libvirt schema/tests.
- **Integration role:** Likely validates a parallel test path/name variant while preserving identical capability expectations.
- **Risks:** Near-duplicate fixture maintenance risk; inconsistent updates between this and `-virt` variant would create false failures/confusion.
- **Study notes:** If updating ARM capability expectations, diff these two files first to keep them intentionally aligned.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0.ppc64.xml`
- **Purpose:** PPC64 (`pseries-10.0`) capability snapshot for libvirt tests.
- **Important symbols/config:** `vcpu max=4096`; `varstore=no`; firmware enums empty; CPU `host-model` supported (`POWER8`, fallback allow), `maximum` mode unsupported; PPC TPM models (`tpm-spapr`, `spapr-tpm-proxy`); `iommufd` only `no`.
- **Dependencies:** `/usr/bin/qemu-system-ppc64`, pseries machine model semantics, libvirt domaincaps parsing.
- **Integration role:** Encodes PPC-specific capability differences vs x86/ARM (panic models, TPM model types, no GIC/vmcoreinfo).
- **Risks:** Empty firmware/secureBoot enums can be misinterpreted as parser bugs; architecture-specific fields (`maxphysaddr`, TPM model names) are easy regression points.
- **Study notes:** Crypto backend includes `lkcf`; `redirdev` is supported here (unlike some ARM variants).

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0.s390x.xml`
- **Purpose:** s390x (`s390-ccw-virtio-10.0`) domaincaps fixture, including confidential-compute signaling.
- **Important symbols/config:** `vcpu max=248`; `host-model` `gen16a-base` with extensive required feature list; rich `custom` model matrix with blocker lists for unsupported `gen17*`; `s390-pv=yes`; `launchSecurity` supports `s390-pv`.
- **Dependencies:** `/usr/bin/qemu-system-s390x`, IBM Z CPU model catalog exposed by QEMU, libvirt CPU-model compatibility logic.
- **Integration role:** High-value regression guard for complex CPU model/blocker serialization and s390 protected virtualization feature exposure.
- **Risks:** Very large feature/blocker sets are brittle; missing/renamed CPU feature strings can break tests noisily; TPM is fully unsupported here.
- **Study notes:** Distinctive combo is `s390-pv` plus launch security enabled while many other global security features remain `no`.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0.x86_64+amdsev.xml`
- **Purpose:** x86_64 capability fixture representing an AMD SEV-capable host.
- **Important symbols/config:** `pc-i440fx-10.0`; `host-model=EPYC-Genoa`; `sev supported=yes` with `cbitpos`, `reducedPhysBits`, guest limits, and `cpu0Id`; `launchSecurity` supports `sev` and `sev-snp`; Hyper-V feature/default block present.
- **Dependencies:** `/usr/bin/qemu-system-x86_64`, KVM+SEV host capability probing, libvirt launch-security feature mapping.
- **Integration role:** Validates that SEV/SEV-SNP fields are emitted and wired into launchSecurity while preserving general x86 device/cpu capability layout.
- **Risks:** SEV numeric limits/IDs are host-sensitive and easy to stale; enormous custom CPU model table may mask small but meaningful blocker changes.
- **Study notes:** Compared to non-SEV x86 fixture, this one explicitly exposes SEV metadata and typically newer AMD host-model baseline.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0.x86_64.xml`
- **Purpose:** Baseline x86_64 (`pc-i440fx-10.0`) domaincaps fixture without SEV.
- **Important symbols/config:** `host-model=EPYC-Rome`; `sev=no`; `launchSecurity=no`; Hyper-V block enabled; extensive custom-model blocker matrix (many Intel/AMD models blocked by missing mitigations/features like `spec-ctrl`, `xsaves`, AVX-512 subsets, etc.).
- **Dependencies:** Same x86 QEMU/libvirt stack as above, but on a host profile lacking SEV exposure.
- **Integration role:** Control sample for generic x86 capability behavior and CPU compatibility resolution in tests.
- **Risks:** Huge blocker lists are high-churn across QEMU/host CPU updates; easy to introduce accidental reorder/diff noise.
- **Study notes:** Strongly host-dependent fixture; use side-by-side diff with `+amdsev` to isolate security-feature deltas from generic x86 noise.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0-q35.x86_64+inteltdx.xml`
- **Purpose:** QEMU 10.1.0 `pc-q35-10.1` x86 fixture representing Intel TDX-capable environment.
- **Important symbols/config:** `vcpu max=4096`; firmware supports secure boot and `varstore`; `host-model=GraniteRapids` with many VMX/security requirements; `tdx=yes`; `launchSecurity sectype=tdx`; `sgx=yes` with section sizing; Hyper-V includes `evmcs`.
- **Dependencies:** Q35 machine type behavior, Intel VMX/TDX/SGX capability reporting from QEMU/KVM, libvirt launchSecurity/SGX serializers.
- **Integration role:** Regression target for Intel confidential computing and modern q35 capability surface (including altered device buses/graphics/redirector support).
- **Risks:** Mixed enable/disable of mitigation flags in host-model is subtle; SGX section sizes are platform-specific; many AMD models intentionally unusable and could be misread as parser failure.
- **Study notes:** Notable deltas vs older i440fx fixtures: q35 bus profile, reduced graphics/channel options, `redirdev=no`, `crypto backend=builtin` only, and first-class `tdx`/`sgx` exposure.

