# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-memory-vcpu-no-cpuset-and-placement.x86_64-latest.args

Source group: `group-029813-a9cde994c65f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-rss.xml`
Purpose: input fixture for virtio-net RSS feature flags.  
Key points: tests `<driver rss='on'/>`, `<driver rss_hash_report='on'/>`, and mixed off/on combinations on `type='user'` interfaces; depends on libvirt→QEMU virtio-net capability mapping.  
Risk/study: capability gating differs by QEMU version, so this is mainly parser/argv regression coverage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-rxqueuesize-invalid-size.x86_64-latest.err`
Purpose: negative expected error text for invalid virtio RX queue size.  
Key points: enforces power-of-two validation (`rx_queue_size`).  
Risk/study: message stability matters; tests can fail on wording-only changes.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-rxqueuesize-invalid-size.xml`
Purpose: invalid input fixture (`rx_queue_size='511'`).  
Key points: exercises schema+semantic validation path before launch generation.  
Risk/study: confirms constraint is semantic, not just XML syntax.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-rxtxqueuesize.x86_64-latest.args`
Purpose: expected QEMU argv for valid RX/TX queue sizing.  
Key points: maps to `virtio-net-pci` with `rx_queue_size=512`, `tx_queue_size=1024`.  
Risk/study: exact numeric propagation and JSON argv formatting are regression-sensitive.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-rxtxqueuesize.x86_64-latest.xml`
Purpose: normalized/expanded domain XML for queue-size case.  
Key points: explicit CPU model/controllers/addresses added by canonicalization.  
Risk/study: compare against source XML to learn default expansion behavior.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-rxtxqueuesize.xml`
Purpose: minimal input fixture for virtio RX/TX queue sizes.  
Key points: only core interface driver attrs are user-provided.  
Risk/study: baseline for canonical expansion and argv mapping tests.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming-hostdev.x86_64-latest.args`
Purpose: expected argv for virtio failover teaming with PCI hostdev pair.  
Key points: `virtio-net-pci failover=true` plus `vfio-pci failover_pair_id=...`.  
Risk/study: hostdev IDs/alias linkage must stay consistent.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming-hostdev.x86_64-latest.xml`
Purpose: normalized XML for hostdev teaming scenario.  
Key points: persistent virtio aliases (`ua-backup*`) and transient hostdev references (`persistent='ua-backup*'`).  
Risk/study: alias resolution is a key integration contract.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming-hostdev.xml`
Purpose: source fixture for hostdev teaming.  
Key points: same logical pairing as latest.xml but as test input form.  
Risk/study: verifies parser acceptance of mixed `<interface>` and `<hostdev>` teaming.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming-network.x86_64-latest.args`
Purpose: expected argv when teaming uses libvirt network backend + hostdev network.  
Key points: persistent side becomes TAP/vhost netdev; transient side becomes vfio-pci with failover pair ID.  
Risk/study: relies on network driver plumbing (`plug-hostdev-pci`).

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming-network.x86_64-latest.xml`
Purpose: normalized XML for network-based teaming.  
Key points: two `<interface type='network'>` entries with persistent/transient teaming roles.  
Risk/study: same-MAC usage across pair is intentional failover modeling.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming-network.xml`
Purpose: input fixture for network teaming path.  
Key points: compact source with named networks and teaming metadata.  
Risk/study: network name parsing (`a;b` style values) is a fragile edge.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming.x86_64-latest.args`
Purpose: expected argv for full virtio + hostdev interface failover pair setup.  
Key points: multiple `virtio-net-pci failover=true` and corresponding `vfio-pci failover_pair_id`.  
Risk/study: PCI slot pressure/ordering can break stable expectations.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming.x86_64-latest.xml`
Purpose: normalized XML for generic teaming fixture.  
Key points: persistent user-mode virtio interfaces + transient hostdev interfaces.  
Risk/study: tests cross-device linkage semantics, not just per-device syntax.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-teaming.xml`
Purpose: source teaming input fixture.  
Key points: minimal representation of persistent/transient pairing with aliases.  
Risk/study: good reference for studying failover XML schema shape.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-vhost.x86_64-latest.args`
Purpose: expected argv for virtio-net with vhost, queue count, and ioeventfd variants.  
Key points: `-netdev tap ... vhost=true`, device flags `mq`, `vectors`, `ioeventfd`.  
Risk/study: queue/vector math and fd list formatting are common regression points.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-vhost.x86_64-latest.xml`
Purpose: normalized XML for vhost configurations across three NICs.  
Key points: demonstrates `<driver name='vhost' queues='5' ioeventfd='on'>` permutations.  
Risk/study: mixed-case MAC normalization is visible across source vs normalized outputs.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio-vhost.xml`
Purpose: source fixture for vhost driver options.  
Key points: concise interface declarations with driver attrs only.  
Risk/study: ensures attribute-level options survive canonicalization.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio.x86_64-latest.args`
Purpose: baseline expected argv for a single virtio user-net interface.  
Key points: no advanced driver attrs; confirms default virtio-net-pci emission.  
Risk/study: baseline used to detect accidental feature-default changes.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio.x86_64-latest.xml`
Purpose: canonicalized baseline virtio network XML.  
Key points: adds standard controllers/audio/memballoon normalization.  
Risk/study: useful control sample for net-* feature deltas.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/net-virtio.xml`
Purpose: minimal baseline source fixture for virtio NIC.  
Key points: one user-mode virtio interface, simple machine topology.  
Risk/study: foundational fixture for many derivative tests.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/no-memory.x86_64-latest.err`
Purpose: negative expected error for missing memory definition.  
Key points: requires `<memory>` or NUMA-provided memory.  
Risk/study: guards domain-level sanity checks before deeper parsing.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/no-memory.xml`
Purpose: invalid input fixture lacking memory sizing.  
Key points: intentionally minimal domain to trigger hard error.  
Risk/study: documents required minimum domain fields.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/non-x86_64-timer-error.s390x-latest.err`
Purpose: expected arch-specific timer capability error.  
Key points: `tsc` timer unsupported on `s390x/s390-ccw-virtio`.  
Risk/study: architecture gating must remain strict.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/non-x86_64-timer-error.xml`
Purpose: invalid s390x fixture using x86-like `tsc` timer config.  
Key points: tests libvirt timer validation by virt type + arch + machine.  
Risk/study: good example of cross-arch feature mismatch detection.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/nonexistent-file.x86_64-latest.err`
Purpose: expected harness-level file-open failure message.  
Key points: verifies test infra propagates missing fixture errors cleanly.  
Risk/study: path macro (`ABS_SRCDIR`) assumptions are environment-sensitive.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/nosharepages.x86_64-latest.args`
Purpose: expected argv for memory dedup disable.  
Key points: maps `<nosharepages/>` to `-machine ... mem-merge=off`.  
Risk/study: host kernel/KSM semantics are outside test scope; mapping stability is in scope.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/nosharepages.x86_64-latest.xml`
Purpose: normalized XML for no-share-pages memory backing.  
Key points: explicit `<memoryBacking><nosharepages/></memoryBacking>`.  
Risk/study: validates memory-backing passthrough to machine option.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/nosharepages.xml`
Purpose: source fixture for nosharepages.  
Key points: minimal expression of KSM-disable intent.  
Risk/study: companion to args for XML→machine-flag mapping.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-memory-vcpu-cpuset.x86_64-latest.args`
Purpose: expected argv for numad auto memory placement with explicit vCPU cpuset.  
Key points: memory-backend has `host-nodes:[0,1,2,3],policy:"interleave"`; SMP topology derived from CPU config.  
Risk/study: cpuset+auto interactions can change with placement logic updates.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-memory-vcpu-cpuset.x86_64-latest.xml`
Purpose: normalized XML of above numad scenario.  
Key points: `<vcpu cpuset='0-1'>`, `<numatune memory mode='interleave' placement='auto'/>`.  
Risk/study: confirms canonical CPU model insertion plus NUMA policy preservation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-memory-vcpu-cpuset.xml`
Purpose: source fixture for auto-memory placement + explicit cpuset.  
Key points: tests how `placement='auto'` influences backend node selection.  
Risk/study: baseline for numad policy synthesis behavior.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-memory-vcpu-no-cpuset-and-placement.x86_64-latest.args`
Purpose: expected argv where vCPU placement becomes auto via numad context.  
Key points: interleave policy with auto-selected host nodes.  
Risk/study: implicit placement changes are easy to regress.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-memory-vcpu-no-cpuset-and-placement.x86_64-latest.xml`
Purpose: normalized XML showing `vcpu placement='auto'`.  
Key points: retains interleave+auto memory placement.  
Risk/study: tests default rewriting from source static vcpu.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-memory-vcpu-no-cpuset-and-placement.xml`
Purpose: source fixture with static vCPU + auto numatune memory.  
Key points: input designed to exercise placement auto-derivation rules.  
Risk/study: compare with latest.xml to see inferred field mutations.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-no-numatune.x86_64-latest.args`
Purpose: expected argv when auto vCPU exists without explicit numatune block in source.  
Key points: generated backend uses `policy:"bind"` with host nodes.  
Risk/study: implicit numatune defaults can surprise callers.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-no-numatune.x86_64-latest.xml`
Purpose: normalized XML adds `<numatune><memory mode='strict' placement='auto'/>`.  
Key points: explicitization of inferred policy.  
Risk/study: tests auto-inserted configuration correctness.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-no-numatune.xml`
Purpose: source fixture lacking numatune despite auto placement.  
Key points: forces libvirt to infer memory policy.  
Risk/study: good study case for policy defaults.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-static-numatune-no-nodeset.x86_64-latest.err`
Purpose: expected validation error for static placement without nodeset.  
Key points: static NUMA memory tuning requires explicit nodeset.  
Risk/study: strictness prevents ambiguous host binding.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-static-numatune-no-nodeset.xml`
Purpose: invalid source exercising missing nodeset under `placement='static'`.  
Key points: intentionally contradictory auto-vcpu + static-memory spec.  
Risk/study: confirms semantic cross-field validation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-static-numatune.x86_64-latest.args`
Purpose: expected argv for valid static nodeset with auto vCPU.  
Key points: backend `host-nodes:[0]`, policy interleave.  
Risk/study: node pinning mapping must stay exact.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-static-numatune.x86_64-latest.xml`
Purpose: normalized XML for above valid case.  
Key points: `<memory mode='interleave' nodeset='0'/>`.  
Risk/study: verifies nodeset survives normalization unchanged.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-auto-vcpu-static-numatune.xml`
Purpose: source fixture for explicit nodeset with auto vCPU.  
Key points: canonical positive counterpart to no-nodeset error test.  
Risk/study: pair with `.err` case to understand boundary.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-static-memory-auto-vcpu.x86_64-latest.args`
Purpose: expected argv for static vCPU cpuset + auto memory placement.  
Key points: interleave host-node spread in backend object.  
Risk/study: exercises independent knobs: static CPU vs auto memory.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-static-memory-auto-vcpu.x86_64-latest.xml`
Purpose: normalized XML for mixed static/auto placement.  
Key points: `vcpu cpuset='0-1'`, numatune placement auto.  
Risk/study: ensures mixed semantics are accepted.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-static-memory-auto-vcpu.xml`
Purpose: source fixture for same mixed mode scenario.  
Key points: validates translation without requiring explicit CPU model in input.  
Risk/study: useful for studying libvirt canonical augmentation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-static-vcpu-no-numatune.x86_64-latest.args`
Purpose: expected argv when neither auto vCPU nor numatune are active.  
Key points: backend has plain RAM without host-node policy extras.  
Risk/study: control case against numad-enabled variants.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-static-vcpu-no-numatune.x86_64-latest.xml`
Purpose: normalized XML for static vCPU/no-numatune.  
Key points: no `<numatune>` section present.  
Risk/study: baseline for differentiating implicit vs explicit policies.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad-static-vcpu-no-numatune.xml`
Purpose: source baseline of static placement without NUMA tuning.  
Key points: confirms parser does not auto-add numatune here.  
Risk/study: sanity reference for numad heuristics.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad.x86_64-latest.args`
Purpose: canonical numad auto-placement expected argv.  
Key points: interleave policy and host-node set in memory backend.  
Risk/study: broad regression anchor for numad defaults.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad.x86_64-latest.xml`
Purpose: normalized XML for base numad test.  
Key points: `vcpu placement='auto'` + `numatune placement='auto'`.  
Risk/study: defines expected normalized shape for numad-enabled domains.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numad.xml`
Purpose: source numad fixture.  
Key points: includes minor quote-style variation (`mode="interleave"`), useful parser tolerance check.  
Risk/study: validates XML attribute parsing robustness.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-auto-nodeset-invalid.x86_64-latest.args`
Purpose: expected argv for auto placement where source had invalid/ignored nodeset with auto mode.  
Key points: resulting backend uses auto host nodes, policy preferred.  
Risk/study: highlights normalization dropping conflicting manual nodeset under auto mode.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-auto-nodeset-invalid.x86_64-latest.xml`
Purpose: normalized XML after resolving auto placement semantics.  
Key points: nodeset absent in normalized memory element.  
Risk/study: compare with source to understand conflict resolution.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-auto-nodeset-invalid.xml`
Purpose: source fixture with `placement='auto'` plus explicit nodeset.  
Key points: tests compatibility handling of contradictory knobs.  
Risk/study: prevents silent invalid combinations producing unsafe binds.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-auto-prefer.x86_64-latest.args`
Purpose: expected argv for preferred auto NUMA policy with explicit guest NUMA cell.  
Key points: single `ram-node0` with `policy:"preferred"` and wide host node set.  
Risk/study: preferred mode has softer placement guarantees; mapping must remain correct.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-auto-prefer.x86_64-latest.xml`
Purpose: normalized XML for auto-prefer case.  
Key points: explicit `<numatune><memory mode='preferred' placement='auto'/>`.  
Risk/study: checks that placement auto is preserved through canonicalization.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-auto-prefer.xml`
Purpose: source fixture using preferred mode without explicit placement.  
Key points: libvirt infers/normalizes placement behavior.  
Risk/study: study source-vs-latest diff for default expansion.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-distances.x86_64-latest.args`
Purpose: expected argv for NUMA distance matrix emission.  
Key points: many `-numa dist,src=...,dst=...,val=...` plus per-node memdevs/cpus.  
Risk/study: matrix completeness/symmetry and large arg ordering are fragile.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-distances.x86_64-latest.xml`
Purpose: normalized XML with full symmetric `<distances>` expansion.  
Key points: includes self-distance entries (`value='10'`) auto-materialized.  
Risk/study: canonicalizer may add implied edges; tests that behavior.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-distances.xml`
Purpose: source fixture with sparse upper-triangle sibling distances.  
Key points: intentionally incomplete input to test auto-completion.  
Risk/study: critical for deterministic NUMA topology normalization.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-hmat-none.x86_64-latest.args`
Purpose: expected argv for HMAT with cache policy/associativity set to `none`.  
Key points: `-machine ... hmat=on`, `-numa hmat-lb`, `-numa hmat-cache ... associativity=none,policy=none`.  
Risk/study: HMAT syntax support is QEMU-version dependent.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-hmat-none.x86_64-latest.xml`
Purpose: normalized XML for HMAT-none case.  
Key points: `<cache associativity='none' policy='none'>` and `<interconnects>` latency/bandwidth entries.  
Risk/study: validates XML↔QEMU HMAT semantic mapping.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-hmat-none.xml`
Purpose: source HMAT-none fixture.  
Key points: same topology as latest; primarily regression lockfile.  
Risk/study: compare with non-`none` HMAT case for attribute translation differences.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-hmat.x86_64-latest.args`
Purpose: expected argv for HMAT with direct/write-back cache traits.  
Key points: `hmat-cache ... associativity=direct,policy=write-back`.  
Risk/study: spelling/normalization differences (`write-back` vs `writeback`) are important.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-hmat.x86_64-latest.xml`
Purpose: normalized XML of HMAT direct/writeback case.  
Key points: policy normalized to `writeback` in XML while argv emits `write-back`.  
Risk/study: this normalization boundary is a subtle compatibility detail.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-hmat.xml`
Purpose: source fixture for HMAT direct/writeback semantics.  
Key points: already near-normal form; reinforces stable serialization.  
Risk/study: used to catch regressions in HMAT cache/interconnect emission.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-invalid-mode.x86_64-latest.err`
Purpose: expected error for mixed restrictive/non-restrictive memnode modes.  
Key points: if memory mode is restrictive, memnode modes must also be restrictive.  
Risk/study: enforces cross-element mode consistency.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-invalid-mode.xml`
Purpose: invalid source with restrictive memory + strict memnode mix.  
Key points: exercises validation in multi-cell NUMA tune context.  
Risk/study: prevents inconsistent host policy application.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-no-memory.x86_64-latest.args`
Purpose: expected argv when memnode tuning exists without global memory element.  
Key points: per-cell memdev host policy applied only where memnode defined.  
Risk/study: implicit defaults for unspecified cells must remain stable.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-no-memory.x86_64-latest.xml`
Purpose: normalized XML for memnode-only tuning.  
Key points: `<memnode cellid='0' mode='preferred' nodeset='3'/>` with guest NUMA cells.  
Risk/study: validates legal omission of `<memory>` tuning block.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-no-memory.xml`
Purpose: source fixture for memnode-only policy.  
Key points: confirms parser accepts memnode with guest NUMA present.  
Risk/study: pair with memnode-nocpu error case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-nocpu.x86_64-latest.err`
Purpose: expected error when memnode used without guest NUMA cells.  
Key points: memnode requires CPU NUMA topology context.  
Risk/study: protects against meaningless per-cell bindings.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-nocpu.xml`
Purpose: invalid fixture lacking `<cpu><numa>...`.  
Key points: includes both memory+memnode to test specific semantic failure.  
Risk/study: catches config that would otherwise fail late.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-restrictive-mode-err-mixed.x86_64-latest.err`
Purpose: expected error for restrictive memnode under non-restrictive memory mode.  
Key points: inverse consistency check of restrictive requirements.  
Risk/study: mode coupling rules must be symmetric.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-restrictive-mode-err-mixed.xml`
Purpose: invalid mixed-mode source for restrictive memnode.  
Key points: memory mode interleave conflicts with restrictive memnode entry.  
Risk/study: validates strict policy compatibility enforcement.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-restrictive-mode.x86_64-latest.args`
Purpose: expected argv for all-restrictive valid memnode policy.  
Key points: produces plain memdevs without host-node attrs in this restrictive mode path.  
Risk/study: restrictive semantics may bypass per-node host policy emission.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-restrictive-mode.x86_64-latest.xml`
Purpose: normalized XML for valid restrictive memnode setup.  
Key points: global restrictive memory + restrictive memnodes on selected cells.  
Risk/study: acts as positive counterpart to mixed-mode error fixtures.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-restrictive-mode.xml`
Purpose: source fixture for valid restrictive mode.  
Key points: near-identical to latest; regression lock for parser/serializer stability.  
Risk/study: useful reference for accepted restrictive syntax.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-unavailable-restrictive.x86_64-latest.err`
Purpose: expected runtime validation error for nonexistent host NUMA node in restrictive mode.  
Key points: explicit unavailable node (`999`) detection.  
Risk/study: host-capability probing impacts this test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-unavailable-restrictive.x86_64-latest.xml`
Purpose: normalized XML for invalid restrictive nodeset.  
Key points: keeps mode restrictive and nodeset 999 to trigger check.  
Risk/study: environment-dependent host NUMA inventory is abstracted by test harness assumptions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-unavailable-restrictive.xml`
Purpose: source fixture for unavailable restrictive nodeset.  
Key points: minimal hardware config to isolate NUMA error.  
Risk/study: simplifies fault localization to numatune validation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-unavailable-strict.x86_64-latest.err`
Purpose: expected error for nonexistent host node in strict mode.  
Key points: same unavailable-node guard applies beyond restrictive mode.  
Risk/study: consistency across modes is under test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-unavailable-strict.x86_64-latest.xml`
Purpose: normalized XML for strict/unavailable nodeset scenario.  
Key points: `memory mode='strict' nodeset='999'`.  
Risk/study: compares behavior parity with restrictive variant.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode-unavailable-strict.xml`
Purpose: source strict invalid nodeset fixture.  
Key points: compact setup isolates node-availability checks.  
Risk/study: complements restrictive unavailable test pair.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode.x86_64-latest.args`
Purpose: expected argv for mixed memnode policies (preferred/strict) with strict global policy.  
Key points: per-node memory-backend host policies differ by cell (`preferred` vs `bind`).  
Risk/study: conversion from libvirt nodeset expressions must be exact.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode.x86_64-latest.xml`
Purpose: normalized XML for positive memnode tuning case.  
Key points: global strict memory and two explicit memnode overrides.  
Risk/study: key integration test for per-cell tuning to backend objects.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnode.xml`
Purpose: source memnode fixture with non-canonical nodeset expression (`0-2,^1`).  
Key points: tests parser simplification to normalized `0,2`.  
Risk/study: expression normalization correctness is important.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnodes-problematic.x86_64-latest.err`
Purpose: expected error for per-node binding with automatic NUMA placement.  
Key points: memnode binding incompatible with `placement='auto'`.  
Risk/study: prevents conflicting placement authorities.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memnodes-problematic.xml`
Purpose: invalid source for auto placement + memnode strict binding.  
Key points: intentionally combines conflicting policies.  
Risk/study: documents unsupported config matrix.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memory-invalid-nodeset.x86_64-latest.err`
Purpose: expected error for self-canceling nodeset syntax (`0,^0`).  
Key points: validates node mask parser and non-empty effective set requirement.  
Risk/study: nodeset parser regressions are high-impact.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-memory-invalid-nodeset.xml`
Purpose: invalid source fixture for malformed/empty-effective nodeset.  
Key points: strict mode used to force immediate validation.  
Risk/study: easy repro for nodeset parsing edge cases.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-no-vcpu.x86_64-latest.args`
Purpose: expected argv where some guest NUMA nodes have memory but no CPUs.  
Key points: `-numa node` entries for node IDs 3-5 omit cpus assignments.  
Risk/study: verifies legal memory-only NUMA nodes serialization.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-no-vcpu.x86_64-latest.xml`
Purpose: normalized XML of no-vCPU NUMA-cell case.  
Key points: guest NUMA includes cells without `cpus=`.  
Risk/study: captures topology edge that may break scheduler assumptions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-no-vcpu.xml`
Purpose: source fixture for memory-only NUMA cells.  
Key points: already explicit and near normalized form.  
Risk/study: regression guard for sparse CPU assignment support.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-static-nodeset-exceed-hostnode.x86_64-latest.err`
Purpose: expected error when nodeset exceeds available host nodes.  
Key points: detects unavailable node in memnode strict mapping.  
Risk/study: depends on mocked/assumed host topology in test environment.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-static-nodeset-exceed-hostnode.x86_64-latest.xml`
Purpose: normalized XML for above invalid oversized nodeset case.  
Key points: memnode0 `nodeset='0-8'` is out-of-range trigger.  
Risk/study: validates bound checking before argv generation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-static-nodeset-exceed-hostnode.xml`
Purpose: source invalid fixture with excessive nodeset range.  
Key points: includes two guest NUMA cells and per-cell strict memnode.  
Risk/study: checks availability validation in per-node mode.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-system-memory.x86_64-latest.args`
Purpose: expected argv for system memory bind to node 0.  
Key points: global backend `host-nodes:[0],policy:"bind"`; no guest NUMA cells.  
Risk/study: demonstrates domain-wide policy application path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-system-memory.x86_64-latest.xml`
Purpose: normalized XML for strict system-memory nodeset binding.  
Key points: `<numatune><memory mode='strict' nodeset='0'/>`.  
Risk/study: baseline for non-memnode numatune behavior.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numatune-system-memory.xml`
Purpose: source fixture for strict global memory binding.  
Key points: minimal enough to isolate memory mode translation.  
Risk/study: good control against per-cell memnode tests.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numavcpus-topology-mismatch.x86_64-latest.args`
Purpose: expected argv after reconciling inconsistent source NUMA CPU mapping.  
Key points: generated `-numa node` CPU sets differ from source, reflecting normalization/repair.  
Risk/study: topology reconciliation logic is subtle and regression-prone.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numavcpus-topology-mismatch.x86_64-latest.xml`
Purpose: normalized XML with corrected full CPU coverage across NUMA cells.  
Key points: cell0 expanded to `0-1,5,7-11`.  
Risk/study: shows libvirt may adjust malformed/incomplete NUMA CPU lists.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/numavcpus-topology-mismatch.xml`
Purpose: source fixture with mismatched/incomplete NUMA CPU assignment.  
Key points: deliberately sparse cell0 CPU set (`0`) to trigger normalization logic.  
Risk/study: key for understanding correction behavior vs hard-fail policy.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-dimm-discard.x86_64-latest.args`
Purpose: expected argv for DIMM memory devices with per-device discard and hugepage backing.  
Key points: `memory-backend-file` objects include `discard-data` true/false, nodemask, pagesize, prealloc-context thread affinity.  
Risk/study: memory hotplug + backend flags + hugepages is high-complexity integration.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-dimm-discard.x86_64-latest.xml`
Purpose: normalized XML for DIMM discard behavior.  
Key points: `<memory model='dimm' discard='no/yes'>`, source nodemask/pagesize, private access.  
Risk/study: size rounding (`524287 KiB`) and discard semantics are subtle.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-dimm-discard.xml`
Purpose: source fixture matching normalized DIMM discard case.  
Key points: regression anchor for memory device serialization fidelity.  
Risk/study: compare with argv to study backend-object generation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-discard-hugepages.x86_64-latest.args`
Purpose: expected argv for hugepage-backed guest NUMA cells with per-cell discard override.  
Key points: two `memory-backend-file` nodes, one `discard-data=false`, one true.  
Risk/study: cell-level discard combined with global hugepages can be backend-sensitive.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-discard-hugepages.x86_64-latest.xml`
Purpose: normalized XML for hugepages + per-cell discard attributes.  
Key points: `<memoryBacking><hugepages/></memoryBacking>` and cell `discard='yes/no'`.  
Risk/study: validates per-cell override precedence.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-discard-hugepages.xml`
Purpose: source fixture for hugepage discard behavior.  
Key points: same model as normalized output; stable lock case.  
Risk/study: useful for checking memory-backend-file flag generation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-discard.x86_64-latest.args`
Purpose: expected argv for global discard memory backing with guest NUMA cells.  
Key points: plain RAM backends emitted per cell; discard semantics primarily expressed in XML-level policy.  
Risk/study: mapping of global discard + per-cell exception must stay deterministic.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-discard.x86_64-latest.xml`
Purpose: normalized XML with `<memoryBacking><discard/></memoryBacking>`.  
Key points: one NUMA cell explicitly `discard='no'` to override global default.  
Risk/study: tests override precedence and serialization.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pages-discard.xml`
Purpose: source fixture for global discard behavior.  
Key points: canonical with per-cell override retained.  
Risk/study: counterpart to hugepages and DIMM discard cases.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-double.x86_64-latest.args`
Purpose: expected argv for two panic devices (hyperv + isa).  
Key points: CPU flag includes `hv-crash`; explicit `pvpanic ioport=0x505` emitted.  
Risk/study: multi-panic device ordering and model-specific flags can regress.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-double.x86_64-latest.xml`
Purpose: normalized XML showing dual panic definitions.  
Key points: `<panic model='hyperv'/>` and `<panic model='isa'>...`.  
Risk/study: arch/model compatibility constraints are implicit.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-double.xml`
Purpose: source fixture for multiple panic devices.  
Key points: validates parser supports more than one `<panic>` entry.  
Risk/study: uncommon config; good edge-coverage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-no-address.x86_64-latest.args`
Purpose: expected argv when panic ISA address is omitted.  
Key points: emits default `-device pvpanic` without explicit ioport.  
Risk/study: default-address behavior must remain stable across QEMU versions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-no-address.x86_64-latest.xml`
Purpose: normalized XML resolving panic model without explicit address.  
Key points: keeps `<panic model='isa'/>` and no iobase in XML.  
Risk/study: confirms default inference path rather than forced address injection.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-no-address.xml`
Purpose: source fixture for panic device with implicit address.  
Key points: minimal panic declaration under standard x86 machine.  
Risk/study: defaulting logic can drift if machine defaults change.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-pseries.ppc64-latest.args`
Purpose: expected argv for pseries panic support.  
Key points: arch-specific machine/cpu and no explicit pvpanic device arg in this output shape.  
Risk/study: non-x86 panic handling is architecture-specific and brittle.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-pseries.ppc64-latest.xml`
Purpose: normalized ppc64 XML with `<panic model='pseries'/>`.  
Key points: includes spapr serial console/addressing and pci host bridge model detail.  
Risk/study: validates pseries-specific device model wiring.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic-pseries.xml`
Purpose: source pseries panic fixture.  
Key points: simpler controller/serial definitions normalized in latest.xml.  
Risk/study: good example of architecture-specific canonical expansion.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic.x86_64-latest.args`
Purpose: expected argv for standard x86 ISA panic device with fixed ioport.  
Key points: `-device pvpanic,ioport=1285` (0x505).  
Risk/study: ioport conversion formatting must stay consistent.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic.x86_64-latest.xml`
Purpose: normalized XML for single panic device.  
Key points: explicit `<address type='isa' iobase='0x505'/>`.  
Risk/study: baseline positive panic mapping test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/panic.xml`
Purpose: source panic fixture with implicit model (normalized to ISA).  
Key points: `<panic>` element contains ISA address but no model attr.  
Risk/study: model defaulting behavior is under test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-parport-chardev.x86_64-latest.args`
Purpose: expected argv for parallel port backed by host parport device.  
Key points: `-chardev parallel,path=/dev/parport0` + `isa-parallel`.  
Risk/study: host device path dependence is external, mapping is internal test target.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-parport-chardev.x86_64-latest.xml`
Purpose: normalized XML for `parallel type='dev'`.  
Key points: source path and target port mapped into chardev/device pair.  
Risk/study: validates legacy parallel backend handling.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-parport-chardev.xml`
Purpose: source fixture for device-backed parallel port.  
Key points: concise `<parallel type='dev'>` declaration.  
Risk/study: baseline for parallel backend permutations.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-tcp-chardev.x86_64-latest.args`
Purpose: expected argv for TCP-backed parallel port.  
Key points: socket chardev with `host=127.0.0.1,port=9999,server=on`.  
Risk/study: bind/connect mode translation correctness matters.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-tcp-chardev.x86_64-latest.xml`
Purpose: normalized XML for `parallel type='tcp'`.  
Key points: `<source mode='bind' ...>` + `<protocol type='raw'/>`.  
Risk/study: protocol defaults vs explicit raw can drift.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-tcp-chardev.xml`
Purpose: source fixture for TCP parallel endpoint.  
Key points: explicit bind host/service and raw protocol.  
Risk/study: complements unix/dev variants for backend matrix coverage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-unix-chardev.x86_64-latest.args`
Purpose: expected argv for two UNIX-socket parallel ports (bind and connect).  
Key points: first uses provided FD, second uses socket path; both become `isa-parallel`.  
Risk/study: FD-backed sockets are harness-sensitive.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-unix-chardev.x86_64-latest.xml`
Purpose: normalized XML for UNIX parallel ports.  
Key points: port0 bind `/tmp/parport0.socket`, port1 connect `/tmp/parport1.socket`.  
Risk/study: mode translation and multi-port ordering are key checks.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/parallel-unix-chardev.xml`
Purpose: source UNIX parallel fixture with explicit raw protocol.  
Key points: two ports model both socket modes.  
Risk/study: canonicalization may drop redundant protocol attrs in output forms.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pc-i440fx-acpi-root-hotplug-disable.x86_64-latest.args`
Purpose: expected argv for i440fx root PCI ACPI hotplug disabled.  
Key points: maps to `-global PIIX4_PM.acpi-root-pci-hotplug=off`.  
Risk/study: machine-model-specific global property naming is fragile.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pc-i440fx-acpi-root-hotplug-disable.x86_64-latest.xml`
Purpose: normalized XML with `<controller type='pci' ...><target hotplug='off'/>`.  
Key points: tests controller target hotplug attribute translation.  
Risk/study: i440fx-only semantics; not portable to q35.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pc-i440fx-acpi-root-hotplug-disable.xml`
Purpose: source fixture for root hotplug disable.  
Key points: same core signal as latest.xml.  
Risk/study: regression guard for XML→global option mapping.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pc-i440fx-acpi-root-hotplug-enable.x86_64-latest.args`
Purpose: expected argv for explicit enable of i440fx root ACPI hotplug.  
Key points: `-global ...=on`.  
Risk/study: ensures explicit enable survives defaults.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pc-i440fx-acpi-root-hotplug-enable.x86_64-latest.xml`
Purpose: normalized XML with root PCI `hotplug='on'`.  
Key points: positive counterpart to disable fixture.  
Risk/study: catches inversion/serialization bugs.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pc-i440fx-acpi-root-hotplug-enable.xml`
Purpose: source fixture for root hotplug enable.  
Key points: mirrors normalized expected behavior.  
Risk/study: paired on/off tests define full toggle contract.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autoadd-addr.x86_64-latest.args`
Purpose: expected argv for auto-added PCI bridges from inferred address space needs.  
Key points: emits bridges `pci.1..pci.7`, then devices placed onto bridge bus (`balloon` on `pci.7`).  
Risk/study: bus exhaustion/placement heuristics are complex and order-sensitive.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autoadd-addr.x86_64-latest.xml`
Purpose: normalized XML with fully materialized bridge chain and explicit addresses.  
Key points: added `<controller type='pci' index='1..7' model='pci-bridge'>`.  
Risk/study: canonical output used to lock allocator determinism.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autoadd-addr.xml`
Purpose: sparse source fixture relying on auto bridge insertion.  
Key points: includes device requiring bus 0x07 slot 0x06 balloon placement.  
Risk/study: great study case for allocator backfilling logic.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autoadd-idx.x86_64-latest.args`
Purpose: expected argv for auto-adding intermediate bridge indexes up to requested index 8.  
Key points: fills `pci.1..pci.8`; balloon lands on `pci.4`.  
Risk/study: index-gap filling semantics must stay deterministic.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autoadd-idx.x86_64-latest.xml`
Purpose: normalized XML showing contiguous bridge expansion to index 8.  
Key points: explicit chassis numbers and addresses for each bridge.  
Risk/study: bridge index/chassis mapping can drift if allocator changes.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autoadd-idx.xml`
Purpose: sparse source requesting only controller index 8.  
Key points: tests automatic insertion of missing lower indexes.  
Risk/study: key compatibility behavior for legacy XML relying on auto-fill.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autofill-addr.x86_64-latest.args`
Purpose: expected argv for devices with unspecified PCI address fields auto-filled.  
Key points: chosen placements: USB 0x1.2, video 0x2, virtio disk 0x3, balloon 0x4.  
Risk/study: allocator ordering changes can break fixture.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autofill-addr.x86_64-latest.xml`
Purpose: normalized XML with concrete autofilled PCI addresses.  
Key points: source `address type='pci'` placeholders resolved to deterministic slots.  
Risk/study: crucial for stable machine layouts across restarts.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-autofill-addr.xml`
Purpose: source fixture using empty PCI address placeholders.  
Key points: exercises allocator from near-unconstrained initial state.  
Risk/study: regression sentinel for default slot assignment policy.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-duplicate-index.x86_64-latest.err`
Purpose: expected XML validation error for duplicated PCI controller index.  
Key points: unique `controller[@type='pci']/@index` required.  
Risk/study: prevents ambiguous bus graph creation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-duplicate-index.xml`
Purpose: invalid source with two `pci` controllers at index 1.  
Key points: minimal reproducer for duplicate-index guard.  
Risk/study: schema-level uniqueness checks are critical upfront.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-many-disks.x86_64-latest.args`
Purpose: stress fixture for PCI addressing and bridge fanout with very large virtio-disk count.  
Key points: auto-added bridges (`pci.1..pci.3`) and hundreds of `virtio-blk-pci` devices distributed across buses/slots.  
Risk/study: high-risk area for allocator overflow, slot wrap rules, deterministic ordering, and command-line size handling.

