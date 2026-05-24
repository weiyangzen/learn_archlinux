# Research: sources/virtualization-containers/libvirt/tests/lxcxml2xmldata/lxc-filesystem-root.xml

Source group: `group-029728-42d744478c66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `lxc-capabilities.xml`
- **Purpose:** Test LXC domain XML handling of `<features><capabilities>` toggles, specifically `mknod`.
- **Important symbols/config:** `domain type='lxc'`, `os/type=exe`, `os/init=/sbin/init`, rootfs mount to `/`, `capabilities policy='default'` + `<mknod state='on'/>`, `seclabel type='none'`.
- **Dependencies:** libvirt LXC driver (`/usr/libexec/libvirt_lxc`), host rootfs path `/mach/jessie`, kernel/container capability controls.
- **Integration role:** Acts as a parser/formatter fixture for capability-related LXC XML round-trip coverage.
- **Risks:** Capability semantics can vary by kernel/libvirt version; disabling security labels may hide SELinux/AppArmor-related behavior.
- **Study notes:** Compare with baseline LXC fixtures to isolate only capability-induced output differences.

### `lxc-disk-formats.xml`
- **Purpose:** Validate LXC filesystem-backed root/extra mounts using file images with explicit drivers/formats.
- **Important symbols/config:** `<filesystem type='file'>` with `<driver type='loop' format='raw'/>` and `<driver type='nbd' format='qcow2'/>`; mounts to `/` and `/home`.
- **Dependencies:** loop/NBD support on host, image files at `/root/container.img` and `/root/container.qcow2`.
- **Integration role:** Exercises translation of disk-image-style filesystem sources into LXC runtime config.
- **Risks:** Backend availability (`loop`, `nbd`) and format handling may be platform-dependent.
- **Study notes:** Good fixture for checking driver/format serialization and multiple filesystem entries order.

### `lxc-ethernet-hostip.xml`
- **Purpose:** Test `interface type='ethernet'` with host-side and source-scoped IP/route definitions.
- **Important symbols/config:** `idmap` block, `<source><ip ... peer=.../>...</source>`, source routes, additional top-level `<ip ... peer=.../>`, `<guest dev='eth2'/>`.
- **Dependencies:** user namespace ID mapping support, veth/network namespace plumbing, IPv4 route handling.
- **Integration role:** Covers less-common schema shape where network addressing appears under `<source>` plus interface-level host IP.
- **Risks:** Ambiguity between source-level and interface-level IP semantics; fragile across schema evolution.
- **Study notes:** Compare directly with `lxc-ethernet.xml` to understand expected mapping differences.

### `lxc-ethernet.xml`
- **Purpose:** Baseline ethernet interface fixture with explicit guest/host naming and static IPv4 routes.
- **Important symbols/config:** `<interface type='ethernet'>`, two IPv4 addresses, default and subnet routes, `<target dev='veth0'/>`, `<guest dev='eth2'/>`, `idmap`.
- **Dependencies:** host veth device creation, routing setup, namespace/user mapping.
- **Integration role:** Core network test case for straightforward ethernet schema path.
- **Risks:** Static route/address assumptions may fail in constrained test environments.
- **Study notes:** Useful control case for validating parser behavior before advanced variants (`hostip`, bridge, hostdev net).

### `lxc-filesystem-ram.xml`
- **Purpose:** Validate `filesystem type='ram'` parsing, including unit handling defaults and explicit units.
- **Important symbols/config:** bind root (`type='bind'`), three ram filesystems with `usage` in default units, `bytes`, and `KiB`.
- **Dependencies:** tmpfs/ramfs-like support in LXC backend, unit normalization logic in libvirt parser.
- **Integration role:** Tests size unit conversion/serialization and mixed filesystem types in one domain.
- **Risks:** Unit default interpretation can regress silently; mount-size rounding differences possible.
- **Study notes:** Key fixture for checking whether omitted `units` is interpreted consistently.

### `lxc-filesystem-root.xml`
- **Purpose:** Minimal rootfs mount fixture using `filesystem type='mount'` from host `/` to guest `/`.
- **Important symbols/config:** single passthrough mount to root, simple `/bin/sh` init.
- **Dependencies:** host mount namespace operations and permissions for root bind/passthrough.
- **Integration role:** Serves as a simple baseline for mount-based root filesystem modeling.
- **Risks:** Root passthrough is high-privilege and unsafe outside controlled tests.
- **Study notes:** Good reference for identifying unrelated noise in more complex filesystem fixtures.

### `lxc-hostdev.xml`
- **Purpose:** Test host device passthrough entries for storage, char device, and network capability modes.
- **Important symbols/config:** `<hostdev mode='capabilities' type='storage|misc|net'>`, sources `/dev/sdf1`, `/dev/tty0`, interface `eth0`, plus net IP/routes (IPv4+IPv6).
- **Dependencies:** host device nodes/interfaces, libvirt hostdev capability handling, IPv6 route support.
- **Integration role:** Broad hostdev schema coverage for LXC-specific conversion logic.
- **Risks:** Host-specific device names are non-portable; passthrough semantics are security-sensitive.
- **Study notes:** Especially useful for validating multi-type hostdev ordering and mixed address families.

### `lxc-idmap.xml`
- **Purpose:** Validate LXC user namespace mapping (`uid/gid`) with bridge networking.
- **Important symbols/config:** `<idmap>` with `start/target/count`, `interface type='bridge'` source bridge `bri0`, IPs/routes, veth target/guest names.
- **Dependencies:** kernel user namespaces, bridge `bri0` presence, veth support.
- **Integration role:** Combines namespace remapping with bridged network config in one fixture.
- **Risks:** Bridge name and mapping ranges may be environment-dependent; permission issues common.
- **Study notes:** Compare against non-idmap fixtures to isolate namespace-specific serialization impacts.

### `lxc-initdir.xml`
- **Purpose:** Test support for specifying initial working directory for init process.
- **Important symbols/config:** `<os><init>/sbin/sh</init><initdir>/path/to/pwd</initdir></os>`.
- **Dependencies:** libvirt LXC launch logic honoring init cwd option.
- **Integration role:** Focused fixture for init execution context metadata.
- **Risks:** Path existence/permission not represented here; runtime failures may occur despite valid XML.
- **Study notes:** Pair with `initenv`/`inituser` fixtures for full init-process option matrix.

### `lxc-initenv.xml`
- **Purpose:** Test init environment variable injection into LXC domain startup.
- **Important symbols/config:** `<initenv name='FOO'>bar</initenv>` under `<os>`.
- **Dependencies:** libvirt parser and launch-layer env propagation.
- **Integration role:** Ensures env var config is preserved through XML parse/format pipeline.
- **Risks:** Environment handling may differ for special chars/multiple vars (not covered by this single-var case).
- **Study notes:** Extend mentally to multi-`initenv` ordering/escaping cases when reviewing related code.

### `lxc-inituser.xml`
- **Purpose:** Validate init process identity controls (user/group) in LXC XML.
- **Important symbols/config:** `<inituser>tester</inituser>`, `<initgroup>1234</initgroup>`.
- **Dependencies:** user/group resolution logic at runtime, container namespace credential mapping.
- **Integration role:** Dedicated fixture for process credential configuration serialization.
- **Risks:** Mixed name (`tester`) and numeric group (`1234`) can expose resolution edge cases.
- **Study notes:** Check whether parser treats unknown names as acceptable config-time values.

### `lxc-sharenet.xml`
- **Purpose:** Test LXC extension namespace fields for namespace sharing with external entities.
- **Important symbols/config:** XML namespace `xmlns:lxc=...`, `<lxc:namespace>` with `sharenet`, `shareipc`, `shareuts` and typed values (`netns`, `pid`, `name`).
- **Dependencies:** libvirt LXC extension schema support beyond core domain XML.
- **Integration role:** Coverage for vendor/driver-specific namespaced elements in round-trip processing.
- **Risks:** Extension elements can break if namespace handling/regression occurs in XML tooling.
- **Study notes:** Important for validating strict vs permissive parsing of non-core libvirt elements.

### `lxc-systemd.xml`
- **Purpose:** Validate init command arguments, specifically launching `systemd` with explicit unit selection.
- **Important symbols/config:** `<init>/bin/systemd</init>`, repeated `<initarg>` entries (`--unit`, `emergency.service`), two passthrough mounts (`/` and `/home`).
- **Dependencies:** systemd inside container rootfs, argument list preservation, mount setup.
- **Integration role:** Tests init argument vector serialization and multi-mount handling together.
- **Risks:** Argument ordering is critical; parse/format reordering would be behavior-breaking.
- **Study notes:** Useful regression fixture for command-line array handling compared with plain `/bin/sh` cases.

