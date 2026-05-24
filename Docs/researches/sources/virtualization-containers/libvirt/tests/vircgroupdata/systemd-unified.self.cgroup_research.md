# Research: sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd-unified.self.cgroup

Source group: `group-030974-7afdc17279b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/all-in-one.cgroups`
- Purpose: `/proc/cgroups` fixture for an “all controllers in one v1 hierarchy” host.
- Key symbols/config: `cpuset,cpu,cpuacct,memory,devices,blkio` all on hierarchy `6`, all enabled.
- Dependencies/integration/risks/study: Consumed with matching `.mounts/.parsed/.self.cgroup`; tests parser behavior when multiple controllers share one mountpoint. Risk is overfitting to shared-hierarchy assumptions.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/all-in-one.mounts`
- Purpose: mount table fixture backing the all-in-one scenario.
- Key symbols/config: single `cgroup` mount at `/not/really/sys/fs/cgroup` with options listing `blkio,devices,memory,cpuacct,cpu,cpuset`.
- Dependencies/integration/risks/study: Paired with `.cgroups` and `.self.cgroup` to derive `.parsed`; validates controller discovery from mount options, not path naming.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/all-in-one.parsed`
- Purpose: expected normalized controller→mount map.
- Key symbols/config: core controllers map to `/not/really/sys/fs/cgroup`; `freezer/net_cls/perf_event/name=systemd/unified` are `<null>`.
- Dependencies/integration/risks/study: Golden output for parser tests; verifies absent controllers remain null.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/all-in-one.self.cgroup`
- Purpose: `/proc/self/cgroup` fixture for all-in-one hierarchy.
- Key symbols/config: single line `6:blkio,devices,memory,cpuacct,cpu,cpuset:/`.
- Dependencies/integration/risks/study: Confirms placement resolution for merged controllers at root cgroup.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups1.cgroups`
- Purpose: classic cgroup v1 multi-hierarchy fixture.
- Key symbols/config: distinct hierarchies for `cpuset,cpu,cpuacct,memory,devices,freezer,net_cls,blkio,net_prio,hugetlb`.
- Dependencies/integration/risks/study: Exercises broad legacy controller presence; later parsed set intentionally tracks only libvirt-relevant subset.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups1.mounts`
- Purpose: v1 mount layout with per-controller mounts.
- Key symbols/config: `tmpfs` root at `/sys/fs/cgroup`, `name=openrc` hierarchy, individual controller mounts under `/sys/fs/cgroup/*`.
- Dependencies/integration/risks/study: Used to test mount scanning amid noisy non-cgroup mounts; risk is parser regressions when many unrelated mounts exist.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups1.parsed`
- Purpose: expected parsed map for `cgroups1`.
- Key symbols/config: maps `cpu,cpuacct,cpuset,memory,devices,freezer,blkio,net_cls`; `perf_event/name=systemd/unified` null.
- Dependencies/integration/risks/study: Validates selected-controller extraction from richer source data (ignores `net_prio/hugetlb` for this map).

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups1.self.cgroup`
- Purpose: self-placement across many v1 hierarchies.
- Key symbols/config: entries for ids `1..10` plus `0:name=openrc:/`, all at root.
- Dependencies/integration/risks/study: Confirms parser handles named hierarchy and multiple lines consistently.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups2.cgroups`
- Purpose: variant of v1 with `perf_event` present but `net_cls/net_prio` omitted.
- Key symbols/config: hierarchies for `cpuset,cpu,cpuacct,memory,devices,freezer,blkio,perf_event,hugetlb`.
- Dependencies/integration/risks/study: Tests controller set variability between distros/kernels.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups2.mounts`
- Purpose: mount layout for `cgroups2`.
- Key symbols/config: per-controller mounts including `perf_event`, `name=openrc`; no `net_cls/net_prio` mounts.
- Dependencies/integration/risks/study: Ensures parser does not synthesize absent controllers.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups2.parsed`
- Purpose: expected parse result for `cgroups2`.
- Key symbols/config: same core mappings as `cgroups1` plus `perf_event`; `net_cls/name=systemd/unified` null.
- Dependencies/integration/risks/study: Verifies optional controller appearance is reflected precisely.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups2.self.cgroup`
- Purpose: self cgroup entries for `cgroups2`.
- Key symbols/config: root placement for all listed hierarchies plus `name=openrc`.
- Dependencies/integration/risks/study: Cross-check source consistency with `.cgroups/.mounts`.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups3.cgroups`
- Purpose: richer v1 profile including both `net_cls` and `perf_event`.
- Key symbols/config: hierarchies include `net_prio` and `hugetlb` in addition to common controllers.
- Dependencies/integration/risks/study: Expands matrix for mixed optional controllers.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups3.mounts`
- Purpose: mount table for `cgroups3`.
- Key symbols/config: separate mounts for `net_cls`, `net_prio`, `perf_event`, `hugetlb`, with `name=openrc`.
- Dependencies/integration/risks/study: Validates parsing under dense but regular v1 configuration.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups3.parsed`
- Purpose: expected map for `cgroups3`.
- Key symbols/config: includes `net_cls` and `perf_event`; `name=systemd/unified` null.
- Dependencies/integration/risks/study: Confirms parser preference for supported controller keys only.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/cgroups3.self.cgroup`
- Purpose: self placement for `cgroups3`.
- Key symbols/config: root entries for hierarchies `1..11`, plus `0:name=openrc:/`.
- Dependencies/integration/risks/study: Guards against ordering/line-count assumptions in self parser.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-18.cgroups`
- Purpose: Fedora 18 era systemd+cgroup v1 snapshot.
- Key symbols/config: `cpu` and `cpuacct` share hierarchy `2`; `perf_event` present.
- Dependencies/integration/risks/study: Represents early systemd layout differences from openrc fixtures.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-18.mounts`
- Purpose: mount fixtures for Fedora 18.
- Key symbols/config: `name=systemd` mount, combined `cpu,cpuacct` mount, distinct other controllers.
- Dependencies/integration/risks/study: Tests named hierarchy detection and multi-controller mount parsing with real-world noise (NFS, autofs).

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-18.parsed`
- Purpose: expected parse output for Fedora 18.
- Key symbols/config: `cpu` and `cpuacct` both map to `/sys/fs/cgroup/cpu,cpuacct`; `name=systemd` maps to systemd mount.
- Dependencies/integration/risks/study: Key regression target for combined-controller path handling.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-18.self.cgroup`
- Purpose: self placement under Fedora 18.
- Key symbols/config: includes `0:name=systemd:/` and `2:cpu,cpuacct:/`.
- Dependencies/integration/risks/study: Ensures parser handles comma-separated controllers in self records.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-21.cgroups`
- Purpose: Fedora 21 profile with extra controllers.
- Key symbols/config: adds `net_prio` sharing hierarchy `6` and `hugetlb` hierarchy `9`.
- Dependencies/integration/risks/study: Captures evolved v1 controller topology.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-21.mounts`
- Purpose: mount fixture for Fedora 21.
- Key symbols/config: combined mount `net_cls,net_prio`; combined `cpu,cpuacct`; `name=systemd` present.
- Dependencies/integration/risks/study: Validates multi-controller mount token parsing beyond cpu/accounting pair.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-21.parsed`
- Purpose: expected parsed mapping for Fedora 21.
- Key symbols/config: `net_cls` maps to `/sys/fs/cgroup/net_cls,net_prio`; unified remains null.
- Dependencies/integration/risks/study: Confirms path selection from shared-controller mount strings.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/fedora-21.self.cgroup`
- Purpose: self cgroup snapshot for Fedora 21.
- Key symbols/config: line `6:net_cls,net_prio:/` plus `0:name=systemd:/`.
- Dependencies/integration/risks/study: Helps verify controller aliasing in self membership parse.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/hybrid.cgroups`
- Purpose: hybrid v1/v2 environment fixture.
- Key symbols/config: many controllers have hierarchy `0`; v1 hierarchies exist for `cpuset,devices,net_cls,freezer,perf_event,hugetlb,pids`.
- Dependencies/integration/risks/study: Critical for logic deciding when v1 controllers are effectively unavailable in hybrid mode.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/hybrid.mounts`
- Purpose: mount table for hybrid mode.
- Key symbols/config: has `cgroup2` mount at `/not/really/sys/fs/cgroup/unified` plus selected v1 mounts under same root.
- Dependencies/integration/risks/study: Tests coexistence parsing and precedence rules between cgroup2 and legacy mounts.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/hybrid.parsed`
- Purpose: expected parsed output for hybrid mode.
- Key symbols/config: `unified` set; only `cpuset/net_cls/perf_event` mapped among v1 keys, many others `<null>`.
- Dependencies/integration/risks/study: Encodes intentional hybrid policy (not all visible v1 mounts are considered usable); high-risk regression area.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/hybrid.self.cgroup`
- Purpose: self placement in hybrid setup.
- Key symbols/config: includes v2 root entry `0::/` and v1 lines (`pids`, `hugetlb`, etc.) plus `name=openrc`.
- Dependencies/integration/risks/study: Ensures parser handles simultaneous v1 and v2 self entries.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/kubevirt.cgroups`
- Purpose: kubevirt-targeted v1 profile.
- Key symbols/config: standard controllers with `perf_event/hugetlb`; no `net_cls`.
- Dependencies/integration/risks/study: Baseline for noisy/duplicate mount path behavior tested in companion mounts file.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/kubevirt.mounts`
- Purpose: mount fixture with duplicate/competing controller mounts.
- Key symbols/config: duplicate `cpuset`, `cpuacct`, `freezer` mounts at both canonical and random paths.
- Dependencies/integration/risks/study: Tests selection policy when multiple mount candidates exist for one controller.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/kubevirt.parsed`
- Purpose: expected parser choice under kubevirt duplicates.
- Key symbols/config: canonical paths chosen for `cpuset/cpuacct`; `freezer` resolves to `/some/random/location/freezer`.
- Dependencies/integration/risks/study: Encodes nontrivial last/first-match behavior; fragile if mount selection algorithm changes.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/kubevirt.self.cgroup`
- Purpose: self entries for kubevirt scenario.
- Key symbols/config: root entries with `name=openrc`; no net_cls line.
- Dependencies/integration/risks/study: Used with duplicate mounts to confirm self data does not override mount selection unexpectedly.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/logind.cgroups`
- Purpose: minimal/logind-like environment where controllers appear but are not mounted.
- Key symbols/config: all listed controllers hierarchy `0`; `memory` enabled flag `0`.
- Dependencies/integration/risks/study: Validates behavior when `/proc/cgroups` advertises controllers but usable v1 mounts are absent.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/logind.mounts`
- Purpose: minimal mounts for logind case.
- Key symbols/config: only tmpfs cgroup root and `name=systemd` cgroup mount.
- Dependencies/integration/risks/study: Confirms parser can return mostly-null maps with only systemd named hierarchy visible.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/logind.self.cgroup`
- Purpose: self cgroup membership for logind case.
- Key symbols/config: single `0:name=systemd:/`.
- Dependencies/integration/risks/study: Edge case for parser expecting multiple lines.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/no-cgroups.cgroups`
- Purpose: fixture where controllers are listed but effectively unattached to hierarchies.
- Key symbols/config: all major controllers hierarchy `0`, enabled `1`.
- Dependencies/integration/risks/study: Tests “no usable cgroup mount” path, distinct from unified/hybrid handling.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/no-cgroups.mounts`
- Purpose: mount list with no cgroup/cgroup2 entries.
- Key symbols/config: standard system mounts only (`proc/sysfs/devtmpfs/tmpfs/...`).
- Dependencies/integration/risks/study: Ensures parser correctly yields null mappings when no controller mounts exist.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/no-cgroups.self.cgroup`
- Purpose: empty self cgroup fixture.
- Key symbols/config: no lines.
- Dependencies/integration/risks/study: Important parser robustness case for empty file input.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-6.6.cgroups`
- Purpose: oVirt Node 6.6 legacy profile.
- Key symbols/config: `cpuset` hierarchy `0`, others split across `1..7`, no `perf_event`.
- Dependencies/integration/risks/study: Captures unusual legacy mapping differences from mainstream distro layouts.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-6.6.mounts`
- Purpose: very noisy real-world oVirt mount snapshot.
- Key symbols/config: effective cgroup mounts are at `/cgroup/*` (not `/sys/fs/cgroup`), with many unrelated tmpfs/bind mounts.
- Dependencies/integration/risks/study: Stress-tests parser filtering and path discovery under massive mount noise and duplicate entries.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-6.6.parsed`
- Purpose: expected normalized map for oVirt 6.6.
- Key symbols/config: controllers map to `/cgroup/*`; `perf_event/name=systemd/unified` null.
- Dependencies/integration/risks/study: Guards against hardcoded `/sys/fs/cgroup` assumptions.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-6.6.self.cgroup`
- Purpose: self placement for oVirt 6.6.
- Key symbols/config: includes ids `0..7`; `cpuset` appears as hierarchy `0:cpuset:/`.
- Dependencies/integration/risks/study: Edge behavior for hierarchy id `0` with named controller token.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-7.1.cgroups`
- Purpose: oVirt Node 7.1 (systemd-era) profile.
- Key symbols/config: `cpu/cpuacct` share hierarchy `2`; includes `perf_event` and `hugetlb`.
- Dependencies/integration/risks/study: Represents transition toward standard RHEL7-style layout.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-7.1.mounts`
- Purpose: extensive oVirt 7.1 mounts snapshot.
- Key symbols/config: canonical `/sys/fs/cgroup/*` mounts including `name=systemd`, plus very large stateless bind/tmpfs overlays.
- Dependencies/integration/risks/study: Validates parser stability with huge mount lists and repeated bind mounts.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-7.1.parsed`
- Purpose: expected parsed map for oVirt 7.1.
- Key symbols/config: standard RHEL-like mapping (`cpu,cpuacct` shared path; systemd named hierarchy present).
- Dependencies/integration/risks/study: Regression anchor against large-noise mount input.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/ovirt-node-7.1.self.cgroup`
- Purpose: self membership for oVirt 7.1.
- Key symbols/config: root entries including `0:name=systemd:/` and `2:cpu,cpuacct:/`.
- Dependencies/integration/risks/study: Confirms self parser under standard systemd v1 setup.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/rhel-7.1.cgroups`
- Purpose: RHEL 7.1 cgroup v1 baseline.
- Key symbols/config: `cpu/cpuacct` shared hierarchy; includes `net_cls,perf_event,hugetlb`.
- Dependencies/integration/risks/study: Serves as canonical enterprise Linux reference fixture.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/rhel-7.1.mounts`
- Purpose: mount table for RHEL 7.1 baseline.
- Key symbols/config: `/sys/fs/cgroup` tmpfs + `name=systemd`, combined `cpu,cpuacct`, separate others.
- Dependencies/integration/risks/study: Validates expected parsing path for common systemd-v1 deployments.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/rhel-7.1.parsed`
- Purpose: expected parsed mapping for RHEL 7.1.
- Key symbols/config: standard mappings with `name=systemd` path and no unified mount.
- Dependencies/integration/risks/study: Used as golden output for mainstream systemd-v1 behavior.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/rhel-7.1.self.cgroup`
- Purpose: self cgroup lines for RHEL 7.1.
- Key symbols/config: includes `2:cpu,cpuacct:/` and `0:name=systemd:/`.
- Dependencies/integration/risks/study: Reinforces combined-controller and named-hierarchy parsing.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd-legacy.cgroups`
- Purpose: synthetic “systemd legacy v1” controller table.
- Key symbols/config: separate hierarchies for many controllers, including `pids`.
- Dependencies/integration/risks/study: Focuses on legacy controller layout with broad controller availability.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd-legacy.mounts`
- Purpose: mount fixtures for legacy systemd v1.
- Key symbols/config: per-controller mounts under `/not/really/sys/fs/cgroup/*`, all v1.
- Dependencies/integration/risks/study: Clean synthetic dataset for parser behavior without unrelated mounts.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd-legacy.self.cgroup`
- Purpose: non-root self placements in legacy mode.
- Key symbols/config: subsystem paths include `/libvirt` and `/libvirt/emulator`, with some controllers at `/`.
- Dependencies/integration/risks/study: Critical for testing per-controller placement differences, not just mount discovery.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd-unified.cgroups`
- Purpose: synthetic pure cgroup2 (unified) controller table.
- Key symbols/config: all v1 controller names report hierarchy `0`.
- Dependencies/integration/risks/study: Confirms code treats v1 controller hierarchies as unavailable in full unified mode.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd-unified.mounts`
- Purpose: minimal pure unified mount fixture.
- Key symbols/config: single `cgroup2` mount at `/not/really/sys/fs/cgroup`.
- Dependencies/integration/risks/study: Parser should set only unified mount and leave v1 controllers null.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd-unified.self.cgroup`
- Purpose: self entry for pure unified mode.
- Key symbols/config: `0::/libvirt/emulator`.
- Dependencies/integration/risks/study: Tests cgroup2 self path parsing with empty controller field.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd.cgroups`
- Purpose: older systemd v1 snapshot with mixed hierarchy IDs/counts.
- Key symbols/config: `cpu/cpuacct` share hierarchy `3`; no explicit `perf_event/net_cls` in table.
- Dependencies/integration/risks/study: Validates handling of partial controller sets and unusual `num_cgroups` values.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd.mounts`
- Purpose: matching systemd-v1 mount fixture.
- Key symbols/config: includes `name=systemd`, combined `cpu,cpuacct`, plus `cpuset/freezer/blkio/memory`.
- Dependencies/integration/risks/study: Tests parser with synthetic paths and subset of controllers.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/systemd.self.cgroup`
- Purpose: self membership for systemd v1 snapshot.
- Key symbols/config: mixed hierarchy ids including `115:memory:/` and `1:name=systemd:/user/berrange/123`.
- Dependencies/integration/risks/study: Edge case for large/non-sequential hierarchy IDs and non-root named hierarchy path.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/unified.cgroups`
- Purpose: pure unified v2 environment table.
- Key symbols/config: all listed legacy controller names have hierarchy `0`.
- Dependencies/integration/risks/study: Baseline for cgroup2-only detection logic.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/unified.mounts`
- Purpose: realistic system mount snapshot containing one cgroup2 mount.
- Key symbols/config: `cgroup2` at `/not/really/sys/fs/cgroup`; no v1 controller mounts.
- Dependencies/integration/risks/study: Ensures parser ignores unrelated mounts and picks unified path only.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/unified.parsed`
- Purpose: expected parsed output for pure unified mode.
- Key symbols/config: all v1 controller entries `<null>`; `unified` set to `/not/really/sys/fs/cgroup`.
- Dependencies/integration/risks/study: Golden output for v2-only code paths.

### `sources/virtualization-containers/libvirt/tests/vircgroupdata/unified.self.cgroup`
- Purpose: self entry for unified baseline.
- Key symbols/config: single `0::/`.
- Dependencies/integration/risks/study: Minimal cgroup2 self format coverage; useful for empty-controller-field parsing.

