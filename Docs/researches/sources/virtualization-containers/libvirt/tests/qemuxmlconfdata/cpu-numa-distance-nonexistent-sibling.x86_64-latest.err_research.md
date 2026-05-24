# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/cpu-numa-distance-nonexistent-sibling.x86_64-latest.err

Source group: `group-029803-2bd94f8af449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cpu-host-model-nofallback-tcg.x86_64-9.2.0.args`
Purpose: expected QEMU argv for host-model CPU under `-accel tcg` with no fallback path.  
Key config: `-cpu EPYC,...` explicit feature map, `pc-i440fx-9.2`, `-smp 6`; depends on QEMU CPU model database and libvirt CPU expansion logic.  
Risk/study: TCG feature availability drifts by QEMU version; this file guards version-pinned feature translation.

### `cpu-host-model-nofallback-tcg.x86_64-9.2.0.xml`
Purpose: normalized domain XML that should produce the above argv.  
Key config: `<cpu mode='host-model' check='partial'/>`, i440fx machine, minimal devices.  
Risk/study: host-model on TCG is synthetic; verify that “partial” checking is preserved rather than strict reject.

### `cpu-host-model-nofallback-tcg.x86_64-latest.args`
Purpose: “latest” baseline argv for same scenario on unversioned `pc`.  
Key config: newer EPYC feature list includes `no-nested-data-bp`/`null-sel-clr-base`; `-accel tcg`.  
Risk/study: tracks rolling QEMU CPU flags; frequent churn expected.

### `cpu-host-model-nofallback-tcg.x86_64-latest.xml`
Purpose: latest normalized XML companion.  
Key config: `<cpu mode='host-model' check='partial'/>`, machine `pc`.  
Risk/study: ensures migration from pinned machine to alias doesn’t alter semantic CPU mode.

### `cpu-host-model-nofallback-tcg.xml`
Purpose: source XML requesting host-model with fallback forbidden.  
Key config: `<model fallback='forbid'/>` inside host-model.  
Risk/study: tests libvirt behavior when host-model cannot degrade on TCG.

### `cpu-host-model-tcg.x86_64-10.0.0.args`
Purpose: expected argv for host-model on TCG with q35 10.0 machine.  
Key config: `-cpu EPYC,...`, `-machine pc-q35-10.0`, PCIe root ports, watchdog, balloon.  
Risk/study: validates CPU expansion plus modern q35 default buses.

### `cpu-host-model-tcg.x86_64-10.0.0.xml`
Purpose: normalized XML for above q35 10.0 translation.  
Key config: `<cpu mode='host-model' check='partial'/>`, q35 PCIe topology.  
Risk/study: confirms deterministic controller auto-addition.

### `cpu-host-model-tcg.x86_64-10.1.0.args`
Purpose: same test on q35 10.1.  
Key config: same CPU baseline but with additional mitigations flags in argv.  
Risk/study: captures per-release CPU flag set changes without XML changes.

### `cpu-host-model-tcg.x86_64-10.1.0.xml`
Purpose: normalized XML for q35 10.1 host-model tcg.  
Key config: same CPU mode/shape as 10.0.  
Risk/study: ensures stable XML contract across minor machine revisions.

### `cpu-host-model-tcg.x86_64-10.2.0.args`
Purpose: q35 10.2 expected argv.  
Key config: EPYC feature vector retained; same PCIe/wd/balloon stack.  
Risk/study: regression guard for machine alias updates.

### `cpu-host-model-tcg.x86_64-10.2.0.xml`
Purpose: normalized XML for q35 10.2 host-model tcg.  
Key config: unchanged schema-level CPU intent.  
Risk/study: mismatch here usually indicates unintended default-device drift.

### `cpu-host-model-tcg.x86_64-11.0.0.args`
Purpose: expected argv after machine alias shifts to `q35`.  
Key config: `-machine q35`, EPYC flags, root ports.  
Risk/study: verifies alias transition from versioned to generic machine type.

### `cpu-host-model-tcg.x86_64-11.0.0.xml`
Purpose: normalized XML companion for `q35` alias.  
Key config: `<type machine='q35'>`.  
Risk/study: confirms XML remains stable despite underlying alias resolution.

### `cpu-host-model-tcg.x86_64-7.2.0.args`
Purpose: older-qemu baseline for same feature.  
Key config: includes old flags (`pcommit`, `rdseed=off`, `no-acpi` explicit).  
Risk/study: backward-compat matrix for legacy flag vocabulary.

### `cpu-host-model-tcg.x86_64-7.2.0.xml`
Purpose: normalized XML for 7.2 case.  
Key config: q35-7.2, host-model partial.  
Risk/study: validates old machine behavior remains test-covered.

### `cpu-host-model-tcg.x86_64-8.0.0.args`
Purpose: expected argv for q35-8.0 host-model tcg.  
Key config: new flags (`fsrm` family) appear versus 7.2.  
Risk/study: CPU feature growth across releases is intentional and version-bound.

### `cpu-host-model-tcg.x86_64-8.0.0.xml`
Purpose: normalized XML for q35-8.0.  
Key config: unchanged high-level CPU policy.  
Risk/study: ensures feature changes come from resolver, not XML parsing.

### `cpu-host-model-tcg.x86_64-8.1.0.args`
Purpose: q35-8.1 argv baseline.  
Key config: introduces `rdpid`, `xsaveerptr`, `wbnoinvd` set.  
Risk/study: guards against accidental feature regressions.

### `cpu-host-model-tcg.x86_64-8.1.0.xml`
Purpose: companion XML for 8.1.  
Key config: host-model + partial check.  
Risk/study: same XML should map to different args by capability set.

### `cpu-host-model-tcg.x86_64-8.2.0.args`
Purpose: q35-8.2 expected commandline.  
Key config: similar to 8.1 minus deprecated toggles.  
Risk/study: tracks small CPU map deltas between minors.

### `cpu-host-model-tcg.x86_64-8.2.0.xml`
Purpose: normalized XML for 8.2.  
Key config: static CPU intent, dynamic backend mapping.  
Risk/study: protects parser-formatter idempotency.

### `cpu-host-model-tcg.x86_64-9.0.0.args`
Purpose: q35-9.0 baseline.  
Key config: adds `x2apic`, `cmpccxadd` vs older lines.  
Risk/study: key for validating migration compatibility docs.

### `cpu-host-model-tcg.x86_64-9.0.0.xml`
Purpose: normalized XML for q35-9.0.  
Key config: unchanged host-model declaration.  
Risk/study: confirms no schema drift needed for newer flags.

### `cpu-host-model-tcg.x86_64-9.1.0.args`
Purpose: q35-9.1 expected args.  
Key config: similar to 9.0 with resolved feature ordering.  
Risk/study: order stability matters for text-based golden tests.

### `cpu-host-model-tcg.x86_64-9.1.0.xml`
Purpose: normalized XML for 9.1 case.  
Key config: same as neighboring versions.  
Risk/study: pinpoints resolver-only behavior differences.

### `cpu-host-model-tcg.x86_64-9.2.0.args`
Purpose: q35-9.2 expected args.  
Key config: EPYC feature map without no-nested-data-bp in this pinned version.  
Risk/study: highlights exact version gating of new mitigations.

### `cpu-host-model-tcg.x86_64-9.2.0.xml`
Purpose: normalized XML for q35-9.2.  
Key config: host-model partial.  
Risk/study: aids bisecting when 9.2-specific regressions appear.

### `cpu-host-model-tcg.x86_64-latest.args`
Purpose: rolling latest baseline for host-model tcg.  
Key config: `-machine q35`, expanded EPYC feature set.  
Risk/study: expected to change often; stable XML must still parse.

### `cpu-host-model-tcg.x86_64-latest.xml`
Purpose: latest normalized XML for this scenario.  
Key config: q35 machine and host-model partial.  
Risk/study: catches unintended default controller/video changes.

### `cpu-host-model-tcg.xml`
Purpose: source XML with explicit `<model fallback='allow'/>` under host-model.  
Key config: default q35 and 1 vCPU.  
Risk/study: contrasts with nofallback variant; verifies fallback semantics.

### `cpu-host-model-vendor.x86_64-latest.args`
Purpose: verifies host-model vendor-id override translation.  
Key config: `-cpu Haswell,vendor=Libvirt QEMU,...`; TCG, 6 vCPUs.  
Risk/study: vendor string formatting/escaping regressions are common.

### `cpu-host-model-vendor.x86_64-latest.xml`
Purpose: normalized XML for vendor-id override.  
Key config: `<model vendor_id='Libvirt QEMU'/>` under host-model partial.  
Risk/study: ensures vendor_id becomes QEMU `vendor=` not separate flag.

### `cpu-host-model-vendor.xml`
Purpose: source XML for vendor override case.  
Key config: host-model + vendor_id in input form.  
Risk/study: parser must preserve quoted vendor text exactly.

### `cpu-host-passthrough-features.x86_64-latest.args`
Purpose: host-passthrough with explicit feature policies.  
Key config: `-accel kvm`, `-cpu host,migratable=on,abm=on,ds=on,invtsc=off`.  
Risk/study: validates require/force/disable mapping onto host CPU line.

### `cpu-host-passthrough-features.x86_64-latest.xml`
Purpose: normalized XML companion.  
Key config: `<cpu mode='host-passthrough' migratable='on'>` + feature policies.  
Risk/study: check=`none` expected for passthrough; important for migration behavior.

### `cpu-host-passthrough-features.xml`
Purpose: source XML passthrough feature policy test.  
Key config: require/force/disable combination.  
Risk/study: verifies mixed policy precedence conversion.

### `cpu-host-passthrough.x86_64-latest.args`
Purpose: baseline host-passthrough without extra feature edits.  
Key config: `-cpu host,migratable=on`, KVM.  
Risk/study: ensures minimal passthrough path remains simple/stable.

### `cpu-host-passthrough.x86_64-latest.xml`
Purpose: normalized XML for baseline passthrough.  
Key config: `<cpu mode='host-passthrough' check='none' migratable='on'/>`.  
Risk/study: critical default for performance-oriented guests.

### `cpu-host-passthrough.xml`
Purpose: source XML for basic passthrough.  
Key config: only `<cpu mode='host-passthrough'/>`.  
Risk/study: documents automatic augmentation (`check`, `migratable`) in normalization.

### `cpu-hotplug-granularity.ppc64-latest.err`
Purpose: negative test for ppc64 hotplug granularity constraints.  
Key signal: vCPU count must be multiple of granularity 4.  
Risk/study: architecture-specific CPU hotplug rules are easy to violate.

### `cpu-hotplug-granularity.xml`
Purpose: input XML that triggers above error.  
Key config: pseries topology `cores=2 threads=4`, `<vcpu current='2'>8</vcpu>`.  
Risk/study: useful for validating topology-derived granularity logic.

### `cpu-hotplug-startup.x86_64-latest.args`
Purpose: verifies startup vCPU subset -> `-smp ... maxcpus=6`.  
Key config: enabled vcpus and topology become `sockets=3,cores=2`.  
Risk/study: boot CPU ordering/hotpluggable flags must translate deterministically.

### `cpu-hotplug-startup.x86_64-latest.xml`
Purpose: normalized XML with explicit `<vcpus>` state machine.  
Key config: per-vCPU `enabled/hotpluggable/order`; custom qemu64 model.  
Risk/study: catches regressions in startup CPU mask handling.

### `cpu-hotplug-startup.xml`
Purpose: source XML for startup hotplug scenario.  
Key config: mixed enabled/disabled IDs and topology.  
Risk/study: parser must preserve order semantics and non-hotpluggable vCPU0.

### `cpu-kvmclock.x86_64-latest.args`
Purpose: verify `<timer name='kvmclock' present='no'/>` maps to CPU flag.  
Key config: `-cpu core2duo,kvmclock=off`, KVM accel.  
Risk/study: timekeeping flags can silently break guest clock stability.

### `cpu-kvmclock.x86_64-latest.xml`
Purpose: normalized XML with custom CPU and disabled kvmclock timer.  
Key config: `core2duo` exact/partial and clock timer override.  
Risk/study: demonstrates clock config influencing CPU argv, not only RTC args.

### `cpu-kvmclock.xml`
Purpose: source XML for kvmclock disable case.  
Key config: custom CPU + clock timer.  
Risk/study: cross-check XML-to-CPU feature coupling.

### `cpu-minimum1.x86_64-latest.args`
Purpose: minimum CPU mode with model `486` resolves to concrete Haswell feature superset on host.  
Key config: argv uses `-cpu Haswell,...`.  
Risk/study: minimum mode is compatibility-oriented; output model may differ from requested floor.

### `cpu-minimum1.x86_64-latest.xml`
Purpose: normalized XML for minimum mode baseline.  
Key config: `<cpu mode='custom' match='minimum'> <model>486</model>`.  
Risk/study: educates that “minimum” is constraint, not exact result.

### `cpu-minimum1.xml`
Purpose: source XML for minimum CPU floor test.  
Key config: simple `<cpu match='minimum'><model>486</model>`.  
Risk/study: good reference for legacy guest compatibility setup.

### `cpu-minimum2.x86_64-latest.args`
Purpose: minimum mode + disabled long-mode features.  
Key config: resolved to Haswell with `syscall/nx/lm/svm=off`.  
Risk/study: confirms explicit disables survive minimum-model expansion.

### `cpu-minimum2.x86_64-latest.xml`
Purpose: normalized XML for minimum qemu64 + disabled features.  
Key config: four `<feature policy='disable'...>`.  
Risk/study: validates security/compat constraints in minimum mode.

### `cpu-minimum2.xml`
Purpose: source XML for above scenario.  
Key config: minimum model `qemu64` with feature disables.  
Risk/study: catches parser issues around disabled mandatory x86 features.

### `cpu-model-deprecated-features-none.s390x-latest.args`
Purpose: host-model on s390x with default deprecated feature policy.  
Key config: expanded `gen17a-base` line with some `...=off`; KVM s390-ccw.  
Risk/study: s390 feature matrix is large; golden output protects toggling defaults.

### `cpu-model-deprecated-features-none.s390x-latest.xml`
Purpose: normalized XML for default deprecated-features behavior.  
Key config: `<cpu mode='host-model' check='partial'/>`.  
Risk/study: baseline for comparing on/off variants.

### `cpu-model-deprecated-features-none.xml`
Purpose: source XML baseline without deprecated_features attribute.  
Key config: minimal s390x host-model config.  
Risk/study: verifies default policy resolution path.

### `cpu-model-deprecated-features-off.s390x-8.2.0.err`
Purpose: negative test for unsupported deprecated feature toggling on older machine/version.  
Key signal: toggling deprecated features unsupported.  
Risk/study: version-gated behavior must fail clearly.

### `cpu-model-deprecated-features-off.s390x-8.2.0.xml`
Purpose: input that triggers the 8.2 rejection.  
Key config: `deprecated_features='off'` on host-model.  
Risk/study: machine type compatibility boundary test.

### `cpu-model-deprecated-features-off.s390x-latest.args`
Purpose: latest supported argv when deprecated features are off.  
Key config: s390 feature line includes selected `...=off` toggles (e.g., `cte`, `bpb`, `te`, `csske`).  
Risk/study: ensures policy maps to concrete CPU mask.

### `cpu-model-deprecated-features-off.s390x-latest.xml`
Purpose: normalized XML for supported off-policy case.  
Key config: `<cpu ... deprecated_features='off'/>`.  
Risk/study: guards schema and capability negotiation.

### `cpu-model-deprecated-features-off.xml`
Purpose: source XML for deprecated_features off.  
Key config: host-model partial + off attribute.  
Risk/study: reference for user-facing configuration semantics.

### `cpu-model-deprecated-features-on.s390x-latest.args`
Purpose: latest supported argv when deprecated features are on.  
Key config: same base model but deprecated bits `cte/bpb/te` enabled.  
Risk/study: compares directly with “off” to ensure polarity correctness.

### `cpu-model-deprecated-features-on.s390x-latest.xml`
Purpose: normalized XML on-policy case.  
Key config: `deprecated_features='on'`.  
Risk/study: proves explicit opt-in is represented.

### `cpu-model-deprecated-features-on.xml`
Purpose: source XML for deprecated features enabled.  
Key config: host-model partial + on attribute.  
Risk/study: helps audit backward-compat demands on s390 guests.

### `cpu-no-removed-features.x86_64-latest.args`
Purpose: ensure optional removed CPU features aren’t forced into argv.  
Key config: plain `-cpu core2duo` (no extra optionals emitted).  
Risk/study: protects against reintroducing removed flags from XML optional features.

### `cpu-no-removed-features.x86_64-latest.xml`
Purpose: normalized XML with optional `osxsave` and `ospke`.  
Key config: custom exact core2duo + optional features.  
Risk/study: optional unsupported features must be harmless.

### `cpu-no-removed-features.xml`
Purpose: source XML for optional removed-feature scenario.  
Key config: `match='exact'` with optional features.  
Risk/study: parser should retain optional metadata without forcing argv.

### `cpu-nofallback.x86_64-8.0.0.args`
Purpose: strict custom model with fallback forbidden.  
Key config: `-cpu EPYC-Milan,...=off` on i440fx-8.0 under KVM.  
Risk/study: checks exact-model enforcement and explicit disables.

### `cpu-nofallback.x86_64-8.0.0.xml`
Purpose: normalized XML for nofallback custom CPU.  
Key config: `<model fallback='forbid'>EPYC-Milan</model>` plus disables.  
Risk/study: critical for deterministic migration compatibility contracts.

### `cpu-nofallback.xml`
Purpose: source XML for nofallback CPU policy.  
Key config: `match='exact'`, fallback forbid, feature disables.  
Risk/study: mirrors user intent where fallback must never happen.

### `cpu-numa-disjoint.x86_64-latest.args`
Purpose: verify disjoint CPU ranges in NUMA cells map to multiple `cpus=` entries.  
Key config: two RAM backends and `-numa node ... cpus=0-3,8-11` etc.  
Risk/study: disjoint sets must preserve ordering and sizing.

### `cpu-numa-disjoint.x86_64-latest.xml`
Purpose: normalized XML with disjoint NUMA CPU maps.  
Key config: custom qemu64 topology + `<numa><cell ... cpus='0-3,8-11'/>`.  
Risk/study: guards non-contiguous cpuset serialization.

### `cpu-numa-disjoint.xml`
Purpose: source XML for disjoint NUMA mapping.  
Key config: topology + two cells with split ranges.  
Risk/study: useful for complex pinning scenarios.

### `cpu-numa-disordered.x86_64-latest.args`
Purpose: verify cell IDs stay semantic even when CPU ranges are “out of natural order.”  
Key config: 3 node RAM backends; node1 uses cpus 11-15, node2 uses 6-10.  
Risk/study: libvirt must not reorder semantically by cpuset only.

### `cpu-numa-disordered.x86_64-latest.xml`
Purpose: normalized XML preserving disordered IDs.  
Key config: cells listed id 0/1/2 with respective cpus.  
Risk/study: validates stable mapping between id and generated QEMU nodes.

### `cpu-numa-disordered.xml`
Purpose: source XML where cell elements are intentionally out of order.  
Key config: order `0,2,1` in XML.  
Risk/study: parser normalization should canonicalize without changing meaning.

### `cpu-numa-distance-nonexistent-sibling.x86_64-latest.err`
Purpose: negative validation for NUMA distance references.  
Key signal: sibling id 2 invalid for defined cells.  
Risk/study: prevents silent acceptance of broken latency topology.

### `cpu-numa-distance-nonexistent-sibling.xml`
Purpose: malformed input causing above NUMA distance error.  
Key config: cell id1 has sibling id2 while only cells 0/1 exist.  
Risk/study: validates strict sibling ID bounds checking.

### `cpu-numa-memory-oldstyle.x86_64-10.2.0.args`
Purpose: ensure pre-5.1 machine keeps old `-numa ... mem=` syntax.  
Key config: i440fx-5.0, `-numa node,...,mem=107` (MB style).  
Risk/study: compatibility with legacy QEMU CLI format.

### `cpu-numa-memory-oldstyle.x86_64-10.2.0.xml`
Purpose: normalized XML for oldstyle memory syntax test.  
Key config: custom qemu64 NUMA cells with KiB memory.  
Risk/study: internal units convert correctly while output style depends on machine age.

### `cpu-numa-memory-oldstyle.xml`
Purpose: source XML explicitly documenting old-style expectation.  
Key config: comment notes deliberate pre-5.1 machine use.  
Risk/study: valuable regression anchor for commandline formatter branches.

### `cpu-numa-memshared.x86_64-latest.args`
Purpose: verify per-cell memAccess mapping to file-backed memory backends with `share=`.  
Key config: node0 `memory-backend-file share:true`, node1 share:false.  
Risk/study: shared/private NUMA memory semantics affect DAX/SHM behavior.

### `cpu-numa-memshared.x86_64-latest.xml`
Purpose: normalized XML with `memAccess='shared'|'private'`.  
Key config: two cells plus topology.  
Risk/study: confirms memAccess survives parser and reaches backend objects.

### `cpu-numa-memshared.xml`
Purpose: source XML for NUMA shared/private memory.  
Key config: explicit cell IDs and memAccess values.  
Risk/study: catches accidental loss of memAccess attributes.

### `cpu-numa-no-memory-element.x86_64-latest.args`
Purpose: test NUMA with only `currentMemory` (no top-level memory element) still resolves to per-node backends.  
Key config: two `memory-backend-ram` objects with computed sizes.  
Risk/study: memory source inference path must remain robust.

### `cpu-numa-no-memory-element.x86_64-latest.xml`
Purpose: normalized XML where `<memory>` got materialized.  
Key config: custom topology + two NUMA cells.  
Risk/study: normalization should fill required defaults consistently.

### `cpu-numa-no-memory-element.xml`
Purpose: source XML lacking `<memory>` element intentionally.  
Key config: only `<currentMemory>` with out-of-order cell IDs.  
Risk/study: exercises defaulting and cell sorting behavior.

### `cpu-numa1.x86_64-latest.args`
Purpose: baseline 2-cell NUMA mapping.  
Key config: two memdev objects, contiguous cpus 0-7 / 8-15.  
Risk/study: canonical NUMA generation reference for many adjacent tests.

### `cpu-numa1.x86_64-latest.xml`
Purpose: normalized XML for baseline NUMA case.  
Key config: exact qemu64, topology 2x4x2, 2 cells.  
Risk/study: used as stable comparator for ordering edge cases.

### `cpu-numa1.xml`
Purpose: source XML for baseline NUMA.  
Key config: cells without explicit ids in source.  
Risk/study: parser assigns IDs deterministically.

### `cpu-numa2.x86_64-latest.args`
Purpose: same semantic NUMA as numa1 but input id order differs.  
Key config: output canonicalizes to node0 then node1.  
Risk/study: verifies order-insensitive parsing.

### `cpu-numa2.x86_64-latest.xml`
Purpose: normalized XML for reordered-id input.  
Key config: canonical id ordering in output.  
Risk/study: protects canonicalization rules.

### `cpu-numa2.xml`
Purpose: source XML with cells declared id1 then id0.  
Key config: explicit swapped IDs.  
Risk/study: ensures sorting does not break cpuset mapping.

### `cpu-numa3.x86_64-latest.err`
Purpose: invalid NUMA IDs error case.  
Key signal: IDs must be contiguous starting at 0.  
Risk/study: hard validation avoids malformed guest topology.

### `cpu-numa3.xml`
Purpose: malformed input with ids 1 and 2 only.  
Key config: missing id0.  
Risk/study: catches non-contiguous ID definitions.

### `cpu-phys-bits-emulate-bare.x86_64-latest.args`
Purpose: host-passthrough maxphysaddr emulate without explicit bits.  
Key config: `-cpu host,...,host-phys-bits=off`.  
Risk/study: ensure “emulate bare” maps to disabling host phys bits passthrough.

### `cpu-phys-bits-emulate-bare.x86_64-latest.xml`
Purpose: normalized XML for emulate mode without bits.  
Key config: `<maxphysaddr mode='emulate'/>`.  
Risk/study: distinguishes from emulate-with-bits and passthrough modes.

### `cpu-phys-bits-emulate-bare.xml`
Purpose: source XML for above behavior.  
Key config: host-passthrough + maxphysaddr emulate.  
Risk/study: small but important API surface for migration tuning.

### `cpu-phys-bits-emulate.x86_64-latest.args`
Purpose: emulate physical address width with explicit limit.  
Key config: `-cpu host,...,phys-bits=42`.  
Risk/study: wrong mapping can cause guest address-size mismatches.

### `cpu-phys-bits-emulate.x86_64-latest.xml`
Purpose: normalized XML for emulate bits=42.  
Key config: `<maxphysaddr mode='emulate' bits='42'/>`.  
Risk/study: bit-width must round-trip exactly.

### `cpu-phys-bits-emulate.xml`
Purpose: source XML for emulate bits=42 case.  
Key config: host-passthrough with maxphysaddr override.  
Risk/study: used with host-passthrough path, not only custom models.

### `cpu-phys-bits-emulate2.x86_64-latest.args`
Purpose: host-model variant of phys-bits emulate.  
Key config: resolved to Haswell with `phys-bits=42`.  
Risk/study: confirms feature applies in host-model, not only passthrough.

### `cpu-phys-bits-emulate2.x86_64-latest.xml`
Purpose: normalized XML for host-model emulate bits.  
Key config: `<cpu mode='host-model' ...><maxphysaddr .../>`.  
Risk/study: validates CPU mode-agnostic maxphysaddr handling.

### `cpu-phys-bits-emulate2.xml`
Purpose: source XML for host-model emulate2.  
Key config: attribute order variation (`bits` before `mode`).  
Risk/study: parser should ignore attribute ordering.

### `cpu-phys-bits-limit.x86_64-latest.args`
Purpose: passthrough with host phys bits plus cap.  
Key config: `host-phys-bits=on,host-phys-bits-limit=39`.  
Risk/study: cap semantics critical for migration between heterogeneous hosts.

### `cpu-phys-bits-limit.x86_64-latest.xml`
Purpose: normalized XML for passthrough limit mode.  
Key config: `<maxphysaddr mode='passthrough' limit='39'/>`.  
Risk/study: limit is valid only in passthrough mode.

### `cpu-phys-bits-limit.xml`
Purpose: source XML for capped passthrough.  
Key config: explicit limit attribute.  
Risk/study: ensures schema validation and cmdline mapping alignment.

### `cpu-phys-bits-passthrough.x86_64-latest.args`
Purpose: passthrough of host phys bits without cap.  
Key config: `host-phys-bits=on`.  
Risk/study: baseline for comparing with emulate/limit variants.

### `cpu-phys-bits-passthrough.x86_64-latest.xml`
Purpose: normalized XML passthrough mode no limit.  
Key config: `<maxphysaddr mode='passthrough'/>`.  
Risk/study: must not emit incompatible bits field.

### `cpu-phys-bits-passthrough.xml`
Purpose: source XML for passthrough maxphysaddr.  
Key config: minimal host-passthrough + maxphysaddr.  
Risk/study: round-trip canonical reference.

### `cpu-phys-bits-passthrough2.x86_64-latest.err`
Purpose: negative test for invalid passthrough+bites combo.  
Key signal: bits cannot be set with mode passthrough.  
Risk/study: prevents ambiguous or contradictory CPU config.

### `cpu-phys-bits-passthrough2.xml`
Purpose: malformed input for above error.  
Key config: `<maxphysaddr mode='passthrough' bits='42'/>`.  
Risk/study: schema-level invalid combination test.

### `cpu-qemu-host-passthrough.x86_64-latest.err`
Purpose: reject host-passthrough in pure qemu (TCG) domain.  
Key signal: unsupported by hypervisor.  
Risk/study: separates KVM-only CPU modes from emulation.

### `cpu-qemu-host-passthrough.x86_64-latest.xml`
Purpose: input XML that should fail under qemu domain.  
Key config: `type='qemu'` with host-passthrough cpu.  
Risk/study: capability gating correctness.

### `cpu-qemu-host-passthrough.xml`
Purpose: source XML for unsupported qemu passthrough test.  
Key config: minimal failing config.  
Risk/study: prevents silent downgrades to host-model/custom.

### `cpu-s390-features.s390x-latest.args`
Purpose: custom s390 model with feature require/disable policies.  
Key config: `-cpu zEC12,dfppc=on,stckf=off`.  
Risk/study: validates policy mapping on s390 target.

### `cpu-s390-features.s390x-latest.xml`
Purpose: normalized XML companion.  
Key config: custom exact zEC12 + feature policies.  
Risk/study: confirms check='partial' injection and panic/memballoon defaults.

### `cpu-s390-features.xml`
Purpose: source XML for s390 feature policy case.  
Key config: require `dfppc`, disable `stckf`.  
Risk/study: important for IBM Z compatibility tuning.

### `cpu-s390-zEC12.s390x-latest.args`
Purpose: basic exact s390 model selection test.  
Key config: `-cpu zEC12`.  
Risk/study: baseline for s390 CPU model resolution.

### `cpu-s390-zEC12.s390x-latest.xml`
Purpose: normalized XML for zEC12 exact model.  
Key config: fallback forbid and partial check added.  
Risk/study: ensures strict model intent preserved.

### `cpu-s390-zEC12.xml`
Purpose: source XML for zEC12 model.  
Key config: custom exact mode.  
Risk/study: sanity reference for s390 CPU model path.

### `cpu-strict1.x86_64-latest.args`
Purpose: strict match with mixed feature policies.  
Key config: resolved Haswell line with many on/off toggles.  
Risk/study: strict mode should reject incompatible hosts, not silently relax.

### `cpu-strict1.x86_64-latest.xml`
Purpose: normalized XML expressing full strict policy matrix.  
Key config: `match='strict'` + require/optional/force/disable/forbid features.  
Risk/study: high-value coverage for policy translation semantics.

### `cpu-strict1.xml`
Purpose: source XML for strict feature policy stress case.  
Key config: extensive feature policy list.  
Risk/study: catches parser naming conversions (`ds_cpl`->`ds-cpl`, etc.).

### `cpu-topology1.x86_64-latest.args`
Purpose: topology with maxcpus > current (hotplug headroom).  
Key config: `-smp 1,maxcpus=6,sockets=3,cores=2`.  
Risk/study: verifies current vs max vCPU translation.

### `cpu-topology1.x86_64-latest.xml`
Purpose: normalized XML for topology1.  
Key config: vcpu current=1 total=6; custom qemu64 topology.  
Risk/study: ensures capacity planning survives formatting.

### `cpu-topology1.xml`
Purpose: source XML for topology1.  
Key config: basic `<topology>` only.  
Risk/study: default CPU mode resolution tested via normalization.

### `cpu-topology2.x86_64-latest.args`
Purpose: topology variant with threads=3.  
Key config: `-smp 6,sockets=1,cores=2,threads=3`.  
Risk/study: unusual SMT width can expose parser arithmetic bugs.

### `cpu-topology2.x86_64-latest.xml`
Purpose: normalized XML for topology2.  
Key config: explicit topology dimensions, no maxcpus.  
Risk/study: total vCPU consistency check (1*2*3=6).

### `cpu-topology2.xml`
Purpose: source XML for topology2.  
Key config: topology only; qemu domain.  
Risk/study: verifies direct mapping when total equals product.

### `cpu-topology3.x86_64-latest.args`
Purpose: topology with multiple sockets and no hotplug reserve.  
Key config: `-smp 6,sockets=3,cores=2,threads=1`.  
Risk/study: contrasts topology1 where current<max.

### `cpu-topology3.x86_64-latest.xml`
Purpose: normalized XML for topology3.  
Key config: exact qemu64 topology.  
Risk/study: arithmetic guard for sockets*cores*threads equals vcpu.

### `cpu-topology3.xml`
Purpose: source XML for topology3.  
Key config: minimal topology declaration.  
Risk/study: ensures canonical output with explicit CPU mode.

### `cpu-topology4.x86_64-latest.args`
Purpose: topology including dies with hotplug reserve.  
Key config: `-smp 1,maxcpus=6,sockets=1,dies=3,cores=2`.  
Risk/study: die dimension handling was historically fragile.

### `cpu-topology4.x86_64-latest.xml`
Purpose: normalized XML for dies-aware topology.  
Key config: current=1 total=6 with dies=3.  
Risk/study: validates die support in x86 topology model.

### `cpu-topology4.xml`
Purpose: source XML for topology4.  
Key config: explicit dies in `<topology>`.  
Risk/study: parser should preserve dies even if older backends ignore it.

### `cpu-topology5.aarch64-latest.args`
Purpose: non-x86 topology test with clusters on aarch64 virt machine.  
Key config: `-smp 1,maxcpus=8,...,clusters=2,cores=2,threads=2`; GICv2.  
Risk/study: architecture-specific topology fields (`clusters`) must pass through.

### `cpu-topology5.aarch64-latest.xml`
Purpose: normalized XML for arm topology with clusters.  
Key config: `<features><gic version='2'/>`; topology includes clusters.  
Risk/study: confirms arm machine defaults + no PCI legacy assumptions.

### `cpu-topology5.xml`
Purpose: source XML for aarch64 topology test.  
Key config: current=1 total=8; clusters present.  
Risk/study: good reference for ARM CPU topology authoring.

### `cpu-translation.x86_64-latest.args`
Purpose: checks feature-name translation from libvirt to QEMU flags plus paravirt feature mapping.  
Key config: `pclmulqdq`, `ds-cpl`, `nodeid-msr`, plus `kvm-pv-eoi/unhalt`.  
Risk/study: translation tables are brittle; this guards alias correctness.

### `cpu-translation.x86_64-latest.xml`
Purpose: normalized XML containing translated canonical feature names and `<features>` APIC/PV spinlock.  
Key config: `pclmuldq`, `cmp_legacy` etc in XML -> QEMU forms in args.  
Risk/study: validates both CPU-feature and platform-feature translation layers.

### `cpu-translation.xml`
Purpose: source XML for translation mapping test.  
Key config: custom Haswell with require features and APIC/PV settings.  
Risk/study: central reference for naming discrepancies across APIs.

### `cpu-tsc-frequency.x86_64-latest.args`
Purpose: maps TSC timer frequency config to CPU `tsc-frequency=` and `invtsc`.  
Key config: `-cpu Haswell,...,invtsc=on,tsc-frequency=4567890000`.  
Risk/study: timing misconfig impacts clock drift and live migration safety.

### `cpu-tsc-frequency.x86_64-latest.xml`
Purpose: normalized XML for tsc frequency case.  
Key config: host-model + required `invtsc`; `<timer name='tsc' frequency='...'>`.  
Risk/study: ensures clock and CPU sections are jointly enforced.

### `cpu-tsc-frequency.xml`
Purpose: source XML for TSC frequency test.  
Key config: host-model with placeholder model fallback allow + tsc timer frequency.  
Risk/study: demonstrates expected normalization cleanup.

### `cpuset-invalid.x86_64-latest.err`
Purpose: negative parser test for malformed CPU bitmap.  
Key signal: failed to parse cpuset `aaa`.  
Risk/study: input validation must reject non-bitmap tokens early.

### `cpuset-invalid.xml`
Purpose: malformed XML input for cpuset parsing error.  
Key config: `<vcpu cpuset='aaa'>2</vcpu>`.  
Risk/study: guards robustness of affinity parser.

### `cputune-cpuset-big-id.x86_64-latest.args`
Purpose: verifies large CPU IDs in pinning metadata are accepted and don’t alter base argv generation.  
Key config: cputune pins include `16383`, `4096`; qemu64 + 2 vcpus.  
Risk/study: host-side scheduler may still reject impossible IDs at runtime; parser only validates syntax/range type.

### `cputune-cpuset-big-id.x86_64-latest.xml`
Purpose: normalized XML with large cpuset values.  
Key config: `<vcpupin>` entries with high IDs.  
Risk/study: ensures bitmap type supports big CPU numbers.

### `cputune-cpuset-big-id.xml`
Purpose: source XML for large-cpuset pinning test.  
Key config: qemu domain + disk + cpupin values.  
Risk/study: useful for large NUMA host scenarios.

### `cputune-iothreadsched-toomuch.x86_64-latest.err`
Purpose: negative validation when scheduling references undefined iothread ID.  
Key signal: cannot find iothread 2 when only 1 exists.  
Risk/study: catches mismatched iothreads/iothreadsched declarations.

### `cputune-iothreadsched-toomuch.xml`
Purpose: input causing iothreadsched bounds error.  
Key config: `<iothreads>1</iothreads>` but schedule for IDs 1 and 2.  
Risk/study: scheduler config integrity check.

### `cputune-numatune.x86_64-latest.args`
Purpose: integration of cputune pins + numatune auto placement.  
Key config: memory backend with `host-nodes:[0,1,2,3],policy:bind`; iothreads objects emitted.  
Risk/study: cross-subsystem interaction (affinity + NUMA policy) often regresses.

### `cputune-numatune.x86_64-latest.xml`
Purpose: normalized XML for cputune/numatune combination.  
Key config: `vcpu placement='auto'`, emulatorpin, iothreadpin, numatune strict auto.  
Risk/study: confirms auto-placement translates to explicit backend node mask.

### `cputune-numatune.xml`
Purpose: source XML for above cross-feature case.  
Key config: minimal devices, iothreads=2, numatune strict auto.  
Risk/study: regression anchor for scheduler/allocator coordination.

### `cputune-vcpusched-overlap.x86_64-latest.err`
Purpose: invalid overlapping `vcpusched vcpus=` ranges.  
Key signal: ranges must not overlap.  
Risk/study: avoids ambiguous scheduler policy assignment.

### `cputune-vcpusched-overlap.xml`
Purpose: input with overlapping `0-1` and `1-2`.  
Key config: cputune with FIFO priorities.  
Risk/study: validates range disjointness enforcement.

### `cputune-zero-shares.x86_64-latest.args`
Purpose: ensures `shares=0` is accepted and does not break argv generation.  
Key config: qemu64, 2 vcpus, standard disk stack; no explicit cgroup args in QEMU CLI.  
Risk/study: host cgroup interpretation of zero may differ; libvirt keeps value.

### `cputune-zero-shares.x86_64-latest.xml`
Purpose: normalized XML with zero shares.  
Key config: cputune shares/period/quota + vcpupin/emulatorpin.  
Risk/study: boundary-value test for scheduler knobs.

### `cputune-zero-shares.xml`
Purpose: source XML for zero-shares boundary case.  
Key config: identical tuning values in input.  
Risk/study: parser should not coerce zero to default.

### `cputune.x86_64-latest.args`
Purpose: broad cputune coverage with multiple iothreads and sched classes.  
Key config: 4 iothread objects emitted; vcpusched/iothreadsched expanded ranges.  
Risk/study: verifies range expansion and deterministic per-thread policy emission.

### `cputune.x86_64-latest.xml`
Purpose: normalized XML for full cputune matrix.  
Key config: shares/period/quota/global/iothread quotas, pinning, sched policies.  
Risk/study: comprehensive integration fixture for CPU tuning translation.

### `cputune.xml`
Purpose: source XML using compact range syntax (`1-3,^2`, `2-3`).  
Key config: same semantics as normalized output with compressed selectors.  
Risk/study: parser expansion correctness test.

### `crypto-builtin.x86_64-latest.args`
Purpose: verifies virtio-crypto device with builtin backend translation.  
Key config: `cryptodev-backend-builtin` object + `virtio-crypto-pci`; q35 with NUMA and hotplug memory.  
Risk/study: multi-object device wiring is error-prone.

### `crypto-builtin.x86_64-latest.xml`
Purpose: normalized XML for builtin crypto backend.  
Key config: `<crypto model='virtio' type='qemu'><backend model='builtin' queues='1'/>`.  
Risk/study: ensures backend and frontend addresses stay consistent.

### `crypto-builtin.xml`
Purpose: source XML for crypto-builtin case (already near-normalized).  
Key config: q35 PCIe topology + crypto device block.  
Risk/study: regression guard for crypto schema and qemu object generation.

### `default-kvm-host-arch.x86_64-latest.args`
Purpose: defaults expansion for minimal KVM domain on host arch.  
Key config: `type='kvm'` resolves to `-accel kvm -cpu qemu64`, standard default devices.  
Risk/study: baseline for defaulting logic across releases.

### `default-kvm-host-arch.x86_64-latest.xml`
Purpose: normalized fully-specified XML from minimal input.  
Key config: machine/arch inferred, CPU model set, default controllers/inputs/audio/balloon added.  
Risk/study: canonicalization changes here have broad downstream impact.

### `default-kvm-host-arch.xml`
Purpose: sparse source XML for defaults expansion test.  
Key config: only name/uuid/mem/vcpu/os type.  
Risk/study: ensures deterministic default completion.

### `default-qemu-host-arch.x86_64-latest.args`
Purpose: defaults expansion for TCG (`type='qemu'`) path.  
Key config: `-accel tcg -cpu qemu64`, otherwise similar default device stack.  
Risk/study: differentiates KVM vs TCG defaults.

### `default-qemu-host-arch.x86_64-latest.xml`
Purpose: normalized XML for qemu domain defaults.  
Key config: type qemu, custom exact qemu64 model.  
Risk/study: ensures hypervisor type influences accel/CPU mode only where intended.

### `default-qemu-host-arch.xml`
Purpose: minimal source XML for qemu defaulting path.  
Key config: no explicit arch/machine in `<type>`.  
Risk/study: tests host-arch inference and defaults.

### `default-video-type-aarch64.aarch64-latest.args`
Purpose: default video model selection on aarch64 virt with VNC.  
Key config: auto-added `virtio-gpu-pci` + PCIe root ports, gicv2, no balloon.  
Risk/study: per-arch default video policy must stay architecture-aware.

### `default-video-type-aarch64.aarch64-latest.xml`
Purpose: normalized XML showing chosen video model/type.  
Key config: `<video><model type='virtio'.../>` + VNC graphics.  
Risk/study: confirms default video decision engine output.

### `default-video-type-aarch64.xml`
Purpose: sparse source for aarch64 default video selection.  
Key config: includes only VNC graphics and no explicit video.  
Risk/study: verifies implicit video insertion.

### `default-video-type-loongarch64.loongarch64-latest.args`
Purpose: default video/audio on loongarch64 virt + spice.  
Key config: `virtio-vga`, spice audio backend, `-cpu la464`.  
Risk/study: loongarch defaults are newer and more likely to regress.

### `default-video-type-loongarch64.loongarch64-latest.xml`
Purpose: normalized XML showing virtio video + spice stack.  
Key config: explicit ACPI feature, custom la464 CPU model.  
Risk/study: architecture-specific defaults for graphics path.

### `default-video-type-loongarch64.xml`
Purpose: source XML for loongarch default-video test.  
Key config: spice graphics, no video explicit.  
Risk/study: ensures predictable auto-selection.

### `default-video-type-ppc64.ppc64-latest.args`
Purpose: default video on pseries with VNC under KVM.  
Key config: usb ohci + usb input devices, `VGA` device, host CPU passthrough.  
Risk/study: pseries has unique bus/input defaults.

### `default-video-type-ppc64.ppc64-latest.xml`
Purpose: normalized XML for ppc64 default video case.  
Key config: video type `vga`, spapr pci-root model, panic pseries.  
Risk/study: cross-arch default device matrix coverage.

### `default-video-type-ppc64.xml`
Purpose: sparse source for ppc64 default video selection.  
Key config: vnc graphics only; no explicit video/input.  
Risk/study: ensures automatic USB input/video behavior on pseries.

### `default-video-type-riscv64.riscv64-latest.args`
Purpose: default video path on riscv64 virt with spice.  
Key config: `virtio-vga`, spice audio, cpu `rv64`, PCIe root ports.  
Risk/study: riscv defaults still evolving; this pins expected behavior.

### `default-video-type-riscv64.riscv64-latest.xml`
Purpose: normalized XML for riscv64 default video.  
Key config: custom exact rv64 + virtio video.  
Risk/study: validates no legacy VGA fallback on this arch.

### `default-video-type-riscv64.xml`
Purpose: sparse input XML for riscv64 default video.  
Key config: spice graphics and no explicit video.  
Risk/study: confirms deterministic virtio video insertion.

### `default-video-type-s390x.s390x-latest.args`
Purpose: default video on s390x with VNC.  
Key config: `virtio-gpu-ccw` device address on CCW bus; host-model s390 CPU expansion.  
Risk/study: CCW address generation and GPU model selection are architecture-specific risks.

### `default-video-type-s390x.s390x-latest.xml`
Purpose: normalized XML showing s390x default graphics/video.  
Key config: virtio video with ccw address, panic model s390.  
Risk/study: confirms non-PCI addressing path.

### `default-video-type-s390x.xml`
Purpose: source XML for s390x default video test.  
Key config: VNC and no explicit video.  
Risk/study: baseline for s390 default device policy.

### `default-video-type-x86_64.x86_64-latest.args`
Purpose: default video selection on x86_64 KVM with spice.  
Key config: `cirrus-vga` chosen, spice audio backend.  
Risk/study: x86 legacy default choice (cirrus vs std/vga/virtio) can change unexpectedly.

### `default-video-type-x86_64.x86_64-latest.xml`
Purpose: normalized XML showing cirrus default model.  
Key config: `<video><model type='cirrus' .../>`.  
Risk/study: keeps UI stack defaults backward-compatible.

### `default-video-type-x86_64.xml`
Purpose: sparse source XML for x86 default video selection.  
Key config: spice graphics, no explicit video.  
Risk/study: tests defaulting against common desktop VM config.

### `devices-acpi-index.x86_64-latest.args`
Purpose: validates `<acpi index='...'>` per-device mapping into QEMU `acpi-index=` properties.  
Key config: applied on virtio disks, interfaces, and video; ACPI enabled machine.  
Risk/study: wrong index propagation breaks guest firmware device ordering.

### `devices-acpi-index.x86_64-latest.xml`
Purpose: normalized XML with explicit ACPI indexes across devices.  
Key config: disk/interface/video `<acpi index='...'>` annotations.  
Risk/study: integration between device XML and firmware enumeration semantics.

### `devices-acpi-index.xml`
Purpose: source XML for ACPI index propagation test.  
Key config: explicit indexes and PCI addresses.  
Risk/study: strong regression coverage for hotplug/device naming in guests.

### `disk-active-commit.x86_64-latest.args`
Purpose: post-normalization args after active commit state cleanup.  
Key config: qcow2 overlay + raw backing blockdev chain, no mirror job runtime state.  
Risk/study: ensures transient mirror metadata doesn’t leak into launch XML->argv path.

### `disk-active-commit.x86_64-latest.xml`
Purpose: normalized XML stripping runtime `<mirror job='active-commit'>`.  
Key config: keeps backingStore chain only.  
Risk/study: separates persistent config from live block-job state.

### `disk-active-commit.xml`
Purpose: source XML representing active commit in-progress domain XML.  
Key config: `<mirror type='block' job='active-commit'>`.  
Risk/study: verifies libvirt sanitization of runtime-only state.

### `disk-address-conflict.x86_64-latest.err`
Purpose: negative check for duplicate drive address assignment.  
Key signal: duplicate controller/bus/target/unit conflict.  
Risk/study: prevents ambiguous guest storage attachment.

### `disk-address-conflict.xml`
Purpose: input with one implicit and one explicit conflicting SATA drive address.  
Key config: second disk explicitly set to unit 0 that first already consumes.  
Risk/study: validates auto-assignment conflict detection.

### `disk-aio-io_uring.x86_64-latest.args`
Purpose: verify `io='io_uring'` maps to blockdev `aio":"io_uring"` for file and block sources.  
Key config: blockdev graph with qcow2 format layers and virtio-blk devices.  
Risk/study: io_uring support depends on host/QEMU; config must serialize correctly.

### `disk-aio-io_uring.x86_64-latest.xml`
Purpose: normalized XML for io_uring disk drivers.  
Key config: both disks have `<driver ... io='io_uring'/>`.  
Risk/study: confirms backend type-agnostic propagation of aio mode.

### `disk-aio-io_uring.xml`
Purpose: source XML for io_uring scenario.  
Key config: mixed file/block virtio disks with explicit PCI slots.  
Risk/study: casing/format normalization of hex slots (`0x0A` -> `0x0a`) verified.

### `disk-aio.x86_64-latest.args`
Purpose: classic AIO mode test (`native` and `threads`) with cache interactions.  
Key config: blockdev uses `aio:native` + `cache.direct:true` for disk; cdrom uses `threads` read-only.  
Risk/study: wrong cache/aio combo can hurt performance or correctness.

### `disk-aio.x86_64-latest.xml`
Purpose: normalized XML for mixed aio disk/cdrom setup.  
Key config: disk qcow2 cache none io native; cdrom raw io threads readonly.  
Risk/study: ensures per-device driver knobs preserved.

### `disk-aio.xml`
Purpose: source XML for mixed AIO modes.  
Key config: block disk + block cdrom on IDE.  
Risk/study: baseline for legacy storage tuning options.

### `disk-arm-virtio-sd.aarch64-latest.args`
Purpose: ARM board storage mix test (sd + virtio-mmio + network backends).  
Key config: `-drive if=sd` for file/nbd/gluster plus virtio-blk-device blockdev; kernel/initrd/dtb cmdline boot.  
Risk/study: legacy ARM machine path uses non-PCI virtio-mmio and older drive syntax.

### `disk-arm-virtio-sd.aarch64-latest.xml`
Purpose: normalized XML showing mixed disk protocols and buses.  
Key config: SD targets `sda/sdb/sdc`, virtio `vda` with virtio-mmio address.  
Risk/study: network disk host defaults (ports/transports) and bus selection correctness.

### `disk-arm-virtio-sd.xml`
Purpose: source XML for ARM mixed-storage test.  
Key config: file + nbd + gluster + virtio disk definitions; kernel boot artifacts.  
Risk/study: broad integration case for protocol parsing and ARM-specific bus mapping.

### `disk-attaching-partition-nosupport.x86_64-latest.err`
Purpose: negative test rejecting partition-like target names for disk devices.  
Key signal: target `vdb1` invalid; partitions not allowed in target dev names.  
Risk/study: avoids ambiguous guest disk vs partition semantics.

### `disk-attaching-partition-nosupport.xml`
Purpose: malformed input driving above error.  
Key config: virtio disk target `vdb1`.  
Risk/study: input validation for storage target naming.

