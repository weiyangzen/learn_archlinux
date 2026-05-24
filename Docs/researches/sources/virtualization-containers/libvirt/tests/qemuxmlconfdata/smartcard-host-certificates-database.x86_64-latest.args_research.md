# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host-certificates-database.x86_64-latest.args

Source group: `group-029817-1af830db70dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-device-multiple.xml`
Purpose: positive parser fixture for per-disk multi-model seclabel (`selinux` + `dac`) on `<disk><source>`.  
Key config: `<seclabel model='selinux' relabel='yes'><label>…</label>`, `<seclabel model='dac' relabel='no'/>`.  
Deps/integration: SELinux/DAC label handling in qemuxml parser and device security labeling path.  
Risks/study: ordering/merge of device-level vs domain-level labels can regress.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-device-relabel-invalid.x86_64-latest.err`
Purpose: expected validation failure fixture.  
Key config: error requires label when `relabel` is set for `model=selinux`.  
Deps/integration: schema+semantic validation layer before QEMU argv build.  
Risks/study: missing-label checks must stay model-aware and deterministic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-device-relabel-invalid.xml`
Purpose: negative input causing relabel-without-label error on device source.  
Key config: `<seclabel model='selinux' relabel='yes'/>` without `<label>`.  
Deps/integration: seclabel semantic validator; coexistence with other models (`dac`) and domain seclabel.  
Risks/study: ambiguity between device and domain defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-baselabel.x86_64-latest.args`
Purpose: golden QEMU CLI for dynamic SELinux domain label with baselabel.  
Key config: normal VM launch; security labeling is host-side (no explicit seclabel CLI switch).  
Deps/integration: libvirt security manager (sVirt) + qemu command builder.  
Risks/study: security behavior can silently drift while args stay unchanged.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-baselabel.x86_64-latest.xml`
Purpose: canonicalized XML output for dynamic SELinux with `<baselabel>`.  
Key config: `<seclabel type='dynamic' model='selinux' relabel='yes'><baselabel>…</baselabel>`.  
Deps/integration: XML formatter/defaulting + capability-driven device enrichment.  
Risks/study: preserve baselabel semantics across round-trip parse/format.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-baselabel.xml`
Purpose: source XML fixture for dynamic SELinux baselabel input.  
Key config: minimal controllers; domain-level dynamic seclabel with baselabel prefix.  
Deps/integration: parser default insertion and security label generation path.  
Risks/study: MCS category allocation behavior is external to this fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-labelskip.x86_64-latest.args`
Purpose: CLI gold file for dynamic seclabel + device labelskip scenario.  
Key config: standard qemu args; labelskip effect is libvirt-side labeling decision.  
Deps/integration: device security labeling logic and qemu argv generator.  
Risks/study: no direct CLI signal for labelskip; regressions need XML/error tests too.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-labelskip.x86_64-latest.xml`
Purpose: canonicalized XML after processing labelskip case.  
Key config: domain remains dynamic/baselabel; disk source seclabel metadata may be normalized away.  
Deps/integration: parser normalization + security policy reconciliation.  
Risks/study: ensure intentional dropping/translation of `labelskip` is stable.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-labelskip.xml`
Purpose: input with device-level `<seclabel model='selinux' labelskip='yes'/>` under dynamic domain seclabel.  
Key config: combines per-source skip with domain relabel policy.  
Deps/integration: conflict-resolution between source override and domain defaults.  
Risks/study: subtle precedence bugs can mislabel storage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-none-relabel.x86_64-latest.args`
Purpose: CLI for case where requested dynamic relabel ends up as `type='none'`.  
Key config: KVM/hugepages/SPICE setup; no explicit seclabel flags in argv.  
Deps/integration: security driver capability detection and fallback logic.  
Risks/study: fallback-to-none can reduce confinement if triggered unexpectedly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-none-relabel.x86_64-latest.xml`
Purpose: canonical output showing `<seclabel type='none' model='none'/>`.  
Key config: transformed from dynamic request to explicit none model.  
Deps/integration: policy resolver that maps unsupported/invalid dynamic label requests.  
Risks/study: verify this downgrade is intentional and auditable.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-none-relabel.xml`
Purpose: input requests `<seclabel type='dynamic' relabel='yes'/>` on a domain later normalized to none.  
Key config: no explicit model in source.  
Deps/integration: default model inference and security backend selection.  
Risks/study: model inference changes can alter behavior across hosts.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-none.x86_64-latest.args`
Purpose: CLI fixture for explicit none seclabel case.  
Key config: usual qemu launch; security labeling not injected.  
Deps/integration: parser -> canonical model none -> command line generation.  
Risks/study: confirms “no MAC labeling” path stays stable.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-none.x86_64-latest.xml`
Purpose: canonical output with explicit `<seclabel type='none' model='none'/>`.  
Key config: full normalized domain including cpu/audio/controller defaults.  
Deps/integration: XML canonicalizer and seclabel default-expansion logic.  
Risks/study: avoid accidental conversion back to dynamic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-none.xml`
Purpose: source XML for explicit no-labeling scenario.  
Key config: domain-level `<seclabel type='none' model='none'/>`.  
Deps/integration: security manager bypass path.  
Risks/study: ensures none is preserved, not auto-upgraded.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-override.x86_64-latest.args`
Purpose: CLI for mixed per-disk seclabel overrides under dynamic domain baselabel.  
Key config: two block devices; one `relabel='no'`, one static public label.  
Deps/integration: per-source label override precedence over domain dynamic defaults.  
Risks/study: incorrect precedence can over/under-confine individual disks.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-override.x86_64-latest.xml`
Purpose: canonicalized mixed-override output.  
Key config: domain dynamic baselabel + disk-specific selinux seclabel directives.  
Deps/integration: source-level security label parser and formatter.  
Risks/study: multi-disk normalization order must stay deterministic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-override.xml`
Purpose: input for dynamic domain with explicit disk seclabel overrides.  
Key config: one disk disables relabel, second supplies custom label with relabel yes.  
Deps/integration: cross-layer security policy merge.  
Risks/study: regression risk in duplicate/override conflict handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-relabel.x86_64-latest.args`
Purpose: CLI gold for dynamic relabel case that canonicalizes to none.  
Key config: no seclabel-specific command options emitted.  
Deps/integration: security backend decision path.  
Risks/study: identical args to none-cases can hide semantic drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-relabel.x86_64-latest.xml`
Purpose: canonical result showing `<seclabel type='none' model='none'/>`.  
Key config: transformed from unspecified-model dynamic relabel input.  
Deps/integration: validation/defaulting and host capability logic.  
Risks/study: monitor if this transformation is backend-dependent.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic-relabel.xml`
Purpose: source fixture for dynamic relabel request (`type='dynamic' relabel='yes'`).  
Key config: minimal devices and no model field.  
Deps/integration: model inference and fallback conversion code.  
Risks/study: inference changes may break backward compatibility.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic.x86_64-latest.args`
Purpose: CLI baseline for standard dynamic SELinux domain seclabel.  
Key config: ordinary qemu args; security labeling managed by libvirt host actions.  
Deps/integration: seclabel parser + qemu argv generator.  
Risks/study: CLI alone cannot verify label contents; combine with XML/host checks.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic.x86_64-latest.xml`
Purpose: canonical XML for `<seclabel type='dynamic' model='selinux' relabel='yes'/>`.  
Key config: normalized controllers/audio/addresses.  
Deps/integration: canonicalizer populates default model and device details.  
Risks/study: default-model assignment must remain stable.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-dynamic.xml`
Purpose: input baseline for dynamic SELinux labeling.  
Key config: `<seclabel model='selinux' type='dynamic' relabel='yes'/>`.  
Deps/integration: main positive-path fixture for domain MAC labeling parse.  
Risks/study: acts as control case for related override/none tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-multiple.x86_64-latest.err`
Purpose: expected error for duplicate seclabel model definitions.  
Key config: “seclabel for model selinux is already provided”.  
Deps/integration: duplicate-detection validator in domain seclabel list handling.  
Risks/study: duplicate checks must distinguish model vs type combinations correctly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-multiple.xml`
Purpose: negative fixture with multiple domain seclabels, including duplicate `selinux` static entries.  
Key config: mix of `none`, `dac`, and two `selinux` static labels.  
Deps/integration: global seclabel collection validation across domain + devices.  
Risks/study: complex multi-model ordering edge case.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-none.x86_64-latest.args`
Purpose: CLI baseline for explicit `seclabel none`.  
Key config: standard single-disk VM args; no label-specific qemu options.  
Deps/integration: disabled security labeling path.  
Risks/study: none semantics should avoid unintended relabel attempts.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-none.x86_64-latest.xml`
Purpose: canonical explicit none model output.  
Key config: `<seclabel type='none' model='none'/>` added/normalized.  
Deps/integration: parser default completion and formatter.  
Risks/study: maintain exact model/type mapping for backward compatibility.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-none.xml`
Purpose: source fixture where `<seclabel type='none'/>` omits model.  
Key config: minimal domain with no device-level labels.  
Deps/integration: defaulting model to `none`.  
Risks/study: model auto-fill must not vary by host security drivers.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-selinux-none-override.x86_64-latest.args`
Purpose: CLI for explicit `type='none'` with `model='selinux'` and per-disk selinux relabel-off override.  
Key config: source seclabel relabel=no on disk.  
Deps/integration: interaction between domain security disabled and source-specific selinux metadata.  
Risks/study: potential confusion between model naming and enabled state.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-selinux-none-override.x86_64-latest.xml`
Purpose: canonical output preserving `type='none' model='selinux'`.  
Key config: disk source seclabel selinux relabel=no retained.  
Deps/integration: nuanced validation allowing selinux model with none type.  
Risks/study: easy regression target during simplification of seclabel logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-selinux-none-override.xml`
Purpose: source for none+selinux override scenario.  
Key config: domain none/selinux plus device-level selinux seclabel.  
Deps/integration: precedence and compatibility rules.  
Risks/study: semantic clarity for operators is weak; docs/tests critical.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static-labelskip.x86_64-latest.args`
Purpose: CLI for static domain label with source `labelskip` in input.  
Key config: resulting args normal; host-side labeling decisions only.  
Deps/integration: static seclabel + source override normalization path.  
Risks/study: skipped source labels should not defeat required static domain labels.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static-labelskip.x86_64-latest.xml`
Purpose: canonical output where static domain label remains primary.  
Key config: `<seclabel type='static' model='selinux' relabel='yes'><label>…</label>`.  
Deps/integration: conversion from source labelskip input to normalized domain form.  
Risks/study: imagelabel omission/addition behavior should be intentional.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static-labelskip.xml`
Purpose: source fixture combining source labelskip with static domain label+imagelabel.  
Key config: source `<seclabel model='selinux' labelskip='yes'/>` and domain static label pair.  
Deps/integration: parser conflict resolution and canonicalizer trimming.  
Risks/study: imagelabel round-trip differences can surprise.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static-relabel.x86_64-latest.args`
Purpose: CLI for static SELinux label with relabel enabled.  
Key config: no explicit qemu label flags; host relabeling expected.  
Deps/integration: static label security workflow in libvirt.  
Risks/study: relabel=yes on static labels can affect shared storage safety.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static-relabel.x86_64-latest.xml`
Purpose: canonical static relabel output.  
Key config: static selinux label preserved, imagelabel may be normalized out.  
Deps/integration: parse/format equivalence for static label definitions.  
Risks/study: ensure label string integrity through formatting.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static-relabel.xml`
Purpose: source static SELinux with relabel yes and explicit imagelabel.  
Key config: `<label>` + `<imagelabel>` same category set.  
Deps/integration: static label validator and imagelabel handling.  
Risks/study: mismatched label/imagelabel cases should be separately covered.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static.x86_64-latest.args`
Purpose: CLI baseline for static SELinux, relabel=no.  
Key config: standard launch; no explicit label flags.  
Deps/integration: static no-relabel security path.  
Risks/study: ensures no unintended relabel operations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static.x86_64-latest.xml`
Purpose: canonical static seclabel output with relabel no.  
Key config: explicit `<label>` only.  
Deps/integration: defaulted CPU/controller nodes plus label preservation.  
Risks/study: verify relabel default never flips.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/seclabel-static.xml`
Purpose: source baseline static label fixture.  
Key config: domain static selinux label relabel=no.  
Deps/integration: positive parser/control case for static labeling.  
Risks/study: comparison anchor for relabel/labelskip variants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-debugcon.x86_64-latest.args`
Purpose: CLI fixture mapping serial target `isa-debugcon`.  
Key config: `-chardev pty` + `-device isa-debugcon ... iobase=1026 (0x402)`.  
Deps/integration: serial target/model translation to debugcon device.  
Risks/study: iobase numeric conversion correctness (hex/decimal).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-debugcon.x86_64-latest.xml`
Purpose: canonical XML for debug console serial.  
Key config: `<target type='isa-debug' ...><model name='isa-debugcon'/>` + ISA iobase.  
Deps/integration: model-expansion in canonicalization.  
Risks/study: ensure target type/model pair remains compatible.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-debugcon.xml`
Purpose: source minimal debugcon serial fixture.  
Key config: serial pty with `<target type='isa-debug'/>` and iobase.  
Deps/integration: parser infers model details.  
Risks/study: implicit model inference should stay deterministic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-dev-chardev-iobase.x86_64-latest.args`
Purpose: CLI mapping serial/console `type='dev'` with explicit ISA iobase+irq.  
Key config: `-chardev serial,path=/dev/ttyS2`, `-device isa-serial ... iobase=1016 irq=4`.  
Deps/integration: shared chardev between serial and console representations.  
Risks/study: duplicate address consistency across serial+console.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-dev-chardev-iobase.x86_64-latest.xml`
Purpose: canonical XML with model-expanded `isa-serial` target and ISA address.  
Key config: both `<serial>` and `<console>` reference same `/dev/ttyS2`.  
Deps/integration: console auto-generation from serial0.  
Risks/study: mismatched port/address between paired nodes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-dev-chardev-iobase.xml`
Purpose: source fixture for dev-backed serial+console with ISA address.  
Key config: explicit iobase `0x3f8` and irq `0x4`.  
Deps/integration: parser’s numeric normalization and target model injection.  
Risks/study: address parsing edge cases.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-dev-chardev.x86_64-latest.args`
Purpose: CLI for dev-backed serial without manual iobase.  
Key config: `-chardev serial,path=/dev/ttyS2` + `-device isa-serial index=0`.  
Deps/integration: default ISA address assignment in QEMU.  
Risks/study: port conflicts if multiple auto-assigned serials.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-dev-chardev.x86_64-latest.xml`
Purpose: canonical output with explicit `isa-serial` target model.  
Key config: paired serial/console on same path, no ISA address override.  
Deps/integration: canonical target typing and auto console mapping.  
Risks/study: backend file permissions not represented in XML.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-dev-chardev.xml`
Purpose: source baseline for `/dev/ttyS2` serial console.  
Key config: serial+console type dev, target port 0.  
Deps/integration: chardev backend translation logic.  
Risks/study: host device path portability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-file-chardev.x86_64-latest.args`
Purpose: CLI for file-backed serial using fdset indirection.  
Key config: `-add-fd` + `-chardev file,path=/dev/fdset/0,append=on`.  
Deps/integration: libvirt FD passing for secure file handles.  
Risks/study: fdset ordering mistakes can misroute output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-file-chardev.x86_64-latest.xml`
Purpose: canonical XML for file serial/console with append on.  
Key config: `<source path='/tmp/serial.log' append='on'/>` on both nodes.  
Deps/integration: XML->fd passing abstraction boundary.  
Risks/study: source path vs fd mapping invisible in guest XML.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-file-chardev.xml`
Purpose: source fixture showing asymmetric append defaults between serial/console.  
Key config: serial append on; console no append attribute.  
Deps/integration: default propagation to canonical output.  
Risks/study: append default changes can alter log behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-file-log.x86_64-latest.args`
Purpose: CLI for file serial with separate chardev logfile.  
Key config: two `-add-fd` sets; `-chardev file ... logfile=/dev/fdset/1`.  
Deps/integration: chardev log suboptions mapping.  
Risks/study: log append/rotation semantics differ from source file append.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-file-log.x86_64-latest.xml`
Purpose: canonical XML including `<log file='...demo-serial.log' append='off'/>`.  
Key config: serial and console share source and log target; memballoon none.  
Deps/integration: logfile option support in parser/emitter.  
Risks/study: combined source/log paths can cause operational confusion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-file-log.xml`
Purpose: source variant where console lacks `<log>` while serial has it.  
Key config: file serial/console and explicit no-balloon model.  
Deps/integration: canonicalizer may mirror/normalize logging fields.  
Risks/study: divergence between serial and console logging expectations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-many-chardev.x86_64-latest.args`
Purpose: CLI for multiple serial ports with mixed backends (pty + file).  
Key config: two isa-serial devices index 0/1; one fd-backed file chardev.  
Deps/integration: multi-serial index allocation and console binding to port0.  
Risks/study: index collisions and incorrect console association.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-many-chardev.x86_64-latest.xml`
Purpose: canonical multi-serial XML with explicit target models/ports.  
Key config: serial0 pty, serial1 file, console on serial0.  
Deps/integration: device ordering and auto address assignment.  
Risks/study: ordering-sensitive tests can be flaky after refactors.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-many-chardev.xml`
Purpose: source baseline for two serial channels.  
Key config: explicit target ports 0 and 1; console pty on port0.  
Deps/integration: parser preserves explicit port mappings.  
Risks/study: port auto/default behavior should not override explicit values.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-pty-chardev.x86_64-latest.args`
Purpose: CLI baseline for pty serial.  
Key config: `-chardev pty` + one `isa-serial` device index0.  
Deps/integration: most common serial backend path.  
Risks/study: PTY allocation runtime side effects not visible in fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-pty-chardev.x86_64-latest.xml`
Purpose: canonical XML with target model expansion for pty serial/console.  
Key config: serial type pty + console type pty on port0.  
Deps/integration: canonical target typing.  
Risks/study: should remain stable as control case for serial suite.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-pty-chardev.xml`
Purpose: source minimal pty serial fixture.  
Key config: serial and console both pty with target port0.  
Deps/integration: parser default model injection (`isa-serial`).  
Risks/study: baseline used by many diff-based tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-spiceport.x86_64-latest.args`
Purpose: CLI for spiceport-backed serial channel.  
Key config: `-chardev spiceport,name=org.qemu.console.serial.0` + Spice graphics/audio.  
Deps/integration: coupling between serial chardev and Spice stack.  
Risks/study: channel name mismatch breaks guest-agent-like serial bridging.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-spiceport.x86_64-latest.xml`
Purpose: canonical XML for `serial/console type='spiceport'`.  
Key config: shared channel name, explicit Spice listen/ports, QXL video.  
Deps/integration: serial device config depends on graphics type spice.  
Risks/study: protocol coupling can regress when graphics defaults change.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-spiceport.xml`
Purpose: source spiceport serial fixture.  
Key config: serial+console spiceport with explicit channel and spice graphics.  
Deps/integration: parser validates required graphics support context.  
Risks/study: missing spice graphics should be separately guarded.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-target-port-auto.x86_64-latest.args`
Purpose: CLI demonstrating automatic serial port assignment for multiple backends.  
Key config: pty/null/stdio mapped to isa-serial indices 0/1/2.  
Deps/integration: auto target-port allocator.  
Risks/study: allocator ordering regressions can break deterministic tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-target-port-auto.x86_64-latest.xml`
Purpose: canonical XML with explicit assigned target ports.  
Key config: serial ports resolved to 0,1,2; console tied to port0.  
Deps/integration: canonicalizer materializes inferred target info.  
Risks/study: implicit-to-explicit conversion must be stable.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-target-port-auto.xml`
Purpose: source with serial nodes missing `<target port>`.  
Key config: three serial backends plus pty console.  
Deps/integration: parser infers missing port values.  
Risks/study: future backend additions may alter inference order.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-chardev-telnets.x86_64-latest.err`
Purpose: negative protocol support fixture.  
Key config: TLS/telnets protocol rejected for tcp chardev in this path.  
Deps/integration: chardev protocol compatibility checks.  
Risks/study: capability gating by QEMU version may change accepted protocols.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-chardev-telnets.xml`
Purpose: invalid input using unsupported tcp serial protocols (`tls`, `telnets`).  
Key config: serial and console both tcp connect 127.0.0.1:9999 with protocol variants.  
Deps/integration: protocol parser/validator.  
Risks/study: typo-like protocol names (`telnets`) need clear diagnostics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-chardev.x86_64-latest.args`
Purpose: CLI for raw TCP serial connect mode.  
Key config: `-chardev socket,host=127.0.0.1,port=9999`.  
Deps/integration: tcp->socket chardev mapping for isa-serial.  
Risks/study: connect semantics rely on external endpoint availability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-chardev.x86_64-latest.xml`
Purpose: canonical raw TCP serial/console XML.  
Key config: `<source mode='connect' .../>`, `<protocol type='raw'/>`.  
Deps/integration: serial and console share transport definition.  
Risks/study: duplicated transport blocks can drift if edited separately.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-chardev.xml`
Purpose: source baseline for TCP raw serial.  
Key config: tcp source connect to localhost:9999, target port0.  
Deps/integration: straightforward tcp serial parse path.  
Risks/study: hostname/service parsing edge cases.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-telnet-chardev.x86_64-latest.args`
Purpose: CLI for telnet-mode TCP serial server.  
Key config: `-chardev socket,...,telnet=on,server=on,wait=off`.  
Deps/integration: mapping of XML `mode='bind'` + protocol telnet to qemu flags.  
Risks/study: bind/connect inversion bugs are common here.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-telnet-chardev.x86_64-latest.xml`
Purpose: canonical telnet tcp serial/console representation.  
Key config: source mode bind, protocol telnet, host 127.0.0.1 service 9999.  
Deps/integration: tcp server chardev translation.  
Risks/study: server wait behavior (`wait=off`) must match expectations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-telnet-chardev.xml`
Purpose: source telnet tcp serial fixture.  
Key config: explicit bind and telnet protocol for both serial/console.  
Deps/integration: protocol-specific validation and CLI mapping.  
Risks/study: telnet-specific escaping behavior not covered here.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev-notls.x86_64-latest.args`
Purpose: CLI for mixed UDP serial0 and TCP serial1 with TLS disabled.  
Key config: tcp chardev lacks tls-creds object; source includes `tls='no'`.  
Deps/integration: TLS toggle logic in tcp chardev emission.  
Risks/study: default TLS policy changes could alter generated args.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev-notls.x86_64-latest.xml`
Purpose: canonical XML for notls case.  
Key config: second serial `<source ... tls='no'/>`; first serial/console use UDP bind+connect pair.  
Deps/integration: combined transport backends in one guest.  
Risks/study: mixed transport ordering and shared console mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev-notls.xml`
Purpose: source counterpart of notls mixed UDP/TCP setup.  
Key config: tcp raw with tls disabled on serial1, console on UDP serial0.  
Deps/integration: parser round-trip for optional tls attribute.  
Risks/study: ambiguity if tls attribute omitted vs explicit no.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev-verify.x86_64-latest.args`
Purpose: CLI for TCP TLS x509 verify-peer enabled.  
Key config: `-object tls-creds-x509 ... verify-peer=true` + tcp chardev `tls-creds=`.  
Deps/integration: secretless TLS credential object generation.  
Risks/study: cert path and endpoint role must stay correct.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev-verify.x86_64-latest.xml`
Purpose: canonical XML of verify case (same transport appearance as raw TCP).  
Key config: no explicit TLS tags retained in this normalized form.  
Deps/integration: backend-specific TLS details may live outside XML surface in test harness.  
Risks/study: potential observability gap between XML and emitted CLI security settings.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev-verify.xml`
Purpose: source for verify scenario baseline transport definitions.  
Key config: UDP serial0 + TCP raw serial1.  
Deps/integration: used with capability context that injects TLS creds.  
Risks/study: source alone doesn’t encode verify policy fully.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev.x86_64-latest.args`
Purpose: CLI with TLS x509 creds object for TCP serial.  
Key config: tls-creds object and socket chardev bound to it; plus UDP serial0.  
Deps/integration: TLS object lifecycle and chardev attachment.  
Risks/study: missing creds object ID linkage causes boot failure.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev.x86_64-latest.xml`
Purpose: canonical XML for mixed UDP/TCP transport (TLS implied by env/caps).  
Key config: tcp serial appears as raw protocol in XML.  
Deps/integration: demonstrates separation of domain XML and runtime secret/cert wiring.  
Risks/study: reviewers may misread security posture from XML alone.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-chardev.xml`
Purpose: source base for TLS x509 mapping tests.  
Key config: identical logical serial transport to verify variant.  
Deps/integration: transformed by test harness into TLS-enabled CLI when expected.  
Risks/study: hidden dependencies on test-driver defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-secret-chardev.x86_64-latest.args`
Purpose: CLI for TLS x509 with encrypted password secret for creds.  
Key config: extra `-object secret` + tls-creds `passwordid=...` and custom priority.  
Deps/integration: secret handling + master key integration in libvirt.  
Risks/study: secret IDs/IV/keyid wiring is fragile and security-critical.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-secret-chardev.x86_64-latest.xml`
Purpose: canonical XML transport view for secret-backed TLS case.  
Key config: same UDP/TCP logical endpoints as non-secret variant.  
Deps/integration: runtime secret objects not directly represented here.  
Risks/study: audit requires inspecting args, not XML only.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-tcp-tlsx509-secret-chardev.xml`
Purpose: source fixture paired with encrypted TLS secret CLI generation.  
Key config: UDP serial0 + TCP raw serial1 + console on UDP.  
Deps/integration: test runner/caps inject TLS+secret runtime artifacts.  
Risks/study: implicit behavior can hide config drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-udp-chardev.x86_64-latest.args`
Purpose: CLI for UDP chardev variants.  
Key config: one full bind+connect pair and one connect-only endpoint.  
Deps/integration: UDP source tuple mapping (`host/port` + `localaddr/localport`).  
Risks/study: empty host handling must remain valid.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-udp-chardev.x86_64-latest.xml`
Purpose: canonical XML showing two UDP serial definitions and UDP console.  
Key config: serial0 has bind+connect; serial1 connect-only service 9999.  
Deps/integration: parser supports multiple `<source>` elements for UDP.  
Risks/study: source ordering semantics are critical.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-udp-chardev.xml`
Purpose: source baseline for UDP serial backend coverage.  
Key config: dual-source and single-source UDP forms.  
Deps/integration: XML schema for repeated `<source>` in UDP devices.  
Risks/study: normalization of absent host/localport.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-unix-chardev.x86_64-latest.args`
Purpose: CLI for unix socket serial connect and bind modes.  
Key config: one path-based socket client, one fd-backed server socket.  
Deps/integration: unix chardev source mode mapping and fd passthrough.  
Risks/study: bind socket path lifecycle/cleanup issues.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-unix-chardev.x86_64-latest.xml`
Purpose: canonical XML with two unix serials and console.  
Key config: serial0 connect `/tmp/serial.sock`; serial1 bind `/tmp/serial-server.sock`.  
Deps/integration: mode conversion to qemu socket flags.  
Risks/study: server path defaults may differ by libvirt version.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-unix-chardev.xml`
Purpose: source unix serial fixture.  
Key config: explicit connect/bind paths and port mapping.  
Deps/integration: validates unix chardev parsing with multiple serial devices.  
Risks/study: missing-source validation covered separately.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-unix-missing-source.x86_64-latest.err`
Purpose: expected error when unix char device has no source path.  
Key config: “Missing source path attribute for char device”.  
Deps/integration: strict required-field validation.  
Risks/study: prevents runtime null-path crashes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-unix-missing-source.xml`
Purpose: invalid input missing `<source path>` for unix serial.  
Key config: `<serial type='unix'><target type='pci-serial'/></serial>`.  
Deps/integration: parser validation before target model handling.  
Risks/study: also checks unusual target type doesn’t bypass source checks.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-vc-chardev.x86_64-latest.args`
Purpose: CLI for virtual console (`vc`) serial backend.  
Key config: `-chardev vc` bound to isa-serial index0.  
Deps/integration: non-file/network local terminal backend mapping.  
Risks/study: display/headless environment interactions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-vc-chardev.x86_64-latest.xml`
Purpose: canonical vc serial/console output.  
Key config: serial target model `isa-serial`; console type vc port0.  
Deps/integration: model enrichment and standard device defaults.  
Risks/study: vc backend behavior can differ across QEMU frontends.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/serial-vc-chardev.xml`
Purpose: source baseline for vc serial.  
Key config: serial and console both `type='vc'`.  
Deps/integration: parser maps to chardev vc path.  
Risks/study: minimal fixture for regression triage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sgx-epc.x86_64-latest+sgx.args`
Purpose: CLI gold for SGX EPC memory devices with NUMA and q35 machine.  
Key config: `-machine ... sgx-epc.*`, `memory-backend-epc`, thread-context prealloc, nodal binding.  
Deps/integration: SGX capability-gated memory-device emission.  
Risks/study: complex host NUMA/SGX dependencies and object ordering.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sgx-epc.x86_64-latest+sgx.xml`
Purpose: canonical SGX EPC domain output.  
Key config: two `<memory model='sgx-epc'>` entries with nodemask and node assignment.  
Deps/integration: SGX device XML schema + q35 PCI topology.  
Risks/study: EPC size/node mismatch can break guest launch.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sgx-epc.xml`
Purpose: source SGX EPC fixture (same semantic content).  
Key config: maxMemory, NUMA cells, two EPC regions.  
Deps/integration: parser/formatter round-trip stability for SGX fields.  
Risks/study: keep alignment with QEMU SGX machine properties.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-invalid-address.x86_64-latest.err`
Purpose: expected validation failure for shmem address type.  
Key config: only PCI addresses supported for ivshmem devices.  
Deps/integration: device address validator for shmem.  
Risks/study: prevents unsupported bus wiring.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-invalid-address.x86_64-latest.xml`
Purpose: invalid-address canonical context fixture.  
Key config: `<shmem ...><address type='isa'/>`.  
Deps/integration: shared-memory device parser plus address-type checks.  
Risks/study: invalid buses should fail early.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-invalid-address.xml`
Purpose: source invalid shmem address input.  
Key config: ivshmem-plain with ISA address and omitted size.  
Deps/integration: validation for both bus constraints and defaults.  
Risks/study: compound invalids can mask primary error if ordering changes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-invalid-size.x86_64-latest.err`
Purpose: expected size validation error.  
Key config: shmem size must be power-of-two and >=1 MiB.  
Deps/integration: numeric constraints in shmem parser.  
Risks/study: unit conversion bugs frequently affect this rule.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-invalid-size.xml`
Purpose: invalid size fixture for ivshmem.  
Key config: `<size unit='K'>12345</size>` violates power-of-two/minimum.  
Deps/integration: size parser with unit normalization.  
Risks/study: boundary tests (1024 KiB, 2048 KiB) worth cross-checking.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-msi-only.x86_64-latest.err`
Purpose: expected error enforcing MSI usage constraints.  
Key config: `<msi>` requires `<server>` in shmem config.  
Deps/integration: cross-field validation in shmem model.  
Risks/study: prevents half-configured doorbell devices.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-msi-only.xml`
Purpose: invalid fixture with msi enabled but no server declaration.  
Key config: ivshmem-plain + `<msi/>`.  
Deps/integration: model-specific option compatibility checks.  
Risks/study: plain vs doorbell option matrix needs strict tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-plain-doorbell.x86_64-latest.args`
Purpose: comprehensive CLI for ivshmem-plain and ivshmem-doorbell variants.  
Key config: multiple memory-backend-file objects, roles (`master`), doorbell sockets, MSI vectors/ioeventfd.  
Deps/integration: shmem XML mapper, file/sock path defaults, PCI placement.  
Risks/study: large combinatorial surface; ordering/ID linkage fragile.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-plain-doorbell.x86_64-latest.xml`
Purpose: canonical shmem matrix output.  
Key config: plain segments with sizes/roles; doorbell entries with server path and MSI attributes.  
Deps/integration: parser defaulting (e.g., autogenerated server path) and address assignments.  
Risks/study: defaults can change silently across versions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-plain-doorbell.xml`
Purpose: source coverage for many shmem permutations.  
Key config: mixed plain/doorbell, optional server paths, MSI vectors, explicit/implicit PCI address.  
Deps/integration: central fixture for shmem schema breadth.  
Risks/study: ideal for spotting regressions in default synthesis.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-small-size.x86_64-latest.err`
Purpose: expected small-size failure (same rule as invalid-size).  
Key config: minimum 1 MiB + power-of-two constraint.  
Deps/integration: validator boundary handling.  
Risks/study: duplicate test guards against unit-specific parsing regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/shmem-small-size.xml`
Purpose: invalid tiny size example (`16K`).  
Key config: ivshmem-plain with size below threshold.  
Deps/integration: size normalization and min check.  
Risks/study: ensures explicit low values fail predictably.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-controller.x86_64-latest.args`
Purpose: CLI for CCID controller + host smartcard emulation backend.  
Key config: `usb-ccid` controller plus `ccid-card-emulated backend=nss-emulated`.  
Deps/integration: smartcard XML to QEMU ccid device mapping.  
Risks/study: requires correct usb/ccid bus wiring.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-controller.x86_64-latest.xml`
Purpose: canonical smartcard host-mode output with CCID address.  
Key config: `<controller type='ccid' index='0'/>` + `<smartcard mode='host'>`.  
Deps/integration: address assignment onto ccid slot.  
Risks/study: slot collisions if multiple cards.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-controller.xml`
Purpose: source minimal smartcard host + ccid controller fixture.  
Key config: explicit ccid address controller 0 slot 0.  
Deps/integration: parser accepts predeclared controller.  
Risks/study: minimal baseline for ccid topology tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host-certificates-database.x86_64-latest.args`
Purpose: CLI for host-certificates mode with custom NSS DB path.  
Key config: `ccid-card-emulated backend=certificates cert1..3 db=/tmp/foo`.  
Deps/integration: smartcard certificate list and DB mapping.  
Risks/study: certificate ordering and DB path escaping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host-certificates-database.x86_64-latest.xml`
Purpose: canonical host-certificates XML with `<database>`.  
Key config: three `<certificate>` entries + `<database>/tmp/foo</database>`.  
Deps/integration: XML list parsing and qemu backend generation.  
Risks/study: missing/extra cert entries behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host-certificates-database.xml`
Purpose: source for host-certificates with explicit database path.  
Key config: smartcard mode host-certificates only, no explicit controller in source.  
Deps/integration: auto-controller insertion path.  
Risks/study: implicit controller creation should stay stable.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host-certificates.x86_64-latest.args`
Purpose: CLI host-certificates mode using default DB.  
Key config: backend certificates cert1..3, db resolved to `/etc/pki/nssdb`.  
Deps/integration: default DB selection logic.  
Risks/study: host-specific defaults can reduce portability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host-certificates.x86_64-latest.xml`
Purpose: canonical host-certificates output without explicit database element.  
Key config: three cert entries + ccid address.  
Deps/integration: parser strips/defaults DB depending on mode.  
Risks/study: hidden default DB may surprise operators.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host-certificates.xml`
Purpose: source baseline for host-certificates mode.  
Key config: certificate triplet only.  
Deps/integration: maps to qemu certificates backend with default DB.  
Risks/study: certificate count constraints should be documented.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host.x86_64-latest.args`
Purpose: CLI for host smartcard emulation mode.  
Key config: ccid-card-emulated `backend=nss-emulated`.  
Deps/integration: smartcard mode=host conversion path.  
Risks/study: host NSS availability dependency.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host.x86_64-latest.xml`
Purpose: canonical XML for `<smartcard mode='host'>`.  
Key config: auto ccid controller and slot address.  
Deps/integration: ccid infrastructure auto-provisioning.  
Risks/study: address stability for migrations/hotplug expectations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-host.xml`
Purpose: source minimal smartcard host fixture.  
Key config: smartcard only, no explicit graphics/controller.  
Deps/integration: canonicalizer fills required controllers/devices.  
Risks/study: implicit defaults broaden diff noise in tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-spicevmc.x86_64-latest.args`
Purpose: CLI for passthrough smartcard over SpiceVMC channel.  
Key config: `-chardev spicevmc,name=smartcard` + `ccid-card-passthru`; Spice graphics/audio enabled.  
Deps/integration: tight coupling between smartcard passthrough and Spice stack.  
Risks/study: missing spice backend breaks channel creation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-spicevmc.x86_64-latest.xml`
Purpose: canonical passthrough spicevmc output.  
Key config: `<smartcard mode='passthrough' type='spicevmc'>` + graphics spice listen none.  
Deps/integration: cross-device dependency smartcard<->graphics.  
Risks/study: implicit listen config may affect connectivity/security.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-spicevmc.xml`
Purpose: source fixture for smartcard spice passthrough.  
Key config: smartcard passthrough spicevmc + graphics spice minimal.  
Deps/integration: parser validates required graphics presence.  
Risks/study: behavior under non-spice displays not covered here.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-tcp.x86_64-latest.args`
Purpose: CLI for TCP smartcard passthrough server mode.  
Key config: socket chardev host 127.0.0.1 port 2001 server=on wait=off.  
Deps/integration: smartcard passthrough transport mapper (tcp/raw).  
Risks/study: endpoint binding failures are runtime-only.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-tcp.x86_64-latest.xml`
Purpose: canonical XML for passthrough type tcp.  
Key config: source bind localhost:2001, protocol raw, ccid address.  
Deps/integration: ccid + socket chardev conversion path.  
Risks/study: protocol variants support should be version-checked.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-tcp.xml`
Purpose: source baseline for TCP smartcard passthrough.  
Key config: bind source and raw protocol.  
Deps/integration: parser handles transport-specific child nodes.  
Risks/study: no TLS/auth coverage in this case.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-unix.x86_64-latest.args`
Purpose: CLI for UNIX-socket smartcard passthrough.  
Key config: socket chardev via pre-opened fd/server mode for `/tmp/smartcard.sock`.  
Deps/integration: path->fd mediation in libvirt launcher.  
Risks/study: socket ownership/permissions operationally sensitive.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-unix.x86_64-latest.xml`
Purpose: canonical XML for smartcard passthrough type unix.  
Key config: source bind path `/tmp/smartcard.sock`, ccid slot assignment.  
Deps/integration: smartcard passthrough with KVM domain type.  
Risks/study: path cleanup and stale socket handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smartcard-passthrough-unix.xml`
Purpose: source unix passthrough fixture includes explicit raw protocol.  
Key config: passthrough unix bind path + protocol raw.  
Deps/integration: parser may treat raw as default and omit in canonical forms.  
Risks/study: protocol elision can confuse diff reviews.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios-date.x86_64-latest.err`
Purpose: expected validation error for malformed BIOS date.  
Key config: invalid format `999/999/123`.  
Deps/integration: SMBIOS entry validator for date field format.  
Risks/study: locale/format rules must remain strict and documented.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios-date.xml`
Purpose: invalid sysinfo fixture with bad BIOS date entry.  
Key config: `<os><smbios mode="sysinfo"/>` + `<sysinfo type="smbios"><bios><entry name="date">...`.  
Deps/integration: sysinfo parsing and per-entry semantic checks.  
Risks/study: reject malformed user data early.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios-type-fwcfg.x86_64-latest.args`
Purpose: CLI covering SMBIOS types + fw_cfg entries injection.  
Key config: multiple `-smbios type=...` and `-fw_cfg` string/file payloads.  
Deps/integration: sysinfo(smbios/fwcfg) to QEMU option mapping.  
Risks/study: quoting/escaping for commas and spaces is delicate.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios-type-fwcfg.x86_64-latest.xml`
Purpose: canonical XML with dual `<sysinfo type='smbios'>` and `<sysinfo type='fwcfg'>`.  
Key config: fwcfg `entry name='opt/...` with string and file modes.  
Deps/integration: fw_cfg support path plus smbios mode=sysinfo enforcement.  
Risks/study: fwcfg name namespace validity.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios-type-fwcfg.xml`
Purpose: source baseline for combined SMBIOS and fw_cfg metadata.  
Key config: full bios/system/baseBoard entries and fwcfg payload entries.  
Deps/integration: parser preserves structured sysinfo blocks.  
Risks/study: round-trip stability important for provisioning use-cases.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios-uuid-match.x86_64-latest.err`
Purpose: expected mismatch error between domain UUID and sysinfo system UUID.  
Key config: strict UUID consistency requirement.  
Deps/integration: cross-field validator (`<uuid>` vs `<sysinfo>`).  
Risks/study: prevents inconsistent guest identity exposure.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios-uuid-match.xml`
Purpose: invalid fixture with conflicting UUIDs.  
Key config: domain UUID differs from `<entry name="uuid">` in sysinfo.  
Deps/integration: sysinfo semantic consistency checks.  
Risks/study: identity mismatch may break licensing/agent tools.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios.x86_64-latest.args`
Purpose: broad CLI SMBIOS mapping fixture (types 0/1/2/3/11).  
Key config: `-smbios type=11,value=...` demonstrates escaping of commas/equals.  
Deps/integration: comprehensive sysinfo serialization to qemu flags.  
Risks/study: escape logic is high-risk for malformed command lines.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios.x86_64-latest.xml`
Purpose: canonical XML for rich SMBIOS sysinfo content.  
Key config: bios/system/baseBoard/chassis/oemStrings blocks; os smbios mode sysinfo.  
Deps/integration: parser/canonicalizer for nested sysinfo entries.  
Risks/study: entry ordering and string normalization sensitivity.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/smbios.xml`
Purpose: source baseline for rich SMBIOS metadata.  
Key config: same major sysinfo structure as canonical, fewer defaulted devices.  
Deps/integration: foundational positive test for sysinfo->qemu mapping.  
Risks/study: serves as reference for fwcfg and error variants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sound-device-virtio.x86_64-latest.args`
Purpose: CLI for virtio-sound devices, stream counts, and driver flags.  
Key config: three `virtio-sound-pci` devices; one with `iommu_platform` and `packed`.  
Deps/integration: sound model virtio mapping to modern PCI device options.  
Risks/study: stream-count and vIOMMU flags are feature/version sensitive.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sound-device-virtio.x86_64-latest.xml`
Purpose: canonical XML for multiple virtio sound devices.  
Key config: `<sound model='virtio' streams='...'>` and optional `<driver iommu='on' packed='on'/>`.  
Deps/integration: sound XML model extension for virtio-specific knobs.  
Risks/study: per-device audio backend sharing assumptions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sound-device-virtio.xml`
Purpose: source baseline for virtio sound variants.  
Key config: default streams, explicit streams=4, and driver flags on third device.  
Deps/integration: parser defaulting of stream count and driver attrs.  
Risks/study: defaults may change with QEMU/libvirt capabilities.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sound-device.x86_64-latest.args`
Purpose: comprehensive CLI for legacy and modern sound models/codecs.  
Key config: pcspk via machine audiodev, ES1370/SB16/AC97/ICH6/ICH9 codecs, usb-audio multichannel.  
Deps/integration: sound model matrix mapping, codec child-device generation.  
Risks/study: large model matrix prone to option drift across QEMU versions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sound-device.x86_64-latest.xml`
Purpose: canonical output for multi-sound-device matrix.  
Key config: `<sound model='ich6|ich9'>` with codec lists; usb multichannel yes.  
Deps/integration: codec expansion into hda subdevices in CLI.  
Risks/study: codec ordering and default codec insertion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sound-device.xml`
Purpose: source baseline covering many sound models.  
Key config: includes pcspk, es1370, sb16, ac97, ich6/ich9 (+codec variants), usb multichannel.  
Deps/integration: main regression fixture for audio device translation.  
Risks/study: cross-model conflicts with single audio backend.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sparc-minimal.sparc-latest.args`
Purpose: CLI for minimal SPARC guest on `qemu-system-sparc`.  
Key config: machine `SS-5`, scsi disks (`scsi-hd`, `scsi-cd`), ncr53c90 controller.  
Deps/integration: non-x86 architecture path and legacy SCSI wiring.  
Risks/study: arch-specific defaults (machine, buses) can regress quietly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sparc-minimal.sparc-latest.xml`
Purpose: canonical SPARC domain output.  
Key config: `arch='sparc' machine='SS-5'`, qcow2 disk + raw readonly cdrom on SCSI.  
Deps/integration: architecture-specific canonicalization and controller defaults.  
Risks/study: unit conversion (`mib` -> KiB) and boot-device defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/sparc-minimal.xml`
Purpose: source minimal SPARC input.  
Key config: memory in MiB, implicit machine, two SCSI disks, ncr53c90 controller.  
Deps/integration: parser fills machine/default boot/read-only semantics.  
Risks/study: portability of host file paths and old machine type assumptions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tap-vhost-incorrect.x86_64-latest.args`
Purpose: CLI fixture showing vhost settings only applied where valid.  
Key config: e1000 netdev tap without effective vhost; virtio net with vhostfd uses vhost.  
Deps/integration: interface model-aware vhost enablement logic.  
Risks/study: incorrect vhost on non-virtio can crash/ignore silently.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tap-vhost-incorrect.x86_64-latest.xml`
Purpose: canonical XML reflecting corrected/limited vhost usage.  
Key config: first interface e1000 no `<driver name='vhost'>`; second virtio keeps vhost.  
Deps/integration: sanitizer removing unsupported options by NIC model.  
Risks/study: user intent may be dropped; needs clear diagnostics elsewhere.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tap-vhost-incorrect.xml`
Purpose: source with intentionally questionable vhost settings on mixed NICs.  
Key config: both interfaces specify driver vhost and backend vhost path.  
Deps/integration: validation/normalization of interface driver options.  
Risks/study: mixed model behavior is easy to misconfigure in production.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tap-vhost.x86_64-latest.args`
Purpose: positive CLI for multiqueue virtio-net with vhost fds.  
Key config: tap `fds=...`, `vhostfds=...`, virtio-net `mq=true vectors=12`.  
Deps/integration: queue count -> vectors math and fd fanout.  
Risks/study: fd count mismatches can break boot/network.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tap-vhost.x86_64-latest.xml`
Purpose: canonical vhost virtio network output.  
Key config: `<driver name='vhost' queues='5'/>` and backend tap/vhost paths.  
Deps/integration: virtio multiqueue network and vhost acceleration mapping.  
Risks/study: queue tuning interacts with guest CPU topology.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tap-vhost.xml`
Purpose: source baseline for vhost-enabled virtio tap interface.  
Key config: virtio disk+cdrom boot, virtio-serial, one vhost network interface.  
Deps/integration: network vhost positive control case.  
Risks/study: path placeholders (`/dev/null`,`/dev/zero`) are test-only.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/throttlefilter-invalid.x86_64-latest.err`
Purpose: expected conflict error between disk `iotune` and `throttlefilters`.  
Key config: same disk cannot use both mechanisms.  
Deps/integration: block I/O policy validator.  
Risks/study: prevents ambiguous stacking of rate limits.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/throttlefilter-invalid.xml`
Purpose: invalid domain combining iotune and throttlefilter on `vda`.  
Key config: several throttlegroups and per-disk throttlefilter chains.  
Deps/integration: throttlegroup parser + disk-level conflict checks.  
Risks/study: complex policy trees need clear error precedence.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/throttlefilter.x86_64-latest.args`
Purpose: CLI for valid throttlegroup objects and chained throttle block filters.  
Key config: `-object throttle-group ...`; `-blockdev driver=throttle` chains per disk.  
Deps/integration: block graph builder and throttlegroup attachment logic.  
Risks/study: node-name chaining/order highly fragile.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/throttlefilter.x86_64-latest.xml`
Purpose: canonical valid throttlefilter XML with multiple groups/disks.  
Key config: per-disk `<throttlefilters>` chains; one disk uses `iotune` only (no filter).  
Deps/integration: policy model supports both mechanisms, but separated by disk.  
Risks/study: ensuring no hidden cross-disk group conflicts.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/throttlefilter.xml`
Purpose: source baseline for throttlegroup + filter chaining.  
Key config: groups limit0..limit3, disks vda-vdd, copy_on_read on vdc.  
Deps/integration: core fixture for block QoS graph generation.  
Risks/study: whitespace/indent differences in `<iotune>` can mask semantic diffs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-crb-profile.x86_64-latest.args`
Purpose: CLI for TPM2 emulator with CRB interface and profile present in XML.  
Key config: chardev socket + `-tpmdev emulator` + `-device tpm-crb`.  
Deps/integration: TPM backend-to-device model mapping (CRB path).  
Risks/study: profile semantics may not be directly represented in CLI fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-crb-profile.x86_64-latest.xml`
Purpose: canonical XML for TPM CRB emulator with custom profile metadata.  
Key config: backend version 2.0; `<profile source='local:restricted' ... name='custom:restricted'/>`.  
Deps/integration: TPM profile parsing, validation, and persistence in domain XML.  
Risks/study: profile enforcement behavior depends on swtpm/libvirt policy support.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-crb-profile.xml`
Purpose: source equivalent of TPM CRB profile scenario.  
Key config: same profile attributes and TPM model.  
Deps/integration: round-trip stability for TPM profile nodes.  
Risks/study: profile attribute compatibility matrix may evolve.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-tpm2-enc.x86_64-latest.args`
Purpose: CLI for TPM2 emulator (tpm-tis model) where XML includes encryption/source dir metadata.  
Key config: `-tpmdev emulator` and `-device tpm-tis`; no explicit encryption flags visible here.  
Deps/integration: TPM backend launch path may apply encryption outside direct qemu CLI options.  
Risks/study: security-relevant settings may be opaque in args fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-tpm2-enc.x86_64-latest.xml`
Purpose: canonical XML with TPM2 emulator encryption secret and backend state dir.  
Key config: `<encryption secret='UUID'/>`, `<source type='dir' path='/some/dir'/>`.  
Deps/integration: ties libvirt secret storage to TPM backend provisioning.  
Risks/study: secret lifecycle and directory permissions are critical.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-tpm2-enc.xml`
Purpose: source baseline for TPM encryption metadata.  
Key config: tpm-tis + emulator v2.0 + encryption/source elements.  
Deps/integration: parser/formatter retention of security attributes.  
Risks/study: missing secret resolution would fail at runtime.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-tpm2-pstate.x86_64-latest.args`
Purpose: CLI for TPM2 emulator with persistent state enabled in XML.  
Key config: same `-tpmdev emulator` + `tpm-tis`; pstate not explicit in args.  
Deps/integration: persistent-state handling likely managed by backend process config.  
Risks/study: args-only validation may miss persistence regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-tpm2-pstate.x86_64-latest.xml`
Purpose: canonical XML with `persistent_state='yes'` on TPM backend.  
Key config: `<backend type='emulator' version='2.0' persistent_state='yes'/>`.  
Deps/integration: TPM state retention policy in libvirt/swtpm integration.  
Risks/study: persistence has security and migration implications.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/tpm-emulator-tpm2-pstate.xml`
Purpose: source fixture for TPM persistent-state semantics.  
Key config: same persistent_state yes attribute in backend.  
Deps/integration: round-trip and backend option propagation checks.  
Risks/study: state dir defaults and cleanup behavior should be reviewed.

