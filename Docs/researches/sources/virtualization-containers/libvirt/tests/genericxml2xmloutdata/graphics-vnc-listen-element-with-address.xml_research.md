# Research: sources/virtualization-containers/libvirt/tests/genericxml2xmloutdata/graphics-vnc-listen-element-with-address.xml

Source group: `group-029724-db10c93bac8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cachetune-extra-tunes.xml`
- **Purpose:** Output fixture validating `<cputune>/<cachetune>` serialization with multiple L3 cache entries for one vCPU set (`0-1`).
- **Key config/symbols:** `<cache id='0' type='code' size='7680'/>` and `<cache id='1' type='data' size='3840'/>`; explicit `level='3'`, `unit='KiB'`.
- **Dependencies:** QEMU domain schema support for cache QoS tuning; host CPU/RDT capabilities if applied at runtime.
- **Integration role / risks / study notes:** Guards parser/formatter behavior for non-`both` cache types and multi-entry tune blocks; risk is backend capability mismatch or invalid cache IDs/sizes not caught by XML-only tests.

### `chardev-reconnect.xml`
- **Purpose:** Fixture for chardev reconnect policy encoding on TCP/UNIX channels.
- **Key config/symbols:** `<reconnect enabled='yes' timeout='10'/>` under TCP source; `<reconnect enabled='no'/>` for UNIX source.
- **Dependencies:** `virtio-serial` controller, channel devices, source mode `connect`.
- **Integration role / risks / study notes:** Verifies reconnect subelement placement and defaults; risk is behavioral drift between XML intent and QEMU reconnect semantics (especially timeout handling).

### `chardev-tcp.xml`
- **Purpose:** Tests TCP channel variants (connect vs bind) in domain XML output.
- **Key config/symbols:** Three `<channel type='tcp'>` entries targeting `test1..test3`; two `mode='connect'`, one `mode='bind'`.
- **Dependencies:** Virtio channel infrastructure and TCP chardev backend.
- **Integration role / risks / study notes:** Ensures multiple TCP channels serialize independently; risk of endpoint collisions (`service='5678'` reused) in real deployments.

### `chardev-udp.xml`
- **Purpose:** Exercises UDP channel syntax permutations with one or two `<source>` elements.
- **Key config/symbols:** Mix of bind/connect sources, optional `host`, distinct target names `test1..test6`.
- **Dependencies:** UDP chardev support in libvirt/QEMU and virtio-serial channels.
- **Integration role / risks / study notes:** Important for canonicalization of dual-source UDP definitions; risk is ambiguity in source ordering/meaning if parser normalization changes.

### `chardev-unix.xml`
- **Purpose:** Cross-device UNIX socket chardev fixture (channel, smartcard, redirdev, rng backend).
- **Key config/symbols:** `smartcard mode='passthrough' type='unix'`, `redirdev type='unix'`, `rng backend model='egd' type='unix'`, and UNIX virtio channels.
- **Dependencies:** `virtio-serial`, `ccid`, USB controllers, UNIX domain socket paths.
- **Integration role / risks / study notes:** Validates reuse of UNIX source schema across device classes; risk is per-device capability differences masked by identical XML shape.

### `cputune.xml`
- **Purpose:** Comprehensive CPU scheduling/pinning fixture for `<cputune>`.
- **Key config/symbols:** `shares/period/quota`, `vcpupin`, `emulatorpin`, `emulatorsched`, per-vCPU `vcpusched`, per-IOThread `iothreadsched` with mixed schedulers (`fifo`, `idle`, `batch`, `rr`).
- **Dependencies:** 4 vCPUs + 4 IOThreads; host scheduler/cgroup features.
- **Integration role / risks / study notes:** Regression anchor for rich cputune formatting; runtime risk includes invalid priority/scheduler combos on unsupported hosts.

### `disk-hyperv-physical.xml`
- **Purpose:** Hyper-V domain fixture for physical/block disk addressing.
- **Key config/symbols:** `<domain type='hyperv'>`, `<disk type='block'>`, `<source dev='2'/>`, SCSI target/address tuple.
- **Dependencies:** Hyper-V driver path and SCSI controller.
- **Integration role / risks / study notes:** Ensures Hyper-V-specific block source serialization; risk is host-specific interpretation of numeric `dev='2'`.

### `disk-hyperv-virtual.xml`
- **Purpose:** Hyper-V fixture for virtual VHDX file-backed disk.
- **Key config/symbols:** `<disk type='file'>`, Windows path `X:\test_disk-hyperv.vhdx`, SCSI drive address.
- **Dependencies:** Hyper-V file-backed storage support.
- **Integration role / risks / study notes:** Complements physical-disk case; risk is path escaping/normalization differences on non-Windows environments.

### `disk-nvme.xml`
- **Purpose:** NVMe disk/controller mapping fixture with explicit namespaces and serials.
- **Key config/symbols:** Targets `nvme0n1` and `nvme3n2`; multiple `<controller type='nvme' index='...'>`; disk/controller serial linkage (`abcdefgh`).
- **Dependencies:** QEMU NVMe bus/controller model and libvirt NVMe XML support.
- **Integration role / risks / study notes:** Validates controller indexing/addressing and serial fields; risk is inconsistent controller-index vs target naming assumptions.

### `disk-virtio.xml`
- **Purpose:** Mixed storage bus fixture (IDE + virtio) including CDROM and file/block sources.
- **Key config/symbols:** IDE disks (`hda`, `hdc` with `<readonly/>`) plus virtio disks (`vda`, `vdb`).
- **Dependencies:** IDE and virtio block backends, emulator path for i386.
- **Integration role / risks / study notes:** Ensures heterogeneous disk layouts serialize correctly; risk in boot-order/device naming side effects when mixed buses are used.

### `graphics-listen-back-compat.xml`
- **Purpose:** Backward-compat VNC listen fixture using both attribute and nested `<listen>`.
- **Key config/symbols:** `graphics type='vnc' ... listen='192.168.123.123'` plus `<listen type='address' address='192.168.123.123'/>`.
- **Dependencies:** VNC graphics schema and legacy listen attribute handling.
- **Integration role / risks / study notes:** Regression target for compatibility normalization; risk is duplicate-source precedence bugs.

### `graphics-listen-network2.xml`
- **Purpose:** Fixture for multi-listen VNC config (address + libvirt network reference).
- **Key config/symbols:** top-level `listen='1.2.3.4'`, nested `<listen type='address'...>` and `<listen type='network' network='Bobsnetwork'/>`.
- **Dependencies:** Network object resolution in libvirt plus VNC backend.
- **Integration role / risks / study notes:** Tests coexistence of explicit IP and network-based listen; runtime risk if network name is undefined.

### `graphics-vnc-listen-attr-only.xml`
- **Purpose:** Minimal VNC listen-address case with loopback binding.
- **Key config/symbols:** `listen='127.0.0.1'` and matching `<listen type='address' address='127.0.0.1'/>`.
- **Dependencies:** VNC graphics serialization rules.
- **Integration role / risks / study notes:** Canonical baseline for local-only VNC exposure; risk is redundant attr/element drift if normalizer changes.

### `graphics-vnc-listen-element-minimal.xml`
- **Purpose:** Another minimal listen-element fixture; effectively same normalized result as attr-only variant.
- **Key config/symbols:** Same loopback address config in attr + element form.
- **Dependencies:** Same VNC listen schema path.
- **Integration role / risks / study notes:** Confirms different inputs collapse to same output; risk is accidental fixture duplication obscuring distinct parser paths.

### `graphics-vnc-listen-element-with-address.xml`
- **Purpose:** VNC listen element with explicit address, expected normalized output.
- **Key config/symbols:** Same `127.0.0.1` attribute/element pairing.
- **Dependencies:** VNC listener handling.
- **Integration role / risks / study notes:** Reinforces normalization invariants across source cases; low unique coverage due near-identical output.

### `graphics-vnc-manual-port.xml`
- **Purpose:** Tests VNC config with address-type listen element lacking explicit address value.
- **Key config/symbols:** `<graphics ... port='-1' autoport='yes'>` with `<listen type='address'/>`.
- **Dependencies:** Default listen resolution logic in formatter/parser.
- **Integration role / risks / study notes:** Captures minimal/empty listen subelement behavior; risk is undefined default binding if used literally at runtime.

### `graphics-vnc-minimal.xml`
- **Purpose:** Minimal VNC fixture, same structural form as manual-port output.
- **Key config/symbols:** Autoport VNC plus `<listen type='address'/>` no explicit value.
- **Dependencies:** VNC defaults.
- **Integration role / risks / study notes:** Another normalization checkpoint for sparse listen settings; low differentiation from neighboring fixtures.

### `graphics-vnc-socket-attr-listen-address.xml`
- **Purpose:** VNC-over-UNIX-socket fixture with socket defined in both graphics attr and listen element.
- **Key config/symbols:** `graphics socket='/tmp/vnc.sock'`, `<listen type='socket' socket='/tmp/vnc.sock'/>`.
- **Dependencies:** QEMU VNC UNIX socket support and filesystem path availability.
- **Integration role / risks / study notes:** Validates socket listen canonicalization; risk is path permission/collision runtime issues.

### `graphics-vnc-socket-attr-listen-socket.xml`
- **Purpose:** Duplicate-coverage socket listen fixture (attribute + socket listen).
- **Key config/symbols:** Same `/tmp/vnc.sock` tuple as previous file.
- **Dependencies:** Same VNC socket backend.
- **Integration role / risks / study notes:** Likely maps from distinct input variant to identical normalized output; maintainers should confirm non-redundant source-side coverage.

### `graphics-vnc-socket-listen.xml`
- **Purpose:** Socket-based VNC fixture with guest-name-derived socket path.
- **Key config/symbols:** `/tmp/QEMUGuest1-vnc.sock` in both attr and nested listen.
- **Dependencies:** UNIX socket transport for graphics.
- **Integration role / risks / study notes:** Ensures non-generic path values are preserved; risk around templated path generation assumptions.

### `graphics-vnc-socket.xml`
- **Purpose:** Canonical VNC socket fixture; effectively same output shape as socket-listen variant.
- **Key config/symbols:** Same `/tmp/QEMUGuest1-vnc.sock` attr + listen socket.
- **Dependencies:** Same as other socket VNC tests.
- **Integration role / risks / study notes:** Regression stability for socket mode; potential redundancy should be evaluated against differing input-side tests.

### `memorytune.xml`
- **Purpose:** Fixture for advanced `<memorytune>` under `<cputune>`, including bandwidth nodes and monitors.
- **Key config/symbols:** Multiple `<memorytune vcpus='...'>` blocks, per-node `bandwidth`, and `<monitor vcpus='...'>` entries; coexists with `<cachetune>`.
- **Dependencies:** Host memory bandwidth allocation/monitoring features (e.g., resctrl-like capabilities).
- **Integration role / risks / study notes:** Critical for parser handling of repeated memorytune sections and mixed subelements; risk is overlapping vCPU scopes creating ambiguous effective policy.

### `network-interface-mac-clear.xml`
- **Purpose:** Bridge interface fixture for explicit “zeroed” MAC representation.
- **Key config/symbols:** `<interface type='bridge'>`, `<mac address='52:54:00:00:00:00'/>`, `<source bridge='br0'/>`.
- **Dependencies:** Bridge networking device model in libvirt.
- **Integration role / risks / study notes:** Likely tests MAC clearing/defaulting behavior in canonical output; runtime risk is duplicate/invalid MAC policy depending on network backend rules.

