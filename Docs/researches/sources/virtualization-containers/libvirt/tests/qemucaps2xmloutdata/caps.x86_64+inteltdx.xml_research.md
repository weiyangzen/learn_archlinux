# Research: sources/virtualization-containers/libvirt/tests/qemucaps2xmloutdata/caps.x86_64+inteltdx.xml

Source group: `group-029774-08c39528f90d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `caps.aarch64+hvf.xml`
- **Purpose**: Golden test output for libvirt capability XML on `aarch64` when accelerator domain is `hvf` (Apple Hypervisor Framework path).
- **Important symbols/config**: `host/cpu/arch=aarch64`; guest `arch name='aarch64'`, `wordsize=64`, emulator `/usr/bin/qemu-system-aarch64`; domains: `qemu`, `hvf`; features include `acpi`, `cpuselection`, `deviceboot`, `disksnapshot`, `externalSnapshot`.
- **Dependencies**: QEMU aarch64 binary naming; libvirt qemucaps-to-XML serializer; test harness diffing expected XML.
- **Integration role**: Confirms domain-type selection logic can emit `hvf` instead of `kvm` for same arch.
- **Risks**: Platform-specific backend naming drift (`hvf`) can break expected fixtures.
- **Study notes**: Compare directly with `caps.aarch64.xml` to isolate accelerator-only delta.

### `caps.aarch64.xml`
- **Purpose**: Baseline `aarch64` capabilities fixture using `kvm`.
- **Important symbols/config**: Same as hvf variant except domain list is `qemu` + `kvm`.
- **Dependencies**: KVM-capable configuration assumptions in test data.
- **Integration role**: Reference baseline for ARM64 virt acceleration support in capability conversion tests.
- **Risks**: If default accel policy changes, this fixture may need synchronized update.
- **Study notes**: Use as canonical ARM64 expected output; diff against `+hvf` variant.

### `caps.armv7l.xml`
- **Purpose**: 32-bit ARM (`armv7l`) fixture for non-accelerated domain output.
- **Important symbols/config**: `wordsize=32`; emulator `/usr/bin/qemu-system-armv7l`; only `domain type='qemu'`; no `acpi`.
- **Dependencies**: ARMv7 emulator naming; feature gating per architecture.
- **Integration role**: Ensures serializer handles 32-bit guest arch and reduced feature surface.
- **Risks**: Missing accelerator/domain alternatives may hide regressions for optional backends.
- **Study notes**: Key contrast: no `kvm/hvf`, and feature list is slimmer than 64-bit arches.

### `caps.loongarch64.xml`
- **Purpose**: LoongArch64 fixture with accelerated and non-accelerated domains.
- **Important symbols/config**: `arch=loongarch64`, `wordsize=64`, emulator `/usr/bin/qemu-system-loongarch64`; domains `qemu` + `kvm`; includes `acpi`.
- **Dependencies**: LoongArch QEMU binary availability and libvirt arch mapping.
- **Integration role**: Validates newer/less-common arch support in shared conversion path.
- **Risks**: Emerging-arch capability semantics may evolve quickly.
- **Study notes**: Useful for checking architecture onboarding completeness in tests.

### `caps.ppc.xml`
- **Purpose**: 32-bit PowerPC fixture for basic QEMU domain capabilities.
- **Important symbols/config**: `arch=ppc`, `wordsize=32`, emulator `/usr/bin/qemu-system-ppc`; only `domain=qemu`; no `acpi`.
- **Dependencies**: PPC binary naming and architecture-specific feature filtering.
- **Integration role**: Covers legacy 32-bit PPC path in capability serialization.
- **Risks**: Legacy arch support may lag and silently diverge from real QEMU behavior.
- **Study notes**: Pair with `caps.ppc64.xml` to study 32/64-bit and accel differences.

### `caps.ppc64.xml`
- **Purpose**: 64-bit PowerPC fixture with KVM-enabled domain list.
- **Important symbols/config**: `arch=ppc64`, `wordsize=64`, emulator `/usr/bin/qemu-system-ppc64`; domains `qemu` + `kvm`.
- **Dependencies**: PPC64 KVM capability assumptions in test generation.
- **Integration role**: Ensures 64-bit PPC path emits accelerator options correctly.
- **Risks**: KVM availability is environment-dependent; fixture is static and may not reflect host reality.
- **Study notes**: Feature set remains minimal compared with x86/aarch64.

### `caps.riscv32.xml`
- **Purpose**: 32-bit RISC-V fixture for non-accelerated domain output.
- **Important symbols/config**: `arch=riscv32`, `wordsize=32`, emulator `/usr/bin/qemu-system-riscv32`; only `domain=qemu`; features omit `externalSnapshot`.
- **Dependencies**: RISC-V32 emulator naming; snapshot feature gating logic.
- **Integration role**: Guards serializer behavior for constrained/early-feature arch profile.
- **Risks**: Not having `externalSnapshot` is an intentional difference; easy to regress by broad feature refactors.
- **Study notes**: Compare with `caps.riscv64.xml` for feature asymmetry.

### `caps.riscv64.xml`
- **Purpose**: 64-bit RISC-V fixture with broader feature set than riscv32.
- **Important symbols/config**: `arch=riscv64`, `wordsize=64`, emulator `/usr/bin/qemu-system-riscv64`; only `domain=qemu`; includes `externalSnapshot`.
- **Dependencies**: RISC-V64 capability mapping in qemucaps conversion.
- **Integration role**: Captures 64-bit RISC-V expected capability XML variant.
- **Risks**: Domain list lacks `kvm`; backend enablement changes could require fixture updates.
- **Study notes**: Main delta vs riscv32 is feature completeness, not domain type.

### `caps.s390x.xml`
- **Purpose**: IBM Z (`s390x`) fixture with KVM-capable domain list.
- **Important symbols/config**: `arch=s390x`, `wordsize=64`, emulator `/usr/bin/qemu-system-s390x`; domains `qemu` + `kvm`; no `acpi/apic`.
- **Dependencies**: s390x QEMU naming and architecture-specific machine feature defaults.
- **Integration role**: Verifies non-x86 mainframe arch coverage in common capability serializer.
- **Risks**: Distinct platform semantics may be oversimplified in static fixture.
- **Study notes**: Good case for ensuring feature toggles are arch-conditional.

### `caps.sparc.xml`
- **Purpose**: 32-bit SPARC fixture for baseline QEMU domain support.
- **Important symbols/config**: `arch=sparc`, `wordsize=32`, emulator `/usr/bin/qemu-system-sparc`; only `domain=qemu`; includes `externalSnapshot`.
- **Dependencies**: SPARC emulator mapping in capability conversion.
- **Integration role**: Adds legacy SPARC coverage for serialization stability.
- **Risks**: Legacy architecture fixtures may become stale if removed upstream from active support.
- **Study notes**: Similar shape to other 32-bit fixtures but keeps `externalSnapshot`.

### `caps.x86_64+amdsev.xml`
- **Purpose**: x86_64 fixture variant named for AMD SEV scenario; output remains standard x86_64 capability envelope.
- **Important symbols/config**: `arch=x86_64`, emulator `/usr/bin/qemu-system-x86_64`; domains `qemu` + `kvm`; features include `acpi` and `apic`.
- **Dependencies**: x86_64 baseline capability generation; test naming convention tied to SEV-related input side.
- **Integration role**: Confirms that SEV-related qemucaps input does not alter this high-level capabilities XML in this test.
- **Risks**: Filename implies security feature context not visible in output; can confuse maintenance.
- **Study notes**: Compare with plain `caps.x86_64.xml` (likely intentionally identical).

### `caps.x86_64+hvf.xml`
- **Purpose**: x86_64 fixture for Hypervisor Framework accelerator path.
- **Important symbols/config**: Domains are `qemu` + `hvf` (instead of `kvm`); rest matches x86_64 baseline including `acpi/apic`.
- **Dependencies**: HVF backend naming and domain mapping logic.
- **Integration role**: Tests accelerator substitution on x86_64 while preserving common feature set.
- **Risks**: Backend token changes (`hvf`) can invalidate expected output quickly.
- **Study notes**: Direct comparator: `caps.x86_64.xml`.

### `caps.x86_64+inteltdx.xml`
- **Purpose**: x86_64 fixture variant for Intel TDX scenario, with baseline x86_64 capabilities structure.
- **Important symbols/config**: Domains `qemu` + `kvm`; includes `acpi/apic`; no explicit TDX element in this XML.
- **Dependencies**: Input-side qemucaps flags for TDX; serializer output scope limited to generic capabilities.
- **Integration role**: Guards against unintended capability XML drift under TDX-related inputs.
- **Risks**: Name/output mismatch may obscure why fixture exists.
- **Study notes**: Likely intentionally identical to baseline; useful as regression sentinel.

### `caps.x86_64+mshv.xml`
- **Purpose**: x86_64 fixture for Microsoft Hyper-V accelerator mapping.
- **Important symbols/config**: Domains `qemu` + `hyperv`; standard x86_64 features `acpi`, `apic`, snapshots, boot/cpu selection.
- **Dependencies**: Hyper-V backend domain naming (`hyperv`) in conversion code.
- **Integration role**: Validates non-KVM accelerator emission for x86_64.
- **Risks**: Inconsistent naming (`mshv` in file vs `hyperv` in XML) may cause confusion.
- **Study notes**: Compare against `+hvf` and baseline to isolate only domain-type differences.

### `caps.x86_64+sgx.xml`
- **Purpose**: x86_64 fixture variant tied to SGX scenario; capability XML stays baseline-shaped.
- **Important symbols/config**: Domains `qemu` + `kvm`; includes `acpi/apic`; no SGX-specific node present.
- **Dependencies**: SGX-related qemucaps input set, plus generic serializer path.
- **Integration role**: Regression guard that SGX-related capabilities do not change this particular output layer.
- **Risks**: Could be misread as testing SGX XML exposure, which is not shown here.
- **Study notes**: Another near-duplicate baseline fixture used for scenario isolation.

### `caps.x86_64.xml`
- **Purpose**: Canonical x86_64 baseline capability fixture.
- **Important symbols/config**: `arch=x86_64`, `wordsize=64`, emulator `/usr/bin/qemu-system-x86_64`; domains `qemu` + `kvm`; features include `acpi`, `apic`, `cpuselection`, `deviceboot`, `disksnapshot`, `externalSnapshot`.
- **Dependencies**: Core qemucaps conversion logic and x86_64 feature defaults.
- **Integration role**: Anchor expected output for many x86_64 variants; baseline for diff-driven tests.
- **Risks**: Because many variant fixtures mirror this, accidental broad changes can trigger large test churn.
- **Study notes**: Treat as reference specimen when validating x86_64-related fixture updates.

