# Research: sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-socket-attr-listen-socket-mismatch.xml

Source group: `group-029723-f7b5fa6c5b99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune-cdp.xml`
- **Purpose:** Positive fixture for `cputune/cachetune` with Code/Data Prioritization split (`type='code'` vs `type='data'`).
- **Important symbols/config:** Three `<cachetune>` blocks on vCPU subsets; mixed units (`KiB`, `MiB`); per-vCPU `<monitor level='3'>`.
- **Dependencies/integration role:** Exercises libvirt domain XML parser/formatter for CAT/CDP and resctrl-style monitoring semantics.
- **Risks/study notes:** Unit normalization and overlapping cache IDs across different vCPU groups are key parser edge cases.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune-colliding-allocs.xml`
- **Purpose:** Negative fixture for duplicate cache allocations in one `<cachetune>`.
- **Important symbols/config:** Same `id='0' level='3' type='code'` repeated with different sizes.
- **Dependencies/integration role:** Validates conflict detection in cache allocation dedup/validation.
- **Risks/study notes:** Collision policy (reject vs last-write-wins) must stay strict to avoid undefined runtime tuning.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune-colliding-monitor.xml`
- **Purpose:** Negative fixture for monitor vCPU set outside tuned vCPU set.
- **Important symbols/config:** `<cachetune vcpus='0-1'>` but `<monitor ... vcpus='2'/>`.
- **Dependencies/integration role:** Checks set-containment validation between tune scope and monitor scope.
- **Risks/study notes:** Misbound monitor masks can silently report wrong telemetry if not rejected.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune-colliding-tunes.xml`
- **Purpose:** Negative fixture for duplicate `<cachetune>` entries targeting same vCPU(s).
- **Important symbols/config:** Two separate `<cachetune vcpus='0'>` blocks.
- **Dependencies/integration role:** Ensures unique tune ownership per vCPU range.
- **Risks/study notes:** Overlapping tune ranges need deterministic rejection, not merge heuristics.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune-colliding-types.xml`
- **Purpose:** Negative fixture for incompatible cache `type` combinations on same cache id/level.
- **Important symbols/config:** `type='both'` plus `type='code'` for same `id='0' level='3'`.
- **Dependencies/integration role:** Tests type-collision logic for CAT/CDP modeling.
- **Risks/study notes:** `both` semantics can conflict with explicit split types; validator must prevent ambiguous policy.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune-extra-tunes.xml`
- **Purpose:** Negative fixture for out-of-range/extra vCPU tuning.
- **Important symbols/config:** VM has `vcpu=2`, but tune ranges include `0-3` and `100`.
- **Dependencies/integration role:** Validates vCPU-mask bounds checking against declared topology.
- **Risks/study notes:** Must reject phantom vCPU IDs; otherwise tuning state diverges from runnable CPUs.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune-small.xml`
- **Purpose:** Boundary fixture for small cache size and multiple monitor forms.
- **Important symbols/config:** `size='768' KiB`, monitors for `0`, `1`, and combined `0-1`; second tune block with monitor-only.
- **Dependencies/integration role:** Exercises parser handling of small allocations and monitor-only entries.
- **Risks/study notes:** Duplicate-equivalent monitors (individual + combined) may need canonicalization.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cachetune.xml`
- **Purpose:** Baseline/positive cache tuning fixture with explicit IDs.
- **Important symbols/config:** Domain `id='42'`; `<cachetune ... id='vcpus_0-1'>`; L3 both-type caches and monitors.
- **Dependencies/integration role:** Core round-trip coverage for stable `cachetune` serialization.
- **Risks/study notes:** Non-schema metadata-like `id` attributes on `<cachetune>` need consistent preservation policy.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-reconnect-invalid-mode.xml`
- **Purpose:** Negative fixture for invalid reconnect use with source mode.
- **Important symbols/config:** TCP channel `source mode='bind'` with `<reconnect enabled='yes' timeout='10'/>`.
- **Dependencies/integration role:** Tests mode-dependent constraints for reconnect semantics.
- **Risks/study notes:** Reconnect should generally apply to client/connect mode; bind-mode acceptance would be misleading.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-reconnect-missing-timeout.xml`
- **Purpose:** Negative/boundary fixture for incomplete reconnect config.
- **Important symbols/config:** `enabled='yes'` without `timeout` under `mode='connect'`.
- **Dependencies/integration role:** Validates required attribute checks in reconnect subelement.
- **Risks/study notes:** Missing timeout may produce backend defaults that differ by QEMU version.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-reconnect.xml`
- **Purpose:** Positive fixture for reconnect syntax on chardevs.
- **Important symbols/config:** TCP channel with `enabled='yes' timeout='10'`; UNIX channel with `enabled='no'`.
- **Dependencies/integration role:** Covers both reconnect-enabled and reconnect-disabled canonical forms.
- **Risks/study notes:** Ensure timeout is ignored/forbidden when disabled, depending on validator rules.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-tcp-missing-host.xml`
- **Purpose:** Negative fixture for incomplete TCP source endpoint.
- **Important symbols/config:** `mode='bind' service='5678'` without host.
- **Dependencies/integration role:** Verifies required host/service combinations for TCP channel definitions.
- **Risks/study notes:** Host defaults differ (`0.0.0.0` vs localhost) and should not be silently assumed if schema disallows.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-tcp-missing-service.xml`
- **Purpose:** Negative fixture for missing TCP service/port.
- **Important symbols/config:** `mode='bind' host='localhost'` with no service.
- **Dependencies/integration role:** Ensures mandatory port validation.
- **Risks/study notes:** Accepting absent service yields unusable chardev endpoints.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-tcp-multiple-source.xml`
- **Purpose:** Negative fixture for multiple `<source>` entries in TCP channel.
- **Important symbols/config:** One bind + one connect source in same channel.
- **Dependencies/integration role:** Tests one-source-per-channel constraint.
- **Risks/study notes:** Parser must fail fast on ambiguous endpoint specification.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-tcp.xml`
- **Purpose:** Positive fixture covering shorthand/default and explicit TCP modes.
- **Important symbols/config:** Three TCP channels: implicit mode, `connect`, and `bind`.
- **Dependencies/integration role:** Canonicalization test for source mode defaults.
- **Risks/study notes:** Default mode behavior must stay stable across parsing and reformatting.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-udp-missing-connect-service.xml`
- **Purpose:** Negative fixture for invalid UDP connect source without service.
- **Important symbols/config:** `<source mode='connect' host='localhost'/>`.
- **Dependencies/integration role:** Validates UDP endpoint completeness rules.
- **Risks/study notes:** UDP config is asymmetric (connect/bind pairs); incomplete half should be rejected.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-udp-multiple-source.xml`
- **Purpose:** Negative fixture for excessive UDP sources.
- **Important symbols/config:** Two `connect` plus one `bind` source in one channel.
- **Dependencies/integration role:** Checks allowed source cardinality/model for UDP channel.
- **Risks/study notes:** Extra connect entries can hide config mistakes; strict cardinality is safer.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-udp.xml`
- **Purpose:** Broad positive/boundary coverage for UDP channel variants.
- **Important symbols/config:** Channels with implicit source, connect-only, connect+bind, missing bind service case, host+service variants.
- **Dependencies/integration role:** Regression matrix for parser normalization of UDP source tuples.
- **Risks/study notes:** Some entries look intentionally odd; expected pass/fail likely split at per-fixture level elsewhere.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-unix-redirdev-missing-path.xml`
- **Purpose:** Negative fixture for UNIX redirdev source missing path.
- **Important symbols/config:** `<redirdev type='unix'><source mode='connect'/></redirdev>`.
- **Dependencies/integration role:** Validates device-specific UNIX socket requirements.
- **Risks/study notes:** Path-less UNIX sockets should not autogenerate for redirdev passthrough.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-unix-rng-missing-path.xml`
- **Purpose:** Negative fixture for EGD RNG backend missing UNIX socket path.
- **Important symbols/config:** `<backend model='egd' type='unix'><source mode='connect'/></backend>`.
- **Dependencies/integration role:** Tests rng backend validation branch for UNIX chardev.
- **Risks/study notes:** Missing entropy backend endpoint can boot guest with broken RNG path.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-unix-smartcard-missing-path.xml`
- **Purpose:** Negative fixture for smartcard UNIX passthrough without path.
- **Important symbols/config:** `<smartcard ... type='unix'><source mode='connect'/></smartcard>`.
- **Dependencies/integration role:** Validates smartcard-specific chardev path requirements.
- **Risks/study notes:** Ambiguous host socket should fail validation, not defer to runtime.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/chardev-unix.xml`
- **Purpose:** Positive matrix for UNIX chardev consumers (smartcard/channel/redirdev/rng).
- **Important symbols/config:** Examples with implicit source path, mode-only source, and explicit path.
- **Dependencies/integration role:** Cross-device reuse test of generic UNIX source parser.
- **Risks/study notes:** Different device classes may enforce different defaulting; round-trip consistency is key.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/controller-nvme.xml`
- **Purpose:** Positive fixture for NVMe controller elements.
- **Important symbols/config:** Two `<controller type='nvme'>`, one with `<serial>`.
- **Dependencies/integration role:** Covers new controller schema parsing independent of disks.
- **Risks/study notes:** Controller serial validation constraints should match NVMe character-set/length rules.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cpu-cache-disable.xml`
- **Purpose:** Positive fixture for CPU cache mode disable in host-passthrough CPU config.
- **Important symbols/config:** `<cpu mode='host-passthrough'><cache mode='disable'/></cpu>`.
- **Dependencies/integration role:** Tests CPU subfeature parsing for cache exposure policy.
- **Risks/study notes:** Interaction with host-passthrough may be backend/version-dependent.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cpu-cache-emulate.xml`
- **Purpose:** Positive fixture for explicit cache emulation.
- **Important symbols/config:** `<cache level='3' mode='emulate'/>`.
- **Dependencies/integration role:** Ensures level-aware CPU cache XML handling.
- **Risks/study notes:** Level-specific emulate options may be arch-specific; validator scope matters.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cpu-cache-passthrough.xml`
- **Purpose:** Positive fixture for CPU cache passthrough mode.
- **Important symbols/config:** `<cache mode='passthrough'/>`.
- **Dependencies/integration role:** Baseline for passthrough cache mode parse/format.
- **Risks/study notes:** Must coexist cleanly with other CPU policies in host-passthrough mode.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cpu-phys-bits-emulate.xml`
- **Purpose:** Positive fixture for guest physical address width emulation.
- **Important symbols/config:** `<maxphysaddr mode='emulate' bits='42'/>`.
- **Dependencies/integration role:** Tests max physical address XML for x86 CPU model handling.
- **Risks/study notes:** Invalid bit ranges should be caught elsewhere; this fixture checks accepted form.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cpu-phys-bits-passthrough.xml`
- **Purpose:** Positive fixture for max physical address passthrough.
- **Important symbols/config:** `<maxphysaddr mode='passthrough'/>`.
- **Dependencies/integration role:** Complements emulate case for mode switch coverage.
- **Risks/study notes:** Passthrough behavior may depend on host capabilities; parser still must preserve intent.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/cputune.xml`
- **Purpose:** Comprehensive positive fixture for CPU scheduling/pinning controls.
- **Important symbols/config:** `shares/period/quota`, `vcpupin`, `emulatorpin`, `emulatorsched`, `vcpusched`, `iothreadsched`.
- **Dependencies/integration role:** Broad regression target for cgroups scheduler and affinity XML surface.
- **Risks/study notes:** Complex cpuset expressions (`1-3,^1`) and RT priorities are common parser/validator failure points.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/device-backenddomain.xml`
- **Purpose:** Fixture for `backenddomain` support on disk and interface devices.
- **Important symbols/config:** `<backenddomain name='bar'/>` under disk; `<backenddomain name='foo'/>` under interface.
- **Dependencies/integration role:** Tests multi-domain backend routing metadata parsing.
- **Risks/study notes:** Backend domain naming must align with orchestration/security model to avoid cross-domain leaks.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/disk-hyperv-physical.xml`
- **Purpose:** Hyper-V backend fixture for physical/block disk source.
- **Important symbols/config:** `domain type='hyperv'`, `<disk type='block'><source dev='2'/>`.
- **Dependencies/integration role:** Validates non-QEMU backend disk schema adaptations.
- **Risks/study notes:** Numeric `dev` semantics are backend-specific; parser should not over-assume POSIX paths.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/disk-hyperv-virtual.xml`
- **Purpose:** Hyper-V fixture for virtual VHDX file-backed disk.
- **Important symbols/config:** Windows path `X:\test_disk-hyperv.vhdx`, SCSI target.
- **Dependencies/integration role:** Tests Windows-style path handling for Hyper-V XML.
- **Risks/study notes:** Escaping and path normalization across platforms can break round-trip output.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/disk-network-http.xml`
- **Purpose:** Positive matrix for HTTP/HTTPS network disk source options.
- **Important symbols/config:** `<ssl verify>`, `<cookies>`, `<readahead>`, `<timeout>` across multiple disks.
- **Dependencies/integration role:** Exercises libvirt mapping to QEMU curl-backed block drivers.
- **Risks/study notes:** Cookie/SSL options are security-sensitive; canonical ordering and redaction rules matter.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/disk-nvme-invalid-serials.xml`
- **Purpose:** Likely negative fixture for invalid NVMe disk serial values.
- **Important symbols/config:** Two NVMe bus disks with uppercase/lowercase serial patterns.
- **Dependencies/integration role:** Tests NVMe serial validator for allowed charset/format constraints.
- **Risks/study notes:** Serial policy mismatches with QEMU/NVMe spec cause migration/identification instability.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/disk-nvme.xml`
- **Purpose:** Positive fixture for NVMe disks plus explicit NVMe controllers.
- **Important symbols/config:** Targets `nvme0n1` and `nvme3n2`, optional disk serial, controller serial.
- **Dependencies/integration role:** End-to-end parse coverage linking disk target naming with controller config.
- **Risks/study notes:** Namespace/controller index mapping must remain deterministic.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/disk-virtio.xml`
- **Purpose:** Mixed-storage baseline fixture for IDE + virtio disks and CDROM.
- **Important symbols/config:** Block/file sources, read-only CDROM, drive address tuples.
- **Dependencies/integration role:** Core regression fixture for legacy IDE + virtio disk parsing.
- **Risks/study notes:** Bus/device target consistency (`hda/hdc` vs `vda/vdb`) is crucial for boot order expectations.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/energytune.xml`
- **Purpose:** Fixture for `cputune/energytune` monitor definitions.
- **Important symbols/config:** Two `<energytune>` blocks with per-vCPU `<monitor>`.
- **Dependencies/integration role:** Covers newer power/energy tuning XML branch.
- **Risks/study notes:** Monitor vCPU masks must align with tune masks similarly to cache/memory tune rules.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/fibrechannel-appid.xml`
- **Purpose:** Positive fixture for resource-level Fibre Channel app ID metadata.
- **Important symbols/config:** `<resource><fibrechannel appid='someapp:uuid'/></resource>`.
- **Dependencies/integration role:** Tests resource section parsing beyond devices/cpu/os blocks.
- **Risks/study notes:** AppID format likely has backend constraints; validation strictness impacts interoperability.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-listen-back-compat-mismatch.xml`
- **Purpose:** Negative fixture for old `listen` attribute conflicting with nested `<listen>`.
- **Important symbols/config:** `graphics listen='192.168.123.123'` plus child `address='1.2.3.4'`.
- **Dependencies/integration role:** Validates backward-compat reconciliation logic.
- **Risks/study notes:** Dual listen sources can silently pick wrong endpoint if conflict not rejected.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-listen-back-compat.xml`
- **Purpose:** Positive backward-compat fixture for legacy `graphics@listen`.
- **Important symbols/config:** VNC graphics with only top-level `listen` attribute.
- **Dependencies/integration role:** Ensures parser accepts and possibly normalizes legacy syntax.
- **Risks/study notes:** Canonical output may prefer child `<listen>`; conversion should be stable.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-listen-network-invalid.xml`
- **Purpose:** Negative fixture for incomplete network listen specification.
- **Important symbols/config:** `<listen type='network'/>` without `network` name.
- **Dependencies/integration role:** Tests mandatory attribute checks on network listen mode.
- **Risks/study notes:** Missing network reference should fail pre-runtime to avoid opaque startup errors.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-listen-network2.xml`
- **Purpose:** Mixed fixture for multiple listen entries on VNC.
- **Important symbols/config:** Top-level `listen='1.2.3.4'` plus `<listen type='address'>` and `<listen type='network' network='Bobsnetwork'/>`.
- **Dependencies/integration role:** Exercises multi-listen serialization and backward-compat mapping.
- **Risks/study notes:** Priority/resolution rules between explicit address and network listen need deterministic behavior.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-autoport-no.xml`
- **Purpose:** Negative/boundary fixture for VNC manual-port semantics.
- **Important symbols/config:** `autoport='no'` with `<listen type='address'/>` but no address/port.
- **Dependencies/integration role:** Validates required endpoint data when autoport disabled.
- **Risks/study notes:** Partial manual config can lead to non-bindable VNC sockets.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-listen-attr-only.xml`
- **Purpose:** Positive minimal fixture for VNC listen attribute usage.
- **Important symbols/config:** `<graphics type='vnc' listen='127.0.0.1'/>`.
- **Dependencies/integration role:** Baseline for legacy attribute-only style.
- **Risks/study notes:** Should round-trip without fabricating extra `<listen>` entries unless canonicalizer does so consistently.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-listen-element-minimal.xml`
- **Purpose:** Positive minimal fixture for nested listen element style.
- **Important symbols/config:** `<listen type='address' address='127.0.0.1'/>`.
- **Dependencies/integration role:** Companion to attr-only fixture for equivalent semantic representation.
- **Risks/study notes:** Parser must treat this as equivalent to `graphics@listen` where expected.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-listen-element-with-address.xml`
- **Purpose:** Same semantic path as previous, likely duplicate-coverage fixture.
- **Important symbols/config:** VNC with child address listen entry.
- **Dependencies/integration role:** Reinforces round-trip invariance for listen-element path.
- **Risks/study notes:** Duplicate-style fixtures can catch accidental formatter regressions.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-manual-port.xml`
- **Purpose:** Boundary fixture for explicit VNC port with autoport enabled.
- **Important symbols/config:** `port='5900' autoport='yes'`.
- **Dependencies/integration role:** Validates conflict/precedence rules between manual and automatic port assignment.
- **Risks/study notes:** Ambiguous semantics should be validated consistently (accept+normalize or reject).

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-minimal.xml`
- **Purpose:** Simplest VNC graphics fixture.
- **Important symbols/config:** `<graphics type='vnc'/>` only.
- **Dependencies/integration role:** Ensures defaults are applied correctly in parser/formatter.
- **Risks/study notes:** Default bind address/port behavior is security-relevant and backend-dependent.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-socket-attr-listen-address.xml`
- **Purpose:** Boundary fixture combining UNIX socket VNC with address listen child.
- **Important symbols/config:** `socket='/tmp/vnc.sock'` plus `<listen type='address' address='0.0.0.0'/>`.
- **Dependencies/integration role:** Tests mutual exclusivity/compatibility checks between socket and TCP listen.
- **Risks/study notes:** Mixed transport hints can be contradictory and should be validated strictly.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-socket-attr-listen-socket-mismatch.xml`
- **Purpose:** Negative fixture for socket path mismatch between attribute and child.
- **Important symbols/config:** `socket='/tmp/vnc.sock'` vs child `socket='/tmp/mismatch.sock'`.
- **Dependencies/integration role:** Verifies duplicate-field consistency checking.
- **Risks/study notes:** Mismatches must not silently choose one side.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-socket-attr-listen-socket.xml`
- **Purpose:** Positive fixture for matching socket path in both forms.
- **Important symbols/config:** Same socket path on `graphics` and nested `<listen type='socket'>`.
- **Dependencies/integration role:** Tests back-compat dedup logic when values agree.
- **Risks/study notes:** Serializer should avoid redundant duplication if canonical form prefers one field.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-socket-listen.xml`
- **Purpose:** Mixed fixture for VNC socket with additional address listen.
- **Important symbols/config:** `socket='/tmp/QEMUGuest1-vnc.sock'` plus `<listen type='address' ...>`.
- **Dependencies/integration role:** Exercises parser behavior for potentially conflicting transport styles.
- **Risks/study notes:** If invalid by schema/rules, this fixture checks rejection path; if allowed, precedence must be clear.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/graphics-vnc-socket.xml`
- **Purpose:** Positive fixture for socket-only VNC endpoint.
- **Important symbols/config:** `<graphics type='vnc' socket='/tmp/QEMUGuest1-vnc.sock'/>`.
- **Dependencies/integration role:** Baseline for UNIX-socket VNC binding path.
- **Risks/study notes:** Socket path permissions and cleanup behavior are runtime concerns beyond parser coverage.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/iommufd.xml`
- **Purpose:** Positive fixture for top-level `iommufd` domain option.
- **Important symbols/config:** `<iommufd enabled='yes' fdgroup='iommu'/>`.
- **Dependencies/integration role:** Covers modern Linux IOMMU FD integration XML surface.
- **Risks/study notes:** Requires kernel/QEMU support; parser should preserve config even when host lacks feature.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/iothreadids.xml`
- **Purpose:** Boundary fixture for explicit iothread IDs and thread-pool/poll tuning extremes.
- **Important symbols/config:** Max-int values for `thread_pool_*` and max-int64 `poll max`.
- **Dependencies/integration role:** Stress-tests integer parsing ranges and overflow handling.
- **Risks/study notes:** Critical for rejecting/handling out-of-range values safely across 32/64-bit builds.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/launch-security-s390-pv.xml`
- **Purpose:** Positive fixture for IBM s390 protected virtualization launch security.
- **Important symbols/config:** `arch='s390x'`, `<launchSecurity type='s390-pv'/>`.
- **Dependencies/integration role:** Ensures architecture-specific launch security XML parsing.
- **Risks/study notes:** Arch gating is essential; this setting should be invalid on non-s390 targets.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/launch-security-sev.xml`
- **Purpose:** Positive fixture for AMD SEV launch security parameters.
- **Important symbols/config:** `cbitpos`, `reducedPhysBits`, `policy`, `dhCert`, `session`.
- **Dependencies/integration role:** Covers cryptographic blob fields and numeric policy parsing.
- **Risks/study notes:** Sensitive blobs should be handled carefully in logs/dumps; policy parsing must preserve hex semantics.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/memorytune-colliding-allocs.xml`
- **Purpose:** Negative fixture for duplicate memory bandwidth node entries.
- **Important symbols/config:** `<memorytune vcpus='0'><node id='0' .../>` repeated.
- **Dependencies/integration role:** Tests collision detection in MBM/NUMA bandwidth tuning.
- **Risks/study notes:** Duplicate node IDs can hide user mistakes and produce undefined effective limits.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/memorytune-colliding-cachetune.xml`
- **Purpose:** Negative fixture for overlapping `cachetune` and `memorytune` vCPU scopes.
- **Important symbols/config:** `cachetune vcpus='0-1'` plus `memorytune vcpus='0'`.
- **Dependencies/integration role:** Checks cross-feature exclusivity/overlap policies in `cputune`.
- **Risks/study notes:** Shared-resctrl resource partitions can conflict if overlap is not controlled.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/memorytune.xml`
- **Purpose:** Positive matrix for `memorytune` monitors and per-node bandwidth caps.
- **Important symbols/config:** Multiple `memorytune` blocks with monitors and node bandwidths across vCPU sets.
- **Dependencies/integration role:** Primary regression fixture for memory bandwidth allocation/monitor syntax.
- **Risks/study notes:** Ordering and duplication of monitor/node entries may affect canonical output.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/name-slash-fail.xml`
- **Purpose:** Negative fixture for invalid domain name characters.
- **Important symbols/config:** `<name>foo/bar</name>`.
- **Dependencies/integration role:** Tests domain-name sanitization and schema constraints.
- **Risks/study notes:** Name validation protects filesystem/path-based artifacts and tooling assumptions.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/network-interface-mac-check.xml`
- **Purpose:** Fixture for MAC attributes `type` and `check` behavior.
- **Important symbols/config:** Three interfaces: plain MAC, static+check yes, generated+check no.
- **Dependencies/integration role:** Exercises parser for MAC assignment policy metadata.
- **Risks/study notes:** Incorrect MAC-type/check handling can break anti-spoofing workflows.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/network-interface-mac-clear.xml`
- **Purpose:** Boundary fixture for zeroed MAC address semantics.
- **Important symbols/config:** `<mac address='00:00:00:00:00:00'/>`.
- **Dependencies/integration role:** Tests handling of “clear/unset-like” MAC values.
- **Risks/study notes:** Must distinguish explicit invalid MAC from intentional reset semantics per libvirt rules.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/perf.xml`
- **Purpose:** Positive exhaustive fixture for `<perf>` event toggles.
- **Important symbols/config:** Wide set of perf counters (`cmt`, `mbmt`, `cpu_cycles`, faults, switches, etc.) with yes/no states.
- **Dependencies/integration role:** Regression coverage for performance event enumeration and serialization.
- **Risks/study notes:** Event availability is host-dependent; parser should accept config even if runtime disables unsupported events.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/smbios-multiple-type2.xml`
- **Purpose:** Positive fixture for SMBIOS sysinfo with multiple baseBoard (type 2) entries.
- **Important symbols/config:** Two `<baseBoard>` blocks plus BIOS/system entries; `os/smbios mode='sysinfo'`.
- **Dependencies/integration role:** Tests multi-instance SMBIOS section support and preservation.
- **Risks/study notes:** Multi-type2 ordering and duplication handling is a common serializer regression area.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/title-and-description.xml`
- **Purpose:** Positive fixture for domain metadata text fields.
- **Important symbols/config:** `<title>` and multiline `<description>`.
- **Dependencies/integration role:** Validates whitespace/newline preservation and metadata round-trip.
- **Risks/study notes:** Formatter may normalize indentation/newlines; tests guard against unintended content changes.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/tseg.xml`
- **Purpose:** Positive fixture for SMM TSEG sizing.
- **Important symbols/config:** `<features><smm state='on'><tseg unit='MiB'>48</tseg></smm></features>`.
- **Dependencies/integration role:** Tests feature subtree parsing for machine types using SMM.
- **Risks/study notes:** TSEG values influence firmware memory layout; validation should catch unsupported ranges.

### `sources/virtualization-containers/libvirt/tests/genericxml2xmlindata/vcpus-individual.xml`
- **Purpose:** Positive fixture for per-vCPU enable/hotplug/order model.
- **Important symbols/config:** `vcpu current='2'>4`, plus `<vcpus><vcpu id=... enabled/hotpluggable/order .../></vcpus>`.
- **Dependencies/integration role:** Covers fine-grained CPU topology state and hotplug policy serialization.
- **Risks/study notes:** Coherence checks between `current`, enabled set, and ordering are critical for boot/hotplug correctness.

