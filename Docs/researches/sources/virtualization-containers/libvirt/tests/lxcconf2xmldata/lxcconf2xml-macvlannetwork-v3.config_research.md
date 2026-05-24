# Research: sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-macvlannetwork-v3.config

Source group: `group-029727-c7197396438d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-blkiotune-v3.config`
- **Purpose:** v3 LXC input fixture for blkio-to-libvirt conversion.
- **Key config:** `lxc.cgroup.blkio.weight`, per-device `device_weight`, and throttle limits for bytes/iops on `8:16`; extra weight-only device `8:0`.
- **Integration/risk/study:** Exercises v3 key parsing (`lxc.rootfs.path`, `lxc.uts.name`) plus multi-line repeated blkio directives; parser must merge per-device limits correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-blkiotune.config`
- **Purpose:** legacy-syntax equivalent of blkio fixture.
- **Key config:** Same blkio values as v3 fixture, but old container identity keys (`lxc.rootfs`, `lxc.utsname`).
- **Integration/risk/study:** Validates backward compatibility of old key names with identical semantic output.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-blkiotune.xml`
- **Purpose:** expected libvirt domain XML output for blkio fixtures.
- **Key symbols:** `<blkiotune><weight>500</weight>`; `<device>` entries for `/dev/block/8:16` (weight + all 4 throttle fields) and `/dev/block/8:0` (weight only).
- **Integration/risk/study:** Confirms numeric major:minor translation to `/dev/block/X:Y` and selective emission of only provided per-device fields.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-cpusettune-v3.config`
- **Purpose:** v3 cpuset/NUMA fixture.
- **Key config:** `lxc.cgroup.cpuset.cpus = 1,2,5-7`, `lxc.cgroup.cpuset.mems = 1-4`.
- **Integration/risk/study:** Tests cpuset normalization and conversion to both VCPU placement constraint and NUMA memory policy.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-cpusettune.config`
- **Purpose:** legacy variant of cpuset fixture.
- **Key config:** Same cpuset values; old rootfs/uts keys.
- **Integration/risk/study:** Ensures parser behavior parity across old/new LXC syntax.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-cpusettune.xml`
- **Purpose:** expected XML for cpuset conversion.
- **Key symbols:** `<vcpu ... cpuset='1-2,5-7'>1</vcpu>` and `<numatune><memory mode='strict' nodeset='1-4'/>`.
- **Integration/risk/study:** Verifies canonical cpuset compression (`1,2` -> `1-2`) and strict NUMA mapping semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-cputune-v3.config`
- **Purpose:** v3 CPU scheduler tuning fixture.
- **Key config:** `cpu.shares=1024`, `cfs_quota_us=-1`, `cfs_period_us=500000`.
- **Integration/risk/study:** Covers unlimited quota sentinel (`-1`) and period propagation.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-cputune.config`
- **Purpose:** legacy-syntax CPU tuning input.
- **Key config:** Same CPU share/quota/period values as v3.
- **Integration/risk/study:** Regression guard for old key support in cputune path.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-cputune.xml`
- **Purpose:** expected XML for CPU tuning.
- **Key symbols:** `<cputune><shares>1024</shares><period>500000</period><quota>-1</quota>`.
- **Integration/risk/study:** Confirms direct cgroup->libvirt field mapping and preservation of unlimited quota value.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-ethernet-v3.config`
- **Purpose:** comprehensive v3 networking/mount/capabilities fixture for veth without bridge link.
- **Key config:** `lxc.net.0.*` with static IPv4/IPv6 + gateways, mount entries (`proc`, `sysfs`, tmpfs `/run`, bind `/etc/resolv.conf` RO intent), dropped caps, tty/device cgroup permissions.
- **Integration/risk/study:** Large end-to-end parse surface; depends on correct translation of v3 network keys and capability drop list.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-ethernet.config`
- **Purpose:** legacy counterpart of ethernet fixture.
- **Key config:** `lxc.network.*` old syntax, `lxc.tty=2`, same mounts/caps/devices ACL as v3 version.
- **Integration/risk/study:** Validates old networking schema still produces modern domain XML.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-ethernet.xml`
- **Purpose:** expected XML for unbridged veth-style config.
- **Key symbols:** `<interface type='ethernet'>` with MAC, guest `eth0`, static IP/route blocks; `<filesystem type='ram'>` for `/run`; readonly bind for `/etc/resolv.conf`; two LXC consoles.
- **Integration/risk/study:** Confirms veth-without-link maps to `type='ethernet'` (not bridge/direct) and capability drops map to `<capabilities><... state='off'/>`.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-fstab-v3.config`
- **Purpose:** v3 fixture focusing on `fstab`-driven mounts.
- **Key config:** `lxc.mount.fstab = /var/lib/lxc/migrate_test/fstab`, veth+bridge link, tty/devices/cap drop baseline.
- **Integration/risk/study:** Tests alternative mount-source mechanism vs inline `lxc.mount.entry`; depends on external fstab content not shown here.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-fstab.config`
- **Purpose:** legacy `fstab` fixture.
- **Key config:** old key `lxc.mount = /var/lib/lxc/migrate_test/fstab`, otherwise mirrors v3 case.
- **Integration/risk/study:** Backward-compat test for legacy mount-file directive; same external-file dependency risk.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-idmap-v3.config`
- **Purpose:** v3 user namespace ID mapping fixture.
- **Key config:** `lxc.idmap = u 10000 0 2000` and `g 10000 0 1000`.
- **Integration/risk/study:** Ensures parser interprets token order correctly (host target vs container start).

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-idmap.config`
- **Purpose:** legacy idmap syntax fixture.
- **Key config:** uses old key name `lxc.id_map` with same values.
- **Integration/risk/study:** Guards compatibility with older LXC ID map directive spelling.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-idmap.xml`
- **Purpose:** expected XML for id mapping conversion.
- **Key symbols:** `<idmap><uid start='0' target='10000' count='2000'/>` and matching `<gid .../>`.
- **Integration/risk/study:** Verifies semantic inversion from config token order into libvirt `start/target/count` attributes.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-macvlannetwork-v3.config`
- **Purpose:** v3 macvlan-only network fixture.
- **Key config:** `lxc.net.0.type=macvlan`, link `eth0`, mode `vepa`, MAC, link up.
- **Integration/risk/study:** Focuses on direct NIC passthrough-style interface generation.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-macvlannetwork.config`
- **Purpose:** legacy macvlan network input.
- **Key config:** `lxc.network.macvlan.mode = vepa` with same link/MAC/flags.
- **Integration/risk/study:** Ensures old network schema maps identically to direct interface XML.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-macvlannetwork.xml`
- **Purpose:** expected XML for macvlan conversion.
- **Key symbols:** `<interface type='direct'>` with `<source dev='eth0' mode='vepa'/>` and MAC.
- **Integration/risk/study:** Confirms `macvlan` maps to libvirt direct interface model and preserves mode.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-memtune-v3.config`
- **Purpose:** v3 memory limit fixture.
- **Key config:** hard limit 1GiB, soft limit 128MiB, memsw 2GiB in bytes.
- **Integration/risk/study:** Tests byte-to-KiB unit conversion and swap hard limit handling.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-memtune.config`
- **Purpose:** legacy memory tune input.
- **Key config:** same three memory cgroup limits using old rootfs/uts keys.
- **Integration/risk/study:** Backward-compat coverage for memtune translation path.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-memtune.xml`
- **Purpose:** expected XML for memory tuning conversion.
- **Key symbols:** `<memtune>` with `hard_limit=1048576 KiB`, `soft_limit=131072 KiB`, `swap_hard_limit=2097152 KiB`; domain memory/currentMemory set to 1GiB.
- **Integration/risk/study:** Confirms both tunables and top-level memory fields are derived from hard memory limit.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-miscnetwork-v3.config`
- **Purpose:** multi-interface v3 fixture (phys + vlan + macvlan) with static routes.
- **Key config:** `lxc.net.0` phys w/ IPv4+IPv6, `lxc.net.1` vlan id 2, `lxc.net.2` macvlan vepa.
- **Integration/risk/study:** High-value combinational test for ordering, interface-type branching, and coexistence of hostdev/direct outputs.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-miscnetwork.config`
- **Purpose:** legacy multi-network counterpart.
- **Key config:** repeated `lxc.network.*` blocks for phys, vlan, macvlan.
- **Integration/risk/study:** Parser must treat repeated legacy network stanzas as distinct interfaces, not overwrite prior entries.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-miscnetwork.xml`
- **Purpose:** expected XML for mixed interface conversion.
- **Key symbols:** one `<interface type='direct'>` (macvlan), plus two `<hostdev type='net'>` entries (`eth0` with IP/routes; `eth0.2` for VLAN).
- **Integration/risk/study:** Demonstrates mapping split: phys/vlan -> `hostdev`, macvlan -> `direct`; ordering stability matters for deterministic tests.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-nonenetwork-v3.config`
- **Purpose:** explicit “no network device” v3 fixture.
- **Key config:** `lxc.net.0.type = none`.
- **Integration/risk/study:** Distinct from absent network section; converter must intentionally suppress network devices/features accordingly.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-nonenetwork.config`
- **Purpose:** legacy explicit-none network fixture.
- **Key config:** `lxc.network.type = none`.
- **Integration/risk/study:** Compatibility check for old explicit-none directive.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-nonenetwork.xml`
- **Purpose:** expected XML when network type is explicitly `none`.
- **Key symbols:** no `<interface>`/`<hostdev>` entries; `<features>` has `<capabilities policy='allow'/>` only.
- **Integration/risk/study:** Useful contrast against `nonetwork.xml` where `<privnet/>` appears; parser semantics differ for “none” vs omitted network config.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-nonetwork-v3.config`
- **Purpose:** v3 fixture with no network stanza at all.
- **Key config:** only rootfs/uts/autodev.
- **Integration/risk/study:** Baseline/default-network behavior test (implicit assumptions in converter).

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-nonetwork.config`
- **Purpose:** legacy no-network-stanza baseline.
- **Key config:** rootfs + uts only.
- **Integration/risk/study:** Ensures identical default behavior for old syntax path.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-nonetwork.xml`
- **Purpose:** expected XML for omitted-network config.
- **Key symbols:** no interfaces, but `<features>` includes `<privnet/>` plus `<capabilities policy='allow'/>`.
- **Integration/risk/study:** Captures subtle default: omitted network implies private networking feature marker, unlike explicit `type=none`.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-physnetwork-v3.config`
- **Purpose:** v3 physical NIC passthrough fixture.
- **Key config:** `lxc.net.0.type = phys`, source `eth0`, guest name `eth1`, static v4/v6 + gateways.
- **Integration/risk/study:** Tests phys-interface translation and route propagation.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-physnetwork.config`
- **Purpose:** legacy physical-network equivalent.
- **Key config:** old `lxc.network.*` syntax with same IP/routes.
- **Integration/risk/study:** Backward-compat path for phys network type.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-physnetwork.xml`
- **Purpose:** expected XML for phys network conversion.
- **Key symbols:** `<hostdev mode='capabilities' type='net'>` sourcing `eth0`, plus IP/route children.
- **Integration/risk/study:** Verifies phys maps to hostdev net capability object, not bridge/direct interface.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-simple-v3.config`
- **Purpose:** full “happy-path” v3 container fixture with bridged veth.
- **Key config:** `lxc.net.0.link=virbr0`, static dual-stack IP, mount entries, arch `x86`, tty/caps/devices policy.
- **Integration/risk/study:** Broad regression fixture for many parser branches in one sample.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-simple.config`
- **Purpose:** legacy comprehensive fixture matching `simple-v3`.
- **Key config:** old `lxc.network.*`, `lxc.tty`, `lxc.rootfs`, `lxc.utsname`.
- **Integration/risk/study:** Canonical backward-compat baseline for older LXC config format.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-simple.xml`
- **Purpose:** expected XML for fully featured bridged config.
- **Key symbols:** `<interface type='bridge'><source bridge='virbr0'/>...`; arch maps to `<type arch='i686'>`; dropped caps become per-cap `state='off'`; mounts and two consoles present.
- **Integration/risk/study:** End-to-end reference for network/mount/capability/device ACL translation; useful as primary comparison target when parser changes.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-vlannetwork-v3.config`
- **Purpose:** v3 VLAN-only network fixture.
- **Key config:** `lxc.net.1.type=vlan`, parent link `eth0`, VLAN ID 2, MAC and up flag.
- **Integration/risk/study:** Uses index `1` (not `0`) to ensure parser handles sparse/offset net indices.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-vlannetwork.config`
- **Purpose:** legacy VLAN-only input.
- **Key config:** `lxc.network.vlan.id = 2` with link/MAC/flags.
- **Integration/risk/study:** Validates legacy VLAN stanza to same hostdev outcome.

### FILE: `sources/virtualization-containers/libvirt/tests/lxcconf2xmldata/lxcconf2xml-vlannetwork.xml`
- **Purpose:** expected XML for VLAN conversion.
- **Key symbols:** `<hostdev ... type='net'><source><interface>eth0.2</interface></source></hostdev>`.
- **Integration/risk/study:** Confirms converter synthesizes VLAN subinterface name `parent.id` and emits net hostdev object.

