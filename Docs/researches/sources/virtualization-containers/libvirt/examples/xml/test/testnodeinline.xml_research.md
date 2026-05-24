# Research: sources/virtualization-containers/libvirt/examples/xml/test/testnodeinline.xml

Source group: `group-029566-625f90472507`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/examples/xml/test/meson.build`
- **Purpose**: Installs test XML fixtures into `example_dir/xml/test` as packaged examples.
- **Important symbols/config**: `install_data([...], install_dir: example_dir / 'xml' / 'test')`; explicit fixture list drives what ships.
- **Dependencies**: Meson build system and `example_dir` defined by parent build files.
- **Integration role**: Build-time glue between source fixtures and runtime/documentation usage.
- **Risks**: `testdomfc5.xml` and `testnode.xml` are not listed here, so they may be excluded from installed examples despite being part of the test set.
- **Study notes**: Compare listed files vs actual directory to detect packaging drift.

### `sources/virtualization-containers/libvirt/examples/xml/test/testdev.xml`
- **Purpose**: Mock node device definition for libvirt `test` backend.
- **Important symbols/config**: `<device>`, `<capability type='system'>`, hardware metadata (`vendor`, `serial`, `uuid`) and firmware metadata.
- **Dependencies**: Consumed by test driver via node manifest (`testnode.xml`) or inline node config.
- **Integration role**: Provides deterministic host-device identity for API/unit tests touching node device enumeration/info.
- **Risks**: Fixed UUID/serial can collide if reused in multi-fixture contexts.
- **Study notes**: Useful reference for minimal `system` capability shape.

### `sources/virtualization-containers/libvirt/examples/xml/test/testdomfc4.xml`
- **Purpose**: Paravirtualized Xen-style test domain fixture (`type='test'`, guest name `fc4`).
- **Important symbols/config**: `<os><type>xen</type>`, kernel/initrd/root/cmdline boot path; memory/currentMemory split; explicit `iothreads` + `iothreadids`; bridged NIC; file-backed disk.
- **Dependencies**: Referenced by `testnode.xml`; interpreted by libvirt domain XML parser/test driver.
- **Integration role**: Exercises older Xen/PV and console/network/disk parsing paths.
- **Risks**: Historic paths (`/boot/...`, `/u/fc4.img`) are non-portable placeholders; may mislead as runnable config.
- **Study notes**: Good sample for iothread ID mapping and PV boot fields.

### `sources/virtualization-containers/libvirt/examples/xml/test/testdomfc5.xml`
- **Purpose**: HVM-style test domain fixture with richer device matrix.
- **Important symbols/config**: Custom CPU topology; HVM loader + DTB; lifecycle actions; mixed disks (file, block cdrom, floppy, SCSI LUN with `rawio='yes'`); VNC graphics.
- **Dependencies**: Referenced by `testnode.xml` and mirrored in inline node fixture.
- **Integration role**: Broad coverage fixture for parser/formatter behavior across CPU, storage bus/device types, and graphics.
- **Risks**: Contains deprecated-looking model name (`Deprecated-Test`), hardcoded host device paths, and privileged/raw I/O semantics not suitable for real deployment.
- **Study notes**: Strong reference for multi-disk-type XML combinations.

### `sources/virtualization-containers/libvirt/examples/xml/test/testdomfv0.xml`
- **Purpose**: HVM test domain fixture (`fv0`) with blkio tuning example.
- **Important symbols/config**: Xen HVM boot/emulator, bridge NIC, file-backed disk/cdrom/floppy, VNC, plus `<blkiotune>` with global and per-device limits.
- **Dependencies**: Referenced by `testnode.xml`; also embedded in `testnodeinline.xml`.
- **Integration role**: Validates block I/O tuning schema and basic HVM guest device parsing.
- **Risks**: Device path in `<blkiotune><device><path>/dev/hda</path>` may not match modern host naming conventions.
- **Study notes**: Key example for blkio QoS fields (`read/write_bytes_sec`, `read/write_iops_sec`).

### `sources/virtualization-containers/libvirt/examples/xml/test/testnetdef.xml`
- **Purpose**: Default virtual network definition fixture.
- **Important symbols/config**: Network name/UUID, bridge `brdefault`, `<forward dev='eth0'/>`, DHCP range on `192.168.122.0/24`.
- **Dependencies**: Referenced by `testnode.xml` and inline equivalent.
- **Integration role**: Covers routed/forwarded network config parsing with DHCP setup.
- **Risks**: Uses conventional but hardcoded interface name `eth0`; modern systems may use different naming.
- **Study notes**: Baseline for “default NAT-like network” style definitions in libvirt examples.

### `sources/virtualization-containers/libvirt/examples/xml/test/testnetpriv.xml`
- **Purpose**: Private virtual network fixture without explicit forward rule.
- **Important symbols/config**: Bridge `brpriv`, DHCP subnet `192.168.124.0/24`.
- **Dependencies**: Referenced by `testnode.xml` and inline node fixture.
- **Integration role**: Contrasts with `testnetdef.xml` to test isolated/private network definitions.
- **Risks**: Assumed bridge names and static UUID values are fixture-specific.
- **Study notes**: Minimal private network example with DHCP only.

### `sources/virtualization-containers/libvirt/examples/xml/test/testnode.xml`
- **Purpose**: Top-level manifest for libvirt `test://` backend; composes domain/network/pool/device fixtures via file references.
- **Important symbols/config**: `<domain file=...>`, `<network file=...>`, `<pool file=...><volume file=.../>`; synthetic host CPU/memory (`mhz`, sockets/cores/threads, total memory).
- **Dependencies**: Depends on sibling XML files being present and readable by relative path.
- **Integration role**: Entry point for deterministic mock environment (`virsh -c test://... nodeinfo` usage shown in comment).
- **Risks**: Relative path coupling is brittle if fixture set is moved; mismatch with installed-file list can break packaged usage.
- **Study notes**: Core file to understand fixture graph and what APIs can be exercised in test mode.

### `sources/virtualization-containers/libvirt/examples/xml/test/testnodeinline.xml`
- **Purpose**: Self-contained inline variant of `testnode.xml` with embedded domains/networks/device/pool/volume.
- **Important symbols/config**: Multiple `<domain type="test">` entries; `xmlns:test` extension and `<test:runstate>3</test:runstate>` (paused); embedded network/device/pool/volume and host CPU/memory.
- **Dependencies**: Only libvirt parser/test-driver support; no external fixture file references needed.
- **Integration role**: Useful for single-file tests and parser coverage including namespaced test extensions.
- **Risks**: Duplication of data from split fixtures can drift; comment includes typo and older `virsh -connect` style text; mixed quote styles may reduce readability.
- **Study notes**: Best artifact for end-to-end schema scanning because all object types are visible in one document.

### `sources/virtualization-containers/libvirt/examples/xml/test/testpool.xml`
- **Purpose**: Directory-backed storage pool fixture.
- **Important symbols/config**: `<pool type='dir'>`, capacity/allocation/available, target path `/default-pool`, POSIX permission block (`mode`, `owner`, `group`).
- **Dependencies**: Referenced by `testnode.xml`; volume linked separately via `testvol.xml`.
- **Integration role**: Exercises storage-pool metadata parsing and permission modeling.
- **Risks**: Numeric owner/group are environment-specific placeholders.
- **Study notes**: Minimal pool example before adding inline volumes.

### `sources/virtualization-containers/libvirt/examples/xml/test/testvol.xml`
- **Purpose**: Storage volume fixture used under the test pool.
- **Important symbols/config**: `<volume>`, name, capacity/allocation, empty `<target/>`.
- **Dependencies**: Attached from `testnode.xml` inside `<pool ...><volume file='testvol.xml'/>`.
- **Integration role**: Provides simple volume object for storage API test coverage.
- **Risks**: Empty `<target/>` keeps it generic but omits path/format details some tools expect.
- **Study notes**: Deliberately minimal volume schema sample for parser behavior rather than real provisioning.

