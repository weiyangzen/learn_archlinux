# Research: sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-basic-pluggable-hotplug.json

Source group: `group-029790-f4b9938b8705`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SkylakeClient-legacy.json`
- **Purpose:** Legacy fixture for guest CPU introspection using `qom-list` + many `qom-get` calls (no `qom-list-get` batching).
- **Important symbols/config:** QOM path `/machine/unattached/device[0]`; x86 feature booleans; metadata fields (`family`, `model`, `stepping`, `vendor`, `model-id`); mitigation flags (`spec-ctrl`, `ibrs`, etc.); final `unavailable-features` list.
- **Dependencies/integration role:** Used by libvirt qemu-monitor JSON tests to validate fallback code paths for older QEMU monitor capabilities.
- **Risks/study notes:** Very order-sensitive and high-churn as CPU properties evolve; includes both dashed and underscored feature names, so parser alias handling is critical.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SkylakeClient.json`
- **Purpose:** Modern fixture using `qom-list-get` to fetch all properties in one request for Skylake guest CPU.
- **Important symbols/config:** `type=Skylake-Client-v4-x86_64-cpu`, vendor/model fields, Hyper-V/KVM flags, `feature-words` and `filtered-features` bitmaps, topology IDs.
- **Dependencies/integration role:** Exercises the preferred batched monitor API and feeds expected guest CPU capability reporting in libvirt.
- **Risks/study notes:** Encodes exact numeric masks and defaults (e.g., `ucode-rev`, CPUID words); parser must preserve types and missing-value entries (like `crash-information`).

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-aarch64-clusters-cpus.json`
- **Purpose:** AArch64 online CPU list fixture with cluster-aware topology.
- **Important symbols/config:** `props` include `socket-id`, `cluster-id`, `core-id`, `thread-id`; 7 currently present CPUs with QOM paths.
- **Dependencies/integration role:** Represents `query-cpus-fast`-like runtime set for mapping active vCPUs.
- **Risks/study notes:** Missing one expected topology slot (later appears as hotpluggable/offline), so merge logic must not assume contiguous online set.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-aarch64-clusters-hotplug.json`
- **Purpose:** AArch64 hotpluggable CPU slots for clustered topology.
- **Important symbols/config:** 16 slots (`2 sockets x 2 clusters x 2 cores x 2 threads`), `vcpus-count=1`, `type=host-arm-cpu`; QOM path present only for plugged CPUs.
- **Dependencies/integration role:** Companion to `...-cpus.json` for synthesizing online/offline/hotpluggable state.
- **Risks/study notes:** Ordering is descending/non-topological; consumers must key by topology, not list order.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-aarch64-clusters.data`
- **Purpose:** Expected merged libvirt vCPU inventory for AArch64 clusters scenario.
- **Important symbols/config:** `libvirt-id`, `online`, `hotpluggable`, `enable-id`, `query-cpus-id`, per-vCPU topology with `cluster_id`.
- **Dependencies/integration role:** Golden output verifying merge of live CPUs + hotplug candidates into libvirt’s internal model.
- **Risks/study notes:** Correct ID mapping across `enable-id` and `query-cpus-id` is a common regression point.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-basic-cpus.json`
- **Purpose:** Baseline ppc64 CPU thread listing for one active core (8 SMT threads).
- **Important symbols/config:** `arch=ppc`, `cpu-index 0..7`, QOM thread paths under `/machine/unattached/device[1]/thread[*]`.
- **Dependencies/integration role:** Online CPU source used with hotplug core list.
- **Risks/study notes:** PPC represents cores as multi-vCPU units; thread granularity must be reassembled by core-id.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-basic-hotplug.json`
- **Purpose:** ppc64 hotpluggable cores in baseline state.
- **Important symbols/config:** Core objects (`type=host-spapr-cpu-core`) with `vcpus-count=8`; only core-id 0 has `qom-path` (plugged).
- **Dependencies/integration role:** Used to infer offline pluggable cores 8 and 16.
- **Risks/study notes:** Hotplug units are cores, not threads; code must fan out to 8 vCPU entries per slot.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-basic.data`
- **Purpose:** Expected merged ppc64 baseline vCPU table (24 logical vCPUs across 3 cores).
- **Important symbols/config:** Core 0 online (IDs 0–7), cores 8/16 offline+hotpluggable (IDs 8–23).
- **Dependencies/integration role:** Golden mapping for PPC core-based hotplug expansion.
- **Risks/study notes:** Non-root threads omit repeated topology/type fields; formatter/parser consistency is tested implicitly.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-1-cpus.json`
- **Purpose:** PPC scenario after one extra core is hotplugged.
- **Important symbols/config:** Added `core-id=8` threads under `/machine/peripheral/vcpu0/thread[*]`.
- **Dependencies/integration role:** Verifies dynamic path changes and additional online vCPUs after hotplug.
- **Risks/study notes:** Peripheral alias path (`vcpu0`) must map back to stable libvirt IDs.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-1-hotplug.json`
- **Purpose:** Hotplug slot state corresponding to first PPC hotplug step.
- **Important symbols/config:** Core 8 now has `qom-path=/machine/peripheral/vcpu0`; core 16 still offline.
- **Dependencies/integration role:** Confirms one newly populated slot while preserving remaining capacity.
- **Risks/study notes:** Slot order is not activation order; rely on `core-id`.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-1.data`
- **Purpose:** Expected merged table after first PPC hotplug.
- **Important symbols/config:** IDs 8–15 online/hotpluggable with alias `vcpu0`; IDs 16–23 still offline.
- **Dependencies/integration role:** Tests incremental growth and alias/qom-path propagation.
- **Risks/study notes:** `enable-id` sequencing must remain monotonic across hotplug events.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-2-cpus.json`
- **Purpose:** PPC scenario after second core hotplug.
- **Important symbols/config:** Added `core-id=16` threads under `/machine/peripheral/vcpu1/thread[*]`.
- **Dependencies/integration role:** Full 24-vCPU online state used to test saturation behavior.
- **Risks/study notes:** Two peripheral aliases (`vcpu0`, `vcpu1`) require stable deterministic mapping.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-2-hotplug.json`
- **Purpose:** Hotplug slots when all three PPC cores are present.
- **Important symbols/config:** All core entries include `qom-path` (0, 8, 16).
- **Dependencies/integration role:** Confirms no remaining offline slots.
- **Risks/study notes:** Parser must handle “fully populated” hotplug list without creating extra offline placeholders.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-2.data`
- **Purpose:** Expected fully online ppc64 vCPU table (24/24).
- **Important symbols/config:** All entries online+hotpluggable, aliases for peripheral cores.
- **Dependencies/integration role:** Golden for steady-state after two hotplug operations.
- **Risks/study notes:** Any mismatch in `query-cpus-id` to libvirt-id reveals merge/index regressions.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-4-cpus.json`
- **Purpose:** PPC permutation case with both extra cores online but swapped peripheral alias/core-id pairing.
- **Important symbols/config:** `vcpu1` hosts `core-id=8`, `vcpu0` hosts `core-id=16`.
- **Dependencies/integration role:** Validates topology-based, not alias-based, identity.
- **Risks/study notes:** Strong regression trap if code assumes alias ordering (`vcpu0` <-> lower core-id).

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-4-hotplug.json`
- **Purpose:** Hotplug view matching the swapped-alias PPC permutation.
- **Important symbols/config:** `core-id 16 -> /machine/peripheral/vcpu1`, `core-id 8 -> /machine/peripheral/vcpu0`.
- **Dependencies/integration role:** Cross-check for alias/core mapping logic.
- **Risks/study notes:** Ensures consistent handling when QEMU object numbering differs from logical core numbering.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-hotplug-4.data`
- **Purpose:** Expected merged output for swapped-alias permutation.
- **Important symbols/config:** libvirt IDs 8–15 map to core 8 but threads sourced from `vcpu0`; IDs 16–23 map to core 16 from `vcpu1`.
- **Dependencies/integration role:** Golden assertion for deterministic libvirt-id assignment by topology keys.
- **Risks/study notes:** Subtle but critical fixture for preventing alias-based misassociation.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-no-threads-cpus.json`
- **Purpose:** PPC scenario with `vcpus-count=1` style cores (no SMT threads).
- **Important symbols/config:** Eight online CPUs, core-ids spaced by 8 (0..56), each `/thread[0]`.
- **Dependencies/integration role:** Tests no-SMT topology interpretation.
- **Risks/study notes:** Core-id spacing is non-contiguous; code must not normalize to sequential core numbers.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-no-threads-hotplug.json`
- **Purpose:** Hotpluggable list for no-SMT PPC case.
- **Important symbols/config:** 16 total core slots with `vcpus-count=1`; first 8 have QOM paths (online), remaining are offline candidates.
- **Dependencies/integration role:** Drives offline slot expansion for single-thread cores.
- **Risks/study notes:** Reverse ordering in JSON list can break naive “append” logic.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-ppc64-no-threads.data`
- **Purpose:** Expected merged table for no-SMT PPC.
- **Important symbols/config:** IDs 0–7 online; 8–15 offline/hotpluggable; each vCPU carries full core topology.
- **Dependencies/integration role:** Golden for single-thread core handling.
- **Risks/study notes:** Verifies `enable-id` assignment for every online CPU (unlike multi-thread core summaries).

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-s390-cpus.json`
- **Purpose:** s390 CPU list with explicit run state.
- **Important symbols/config:** `cpu-state` values (`operating`, `stopped`), `core-id`, QOM paths for two CPUs.
- **Dependencies/integration role:** Tests architecture-specific mapping of halted/stopped vCPU state.
- **Risks/study notes:** `cpu-state` semantics differ from x86/ppc `current`; merge code must branch by arch/field availability.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-s390-hotplug.json`
- **Purpose:** s390 hotpluggable slots corresponding to the two CPUs.
- **Important symbols/config:** Both slots have `qom-path`, `vcpus-count=1`, `type=host-s390x-cpu`.
- **Dependencies/integration role:** Combined with `cpu-state` to mark halted vs online.
- **Risks/study notes:** Presence in hotplug list does not imply running state.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-s390.data`
- **Purpose:** Expected s390 merged output.
- **Important symbols/config:** vCPU1 has `halted` marker despite `online=yes`; both non-hotpluggable in this setup.
- **Dependencies/integration role:** Golden for translating `cpu-state=stopped` into libvirt halted status.
- **Risks/study notes:** Distinguishes “online but halted” from “offline” hotplug semantics.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-basic-pluggable-cpus.json`
- **Purpose:** Basic x86 pluggable topology with partial population.
- **Important symbols/config:** 5 online CPUs across sockets/cores/threads; gaps in QOM device indices.
- **Dependencies/integration role:** Input for mapping existing vCPUs before filling remaining hotpluggable slots.
- **Risks/study notes:** `current` flag only marks VCPU0, not all online CPUs; should not be used as online indicator.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-basic-pluggable-hotplug.json`
- **Purpose:** x86 hotpluggable slot catalog for 8-slot topology.
- **Important symbols/config:** 3 slots without `qom-path` (offline), 5 with path (online), `type=qemu64-x86_64-cpu`.
- **Dependencies/integration role:** Determines hotpluggability and missing CPUs in final table.
- **Risks/study notes:** Slot ordering starts from highest socket/core/thread; must sort by topology for stable IDs.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-basic-pluggable.data`
- **Purpose:** Expected merged x86 basic pluggable view.
- **Important symbols/config:** IDs 0–4 online/non-hotpluggable; IDs 5–7 offline/hotpluggable with topology only.
- **Dependencies/integration role:** Golden for x86 topology merge and online/offline attribution.
- **Risks/study notes:** `query-cpus-id` ordering differs from intuitive topology ordering; mapping must remain deterministic.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-dies-cpus.json`
- **Purpose:** x86 CPU list including `die-id`.
- **Important symbols/config:** 7 online CPUs over socket 0, dies 0/1, with one slot missing (die1/core1/thread1).
- **Dependencies/integration role:** Tests die-aware topology parsing from runtime CPU list.
- **Risks/study notes:** Die dimension adds another key; collisions occur if code still keys only socket/core/thread.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-dies-hotplug.json`
- **Purpose:** Hotpluggable slot matrix with socket+die+core+thread.
- **Important symbols/config:** 16 slots total; online subset has `qom-path`; includes future socket 1 slots.
- **Dependencies/integration role:** Companion for building full die-aware vCPU inventory.
- **Risks/study notes:** Multi-dimensional topology magnifies ordering bugs; identity must be tuple-based.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-dies.data`
- **Purpose:** Expected merged die-aware x86 vCPU table.
- **Important symbols/config:** IDs 0–6 online, 7 offline (same socket/die set), 8–15 offline socket 1.
- **Dependencies/integration role:** Golden for die support and hotplug candidate generation.
- **Risks/study notes:** Confirms explicit `die` output formatting in libvirt’s textual result layer.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-full-cpus.json`
- **Purpose:** Fully populated x86 multi-socket CPU list (11 sockets, 1 vCPU each).
- **Important symbols/config:** QOM root CPU at `/machine/unattached/device[0]`, others under `/machine/peripheral/vcpuN`.
- **Dependencies/integration role:** Tests handling of many already-hotplugged CPUs and alias-based peripheral paths.
- **Risks/study notes:** Large socket indices stress numeric sorting and alias parsing.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-full-hotplug.json`
- **Purpose:** Matching hotplug list for fully populated x86 case.
- **Important symbols/config:** Every slot has `qom-path` and `type=Broadwell-x86_64-cpu`.
- **Dependencies/integration role:** Confirms no offline slots remain while preserving hotpluggable metadata.
- **Risks/study notes:** Reverse socket ordering in list; should not alter final libvirt-id sequencing.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-full.data`
- **Purpose:** Expected fully-online x86 inventory.
- **Important symbols/config:** IDs 0–10 all online+hotpluggable, each with alias `vcpuN` (except base CPU0).
- **Dependencies/integration role:** Golden for dense hotplug-enabled x86 deployments.
- **Risks/study notes:** Confirms that “hotpluggable=yes” can coexist with already-online state.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-node-full-cpus.json`
- **Purpose:** x86 runtime CPU list with NUMA `node-id` in props.
- **Important symbols/config:** Two online CPUs, same socket/core but different thread and node assignment.
- **Dependencies/integration role:** Exercises node-aware topology merge.
- **Risks/study notes:** Node dimension may vary per thread; code must preserve per-vCPU node mapping.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-node-full-hotplug.json`
- **Purpose:** Hotpluggable matrix including `node-id`.
- **Important symbols/config:** 8 slots across 2 sockets/2 cores/2 threads with alternating node IDs.
- **Dependencies/integration role:** Source for creating offline node-aware slots.
- **Risks/study notes:** If node defaults are inferred instead of read, topology can silently drift.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/qemumonitorjson-cpuinfo-x86-node-full.data`
- **Purpose:** Expected merged x86 node-aware vCPU state.
- **Important symbols/config:** IDs 0–1 online; 2–7 offline/hotpluggable with node annotations.
- **Dependencies/integration role:** Golden for NUMA node propagation to libvirt vCPU model.
- **Risks/study notes:** Validates textual output includes `node='...'` in topology lines.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/query-jobs-create.json`
- **Purpose:** QMP `query-jobs` fixture with completed `create` jobs, one failed and one successful.
- **Important symbols/config:** `status=concluded`, `type=create`, `id` fields, and optional `error` string.
- **Dependencies/integration role:** Input for job-status parsing and error extraction logic.
- **Risks/study notes:** Both jobs have progress fields; consumers should not equate `concluded` with success without checking `error`.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/query-jobs-create.result`
- **Purpose:** Expected normalized result text for `query-jobs-create.json`.
- **Important symbols/config:** Two `[job]` blocks; failed job keeps message, successful job uses `error=<null>`.
- **Dependencies/integration role:** Golden formatting/output for test assertions.
- **Risks/study notes:** Distinguishes absent error from empty string; normalization must be exact.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/query-jobs-empty.json`
- **Purpose:** Minimal fixture for no active/completed jobs.
- **Important symbols/config:** `{"return": []}` only.
- **Dependencies/integration role:** Exercises empty-list handling in parser and formatter.
- **Risks/study notes:** Must yield no records, not placeholder objects.

### `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/query-jobs-empty.result`
- **Purpose:** Expected output for empty jobs query.
- **Important symbols/config:** Intentionally empty file.
- **Dependencies/integration role:** Assertion target proving formatter emits nothing for empty input.
- **Risks/study notes:** Whitespace/newline handling can cause fragile test diffs.

