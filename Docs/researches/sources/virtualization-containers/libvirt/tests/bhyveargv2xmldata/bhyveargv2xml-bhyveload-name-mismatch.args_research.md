# Research: sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-name-mismatch.args

Source group: `group-029680-f714a3144561`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-acpiapic.args`
- Purpose: positive argv fixture validating ACPI/APIC feature extraction from `bhyve` CLI.
- Key config/integration/risk: `-A -I` plus baseline `-c/-m/-s hostbridge` should map to `<features><acpi/><apic/></features>`; depends on bhyve argv tokenizer and feature-flag parser; risk is flag semantic drift in bhyve versions.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-acpiapic.xml`
- Purpose: expected libvirt domain XML for ACPI/APIC-enabled run.
- Key config/integration/risk: confirms default clock `localtime`, destroy lifecycle policy, and explicit `<acpi/><apic/>`; integration role is golden output for converter regression checks; study note: absence of devices ensures feature parsing is isolated.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-ahci-hd.args`
- Purpose: validates AHCI disk CLI decoding.
- Key config/integration/risk: `-s 2:0,ahci-hd,/tmp/freebsd.img` should become SATA disk; parser must split PCI addr, backend type, and path; risk is misclassifying AHCI disk as virtio disk.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-ahci-hd.xml`
- Purpose: golden XML for AHCI disk mapping.
- Key config/integration/risk: expects `<disk device='disk'>`, `bus='sata'`, `target dev='sda'`, PCI slot `0x02`; integration check for bus-specific target naming; risk is target naming regressions (`sda` vs `vda`).

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-base.args`
- Purpose: minimal happy-path bhyve command fixture.
- Key config/integration/risk: baseline `-c 1 -m 214 -s 0:0,hostbridge` plus common `-H -P`; used as control case for many parser behaviors; risk is hidden coupling if defaults change.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-base.xml`
- Purpose: canonical baseline XML output with no extra devices/features.
- Key config/integration/risk: verifies memory conversion to `219136 KiB`, single vCPU, default UUID fixture value; integration anchor for comparing deltas in other tests.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-bootorder.args`
- Purpose: two-command fixture testing `bhyveload` + `bhyve` correlation and boot-device inference.
- Key config/integration/risk: loader `-d /tmp/disk2.img` should set boot order on second virtio disk; depends on multi-line command pairing logic; risk is incorrect boot disk selection when multiple disks exist.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-bootorder.xml`
- Purpose: expected XML where second disk has `<boot order='1'/>`.
- Key config/integration/risk: validates device-level boot marking, stable virtio naming (`vda`, `vdb`), and PCI slot sequencing; key integration guard for loader-run reconciliation logic.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-custom.args`
- Purpose: tests custom `bhyveload` arguments capture (not just `-d` path mode).
- Key config/integration/risk: loader command `-m 214 -S bhyve` should be preserved as bootloader args; depends on generic pre-run loader parsing; risk is argument loss or normalization errors.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-custom.xml`
- Purpose: golden XML for explicit bootloader fields.
- Key config/integration/risk: checks `<bootloader>` path and exact `<bootloader_args>` string retention; integration role is preserving raw loader semantics for round-trip fidelity.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-mem-mismatch.args`
- Purpose: negative fixture for loader-vs-run memory mismatch.
- Key config/integration/risk: `bhyveload -m 412` vs `bhyve -m 214`; converter should reject inconsistent VM definition inputs; risk is accepting contradictory state and generating misleading XML.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-memsize-fail.args`
- Purpose: negative fixture for invalid loader memory token.
- Key config/integration/risk: `-m bogus` in loader path should fail parse early; integration check for numeric validation shared across loader/run command parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-name-mismatch.args`
- Purpose: negative fixture for VM name mismatch between loader and run command.
- Key config/integration/risk: loader uses `bhyve`, runner uses `othervm`; parser should treat as incompatible command pair; risk is cross-VM command stitching.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-vda.args`
- Purpose: positive fixture for single loader disk + single virtio disk.
- Key config/integration/risk: loader `-d` disk matches run disk path; expected no explicit boot order tag here; tests normal pairing path before multi-disk complexity.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyveload-vda.xml`
- Purpose: expected XML for simple `bhyveload` + virtio disk case.
- Key config/integration/risk: validates virtio disk creation (`vda`) without boot-order override; integration baseline for loader-assisted boot path.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyverun-mem-mismatch.args`
- Purpose: negative fixture where command order is reversed and memory values disagree.
- Key config/integration/risk: `bhyve` first (`-m 412`) then `bhyveload` (`-m 214`); parser should still detect mismatch independent of order; risk is order-dependent validation bug.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-bhyverun-name-mismatch.args`
- Purpose: negative fixture for reversed order with name mismatch.
- Key config/integration/risk: `bhyve` VM name differs from later loader VM name; integration check for identity validation in either parse direction.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-cdrom.args`
- Purpose: validates AHCI CD-ROM device parsing.
- Key config/integration/risk: `-s 2:0,ahci-cd,/tmp/freebsd.iso` should map to disk `device='cdrom'` on SATA bus; risk is wrong device type (`disk` vs `cdrom`).

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-cdrom.xml`
- Purpose: golden XML for CD-ROM mapping.
- Key config/integration/risk: confirms `<disk device='cdrom'>`, source ISO path, SATA target `sda`, slot `0x02`; study note: target naming same as AHCI HDD, differentiated by device attribute.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-console.args`
- Purpose: tests serial console extraction from LPC `-l comN,/dev/nmdm*`.
- Key config/integration/risk: with `-s 1,lpc`, `com1` and `com2` endpoints should generate two serial devices; risk is nmdm master/slave suffix handling (`A/B`) and port indexing.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-console.xml`
- Purpose: expected XML for two nmdm serial ports.
- Key config/integration/risk: verifies `type='nmdm'`, swapped slave endpoint derivation, target ports `0/1`; integration-critical for FreeBSD console automation.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-console2.args`
- Purpose: likely negative fixture for unsupported nmdm suffixes (`C/D`).
- Key config/integration/risk: parser probably accepts only `A/B` endpoint pairing semantics; study note: no companion XML suggests expected failure or ignore behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-console3.args`
- Purpose: likely negative/edge fixture for excessive serial definitions.
- Key config/integration/risk: includes `com3` beyond expected two-port mapping in this test family; risk is partial parse or unsafe overflow in serial-slot assignment.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-console4.args`
- Purpose: negative fixture for non-nmdm console paths.
- Key config/integration/risk: `/dev/whatever*` should fail nmdm backend recognition; integration role is strict backend validation and avoiding incorrect serial XML emission.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-custom-loader.args`
- Purpose: validates non-`bhyveload` bootloader support.
- Key config/integration/risk: first command is `/usr/bin/custom-loader` with passthrough args, followed by normal `bhyve`; parser must not hardcode loader binary name.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-custom-loader.xml`
- Purpose: golden XML for custom bootloader metadata.
- Key config/integration/risk: checks exact bootloader path and arg string preservation; integration guard for portability to alternate loader tooling.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-disk-toomany.args`
- Purpose: stress fixture for many virtio disks (slots 1..27).
- Key config/integration/risk: validates large sequence handling and naming progression; risk is target-dev overflow, PCI slot boundary issues, or truncated device list.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-disk-toomany.xml`
- Purpose: expected XML for 26 mapped disks (`vda`..`vdz`).
- Key config/integration/risk: confirms deterministic naming and slot mapping up to `0x1a`; integration note: one input disk entry is effectively not represented, implying internal cap/limit behavior worth cross-checking in parser code.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-e1000.args`
- Purpose: network parser fixture for Intel e1000 NIC model and optional MAC parsing.
- Key config/integration/risk: two functions on same slot (`1:0`, `1:1`), one explicit MAC; dependency on tap device naming convention; risk is MAC normalization and function-level PCI addressing errors.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-e1000.xml`
- Purpose: golden XML for bridged e1000 interfaces.
- Key config/integration/risk: verifies default MAC fallback (`52:54:...`) and lowercase normalization of explicit MAC; source bridge fixed to `virbr0`; integration risk is environment-specific bridge default assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-extraargs.args`
- Purpose: negative fixture for trailing unexpected CLI token (`bogus`).
- Key config/integration/risk: parser should enforce strict argument exhaustion after VM name; prevents silent acceptance of malformed invocations.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-memsize-fail.args`
- Purpose: negative fixture for non-numeric `bhyve -m`.
- Key config/integration/risk: validates memory parser strictness; integration role is rejecting invalid resource specs before XML generation.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-memsize-human.args`
- Purpose: positive fixture for human-readable memory suffix (`214M`).
- Key config/integration/risk: ensures size-unit conversion pathway is supported; risk is unit interpretation mismatches (MB vs MiB).

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-memsize-human.xml`
- Purpose: expected normalized memory XML from human-size input.
- Key config/integration/risk: confirms conversion to `219136 KiB`; integration guard for unit parser consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-memsize-large.args`
- Purpose: positive fixture for large numeric memory form.
- Key config/integration/risk: `-m 224395264` should normalize to same effective memory as 214M path; validates alternate numeric interpretation branch.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-memsize-large.xml`
- Purpose: expected XML proving large-number input converges to baseline memory.
- Key config/integration/risk: same `219136 KiB` output as smaller forms; risk is overflow or type-width bugs on different architectures.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-name.args`
- Purpose: validates guest-name extraction from final CLI token.
- Key config/integration/risk: VM name `name` replaces default fixture name; integration significance is identity propagation across XML and loader matching logic.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-name.xml`
- Purpose: expected XML for renamed guest.
- Key config/integration/risk: only `<name>` differs from baseline; study note: useful minimal diff fixture for name-related regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-oneline.args`
- Purpose: whitespace-tolerance fixture (multiple spaces before VM name).
- Key config/integration/risk: parser must tokenize robustly regardless of spacing; integration role is lexer resilience.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-oneline.xml`
- Purpose: expected XML identical to baseline despite spacing variation.
- Key config/integration/risk: validates normalization of CLI whitespace; risk is brittle split logic in argument parser.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-passthru.args`
- Purpose: tests PCI passthrough device parsing.
- Key config/integration/risk: `-s 7,passthru,3/0/0` must decode host BDF and guest slot placement; risk is bus/slot/function parsing or domain defaulting errors.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-passthru.xml`
- Purpose: golden hostdev XML for passthrough.
- Key config/integration/risk: checks `<hostdev managed='no'>`, source PCI address (host), and guest PCI address (slot 0x07); integration-critical for device assignment correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-utc.args`
- Purpose: validates `-u` clock mode handling.
- Key config/integration/risk: should flip domain clock from localtime to UTC; risk is accidental coupling with UEFI/video-related `-u` usage in other fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-utc.xml`
- Purpose: expected UTC clock XML.
- Key config/integration/risk: `<clock offset='utc'/>` only behavioral delta; clean check for timebase parsing path.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-uuid.args`
- Purpose: positive UUID override fixture.
- Key config/integration/risk: valid `-U` value should replace default fixture UUID; integration role is explicit identity control for reconstructed XML.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-uuid.xml`
- Purpose: expected XML with user-specified UUID.
- Key config/integration/risk: verifies UUID passthrough without normalization loss; risk is formatting/case normalization discrepancies.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-uuid2.args`
- Purpose: negative fixture for invalid UUID token.
- Key config/integration/risk: `-U garbage` should fail validation; integration guard against generating invalid domain metadata.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vcpus.args`
- Purpose: validates CPU count parsing.
- Key config/integration/risk: `-c 4` should propagate into `<vcpu>4</vcpu>`; risk is fallback to default `1` under parse errors.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vcpus.xml`
- Purpose: expected XML for 4-vCPU case.
- Key config/integration/risk: single-field delta fixture; useful sanity case for resource knob mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-blk.args`
- Purpose: positive fixture for virtio block disk mapping.
- Key config/integration/risk: `-s 2:0,virtio-blk,/tmp/freebsd.img` expected as virtio disk; integration baseline for storage model detection.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-blk.xml`
- Purpose: golden XML for single virtio block device.
- Key config/integration/risk: confirms `target dev='vda' bus='virtio'` and PCI slot `0x02`; risk is collision with AHCI naming logic.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net.args`
- Purpose: positive fixture for two virtio-net interfaces and optional MAC.
- Key config/integration/risk: tap backends `tap0/tap1`, explicit MAC on second NIC; parser must preserve PCI function split and default MAC generation.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net.xml`
- Purpose: expected bridged virtio interface XML.
- Key config/integration/risk: model `virtio`, bridge `virbr0`, default+explicit MAC behavior; integration-critical for network device model mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net2.args`
- Purpose: edge/negative fixture for invalid backend name (`notatap`).
- Key config/integration/risk: parser appears to require tap-style backend for network emission; risk is accidental acceptance of unsupported host interface names.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net2.xml`
- Purpose: expected empty-devices result for invalid net backend input.
- Key config/integration/risk: indicates graceful drop (not hard failure) of invalid NIC definition; study note: behavior choice affects strictness expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net3.args`
- Purpose: edge/negative fixture for malformed extra option (`notamac`).
- Key config/integration/risk: invalid NIC option syntax should suppress interface creation; risk is partial parse leading to unintended default NIC generation.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net3.xml`
- Purpose: expected XML with no interfaces for malformed net option case.
- Key config/integration/risk: verifies parser reject/drop path for unsupported kv-pair tokens.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net4.args`
- Purpose: edge fixture for invalid MAC value format.
- Key config/integration/risk: parser still emits interface but should sanitize/fallback MAC; integration role checks fault-tolerant network parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-net4.xml`
- Purpose: expected fallback behavior for bad MAC.
- Key config/integration/risk: interface exists with zeroed MAC `00:00:00:00:00:00`; risk is permissive behavior producing non-unique/unsafe MACs if reused in real configs.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-rnd.args`
- Purpose: validates virtio RNG device parsing.
- Key config/integration/risk: `-s 1:0,virtio-rnd` should create entropy device; depends on default backend policy in converter.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-virtio-rnd.xml`
- Purpose: golden XML for RNG device.
- Key config/integration/risk: expects `<rng model='virtio'><backend model='random'>/dev/random</backend>` and PCI address; integration note: backend path is implicit default, not from args.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-listen.args`
- Purpose: VNC graphics parsing with explicit listen IP.
- Key config/integration/risk: `fbuf,tcp=1.2.3.4:5900` plus bootrom/lpc context should produce VNC + GOP video; risk is host/port tokenization and dependency on `-u` UEFI-style runs.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-listen.xml`
- Purpose: expected VNC XML with explicit address binding.
- Key config/integration/risk: checks `graphics type='vnc'`, fixed port, `listen='1.2.3.4'`, and `<video><model type='gop'/>`; integration role for framebuffer option decoding.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-password.args`
- Purpose: VNC fixture with password option parsing.
- Key config/integration/risk: `fbuf,tcp=127.0.0.1:5904,password=s3cr3t`; risk is sensitive-string handling and exact option splitting.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-password.xml`
- Purpose: expected VNC XML including `passwd` attribute.
- Key config/integration/risk: validates retention of password and listen/port mapping; study note: plaintext password in test data mirrors parser behavior, not security best practice.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-resolution.args`
- Purpose: VNC framebuffer resolution parsing fixture.
- Key config/integration/risk: options include `w=1920,h=1080`; parser must map to video model resolution child.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-resolution.xml`
- Purpose: golden XML with explicit GOP resolution.
- Key config/integration/risk: verifies `<resolution x='1920' y='1080'/>` placement under `<video><model>`; integration guard for display-geometry option path.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-vga-io.args`
- Purpose: fixture for `vga=io` fbuf mode.
- Key config/integration/risk: ensures parser accepts mode and still emits normal GOP model; risk is incorrect mapping of non-on/off values.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-vga-io.xml`
- Purpose: expected XML for `vga=io`.
- Key config/integration/risk: output keeps standard GOP model without `vgaconf` driver attribute; integration note: distinguishes neutral mode from explicit on/off toggles.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-vga-off.args`
- Purpose: fixture for disabling VGA config in fbuf.
- Key config/integration/risk: `vga=off` should map to video driver setting; risk is dropped option causing behavior drift.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-vga-off.xml`
- Purpose: expected XML with VGA-off directive.
- Key config/integration/risk: checks `<driver vgaconf='off'/>` under `<video>`; integration role is preserving display-mode semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-vga-on.args`
- Purpose: fixture for explicit VGA-on mode.
- Key config/integration/risk: `vga=on` should map symmetrically to vgaconf attribute; risk is conflation with default behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc-vga-on.xml`
- Purpose: expected XML for VGA-on directive.
- Key config/integration/risk: validates `<driver vgaconf='on'/>` plus standard VNC/GOP elements; good pair with `vga=off` for branch coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc.args`
- Purpose: baseline VNC graphics fixture.
- Key config/integration/risk: minimal fbuf form `tcp=:5900` with bootrom/lpc context; used as control case for VNC option variants.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-vnc.xml`
- Purpose: golden baseline VNC XML output.
- Key config/integration/risk: checks default listen `127.0.0.1`, fixed port 5900, GOP video model; integration anchor for VNC-related delta tests.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-wired.args`
- Purpose: memory-wiring fixture using `-S` runtime flag.
- Key config/integration/risk: should trigger locked memory backing in XML; risk is confusing `-S` meanings across loader/run contexts.

### FILE: `sources/virtualization-containers/libvirt/tests/bhyveargv2xmldata/bhyveargv2xml-wired.xml`
- Purpose: expected XML for wired/locked memory.
- Key config/integration/risk: presence of `<memoryBacking><locked/></memoryBacking>` is key delta; integration guard for host memory policy propagation.

