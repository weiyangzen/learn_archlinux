# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0-q35.x86_64+amdsev.xml

Source group: `group-029704-8052b23ca887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/bhyve_basic.x86_64.xml`
- **Purpose:** Minimal bhyve capability fixture for x86_64; exercises “mostly unsupported” paths.
- **Important symbols/config:** `domain=bhyve`, `path=/usr/sbin/bhyve`; no iothreads; `<os><loader supported='no'/>`; CPU modes all `supported='no'`; disks allowed (`disk`,`cdrom`) on `virtio`/`sata`; `graphics`/`video` disabled; console types `tcp`,`nmdm`; features (`gic`,`vmcoreinfo`,`genid`,`sev`,`sgx`) all disabled.
- **Dependencies:** Consumed by libvirt domainCapabilities parser/formatter tests for bhyve driver behavior.
- **Integration role:** Baseline negative-capability snapshot used to validate feature gating.
- **Risks:** Easy to regress if bhyve gains support and fixture is not updated; tests may overfit to “all no” CPU modes.
- **Study notes:** Compare directly with `bhyve_uefi` and `bhyve_fbuf` to isolate loader/UI capability deltas.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/bhyve_fbuf.x86_64.xml`
- **Purpose:** bhyve fixture with framebuffer/UEFI-like capability enabled.
- **Important symbols/config:** Loader enabled with `type=pflash`, `readonly=yes`, two loader paths; `graphics` enabled (`vnc`), `video` enabled (`gop`); other bhyve constraints same as basic.
- **Dependencies:** Same libvirt domaincaps test machinery, specifically UI + loader capability handling.
- **Integration role:** Regression target for bhyve graphics/video capability detection.
- **Risks:** Hardcoded fake loader paths can hide path-validation assumptions; narrow graphics/video enums can break if defaults expand.
- **Study notes:** Represents “feature-on” counterpart to `bhyve_basic`.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/bhyve_uefi.x86_64.xml`
- **Purpose:** bhyve fixture with UEFI loader support but without framebuffer graphics.
- **Important symbols/config:** Loader enabled (`pflash`, readonly yes) with two paths; `graphics` and `video` remain unsupported; console `tcp`/`nmdm`; CPU modes still all unsupported.
- **Dependencies:** bhyve domaincaps parsing tests focused on firmware/loader handling.
- **Integration role:** Separates firmware capability from graphics capability for bhyve.
- **Risks:** Similar structure to `bhyve_fbuf` can cause accidental fixture confusion in tests.
- **Study notes:** Key diff vs `bhyve_fbuf` is only graphics/video support state.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/empty.xml`
- **Purpose:** Minimal generic domainCapabilities fixture for parser resilience.
- **Important symbols/config:** `domain=kvm`, `machine=my-machine-type`, CPU modes all unsupported; empty `<devices/>`; only `sev`/`sgx` feature nodes present and disabled.
- **Dependencies:** Core XML parser/serializer tests, especially empty sections.
- **Integration role:** Ensures code handles sparse capability documents without crashes or implicit defaults.
- **Risks:** Too synthetic to reflect real drivers; may miss integration issues that appear only with populated enums.
- **Study notes:** Useful as a “null object” baseline when debugging parser behavior.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/libxl-xenfv.xml`
- **Purpose:** Xen HVM (`machine=xenfv`) capability snapshot via libxl path.
- **Important symbols/config:** `vcpu max=128`; loader supported with `rom`/`pflash`; disk buses `ide/scsi/xen`; graphics `sdl/vnc/spice`; video `vga/cirrus/xen`; hostdev includes `pciBackend=xen`; broad console transport enum.
- **Dependencies:** libvirt Xen/libxl domaincaps handling, especially device enum exposure and loader handling.
- **Integration role:** Fixture for xenfv capability mapping and UI/device compatibility checks.
- **Risks:** Xen-specific enums (`pciBackend=xen`) can drift with backend changes; broad console list is sensitive to ordering/normalization bugs.
- **Study notes:** Contrast with `libxl-xenpv` for loader and vCPU-limit differences.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/libxl-xenpv.xml`
- **Purpose:** Xen PV (`machine=xenpv`) capability snapshot.
- **Important symbols/config:** `vcpu max=512`; loader unsupported; otherwise device/hostdev/console enums largely match xenfv; CPU modes all unsupported.
- **Dependencies:** Xen PV domaincaps logic and mode-specific conditional output.
- **Integration role:** Validates PV vs FV divergence in loader support and capacity limits.
- **Risks:** High overlap with xenfv can mask accidental copy/paste changes; tests must assert the critical PV/FV deltas.
- **Study notes:** Primary semantic difference from xenfv is `loader supported='no'` and higher vCPU max.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0-q35.x86_64+amdsev.xml`
- **Purpose:** Rich KVM/Q35 capability fixture with AMD SEV/SEV-SNP enabled.
- **Important symbols/config:** `domain=kvm`, `machine=pc-q35-10.0`, `vcpu max=4096`, iothreads yes; firmware + loader + varstore support; large CPU model matrix with blockers; memory backing (`file/anonymous/memfd`); broad device enums (disk, graphics, hostdev, rng, fs, tpm, console, etc.); `features.sev supported='yes'` with `cbitpos/reducedPhysBits/maxGuests/maxESGuests/cpu0Id`; `launchSecurity sectype={sev,sev-snp}`.
- **Dependencies:** QEMU driver capability probing, CPU model usability logic, launch security/SEV plumbing, XML parsing for massive enum sets.
- **Integration role:** High-fidelity regression fixture for modern KVM host capabilities including confidential-compute paths.
- **Risks:** Very large static CPU/blocker matrix is brittle and expensive to maintain; tiny ordering or capability drift can cause noisy test failures.
- **Study notes:** Use as “maximal KVM” reference; compare with non-SEV q35 fixture to isolate confidential-compute toggles.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0-q35.x86_64.xml`
- **Purpose:** Rich KVM/Q35 capability fixture without SEV/launch security.
- **Important symbols/config:** Same broad topology as SEV variant (vcpu 4096, iothreads yes, firmware+loader+varstore, big CPU model/blockers, extensive device enums, Hyper-V feature defaults); `sev supported='no'`; `launchSecurity supported='no'`.
- **Dependencies:** Same QEMU/KVM domaincaps stack minus SEV-specific probing expectations.
- **Integration role:** Control fixture for “modern KVM without confidential VM support.”
- **Risks:** Near-duplicate of SEV file; divergence mistakes are common if updates are applied to only one.
- **Study notes:** Best diff target for validating that only SEV/launch-security-related nodes change.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0-tcg.x86_64+amdsev.xml`
- **Purpose:** TCG (software emulation) capability fixture with SEV/launchSecurity advertised.
- **Important symbols/config:** `domain=qemu`, `machine=pc-i440fx-10.0`, `vcpu max=255`; firmware supports only secureBoot/enrolledKeys `no`; `varstore supported='no'`; `host-passthrough` unsupported, `maximum` and `host-model` supported; huge CPU custom model/blocker list; broad device enums; `sev supported='yes'` and `launchSecurity` supports `sev`,`sev-snp`.
- **Dependencies:** QEMU TCG capability generation and parsing; feature matrix handling where accel type changes CPU/firmware semantics.
- **Integration role:** Regression case for accel-specific differences (TCG vs KVM) while retaining SEV metadata paths.
- **Risks:** Semantically surprising combo (TCG + SEV) can confuse assumptions in downstream logic; high duplication with non-SEV TCG fixture.
- **Study notes:** Focus on accel-driven constraints: lower vCPU cap, no host-passthrough, no varstore, secureBoot=no only.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.0.0-tcg.x86_64.xml`
- **Purpose:** Baseline TCG capability fixture without SEV/launch security.
- **Important symbols/config:** Same TCG profile as above (`domain=qemu`, `i440fx`, `vcpu 255`, secureBoot/enrolledKeys only `no`, varstore no, host-passthrough no, maximum yes, large custom CPU matrix); `sev` and `launchSecurity` disabled.
- **Dependencies:** TCG path in libvirt QEMU capability detection and XML handling.
- **Integration role:** Non-confidential counterpart for TCG capability regression tests.
- **Risks:** Massive duplicated CPU block is error-prone and can produce false-positive diffs if regeneration is inconsistent.
- **Study notes:** Pairwise diff with `tcg+amdsev` should mostly isolate `features.sev` and `launchSecurity`.

