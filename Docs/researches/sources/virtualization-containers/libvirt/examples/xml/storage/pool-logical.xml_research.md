# Research: sources/virtualization-containers/libvirt/examples/xml/storage/pool-logical.xml

Source group: `group-029565-8f510d18432d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/examples/xml/storage/meson.build`
- **Purpose**: Installs storage XML example files into the packaged examples tree.
- **Important symbols/config**: `install_data([...], install_dir: example_dir / 'xml' / 'storage')`; explicit manifest of pool/volume example filenames.
- **Dependencies**: Meson build system; `example_dir` must be defined by parent Meson scope.
- **Integration role**: Build-time wiring only; ensures docs/examples are available to users/tools after install.
- **Risks**: Missing/renamed XML files will break install step; list is manual, so new examples can be forgotten.
- **Study notes**: This file is the authoritative index of storage example artifacts shipped by libvirt in this subtree.

### `sources/virtualization-containers/libvirt/examples/xml/storage/pool-dir.xml`
- **Purpose**: Minimal directory-backed storage pool definition.
- **Important symbols/config**: `<pool type="dir">`, `<name>virtimages</name>`, target path `/var/lib/virt/images`.
- **Dependencies**: Host filesystem path existence/permissions; libvirt storage driver for `dir`.
- **Integration role**: Baseline pool template for file-based volumes.
- **Risks**: Path collisions with existing pools; insufficient filesystem permissions.
- **Study notes**: Simplest pool form; good reference for schema minimum fields.

### `sources/virtualization-containers/libvirt/examples/xml/storage/pool-fs.xml`
- **Purpose**: Filesystem-based pool using a block device as source.
- **Important symbols/config**: `<pool type="fs">`, `<source><device path="/dev/VolGroup00/VirtImages"/>`, target path, explicit `<permissions>` and SELinux `<label>`.
- **Dependencies**: Backing device availability; mountable filesystem; SELinux policy compatibility.
- **Integration role**: Shows how to model mounted filesystem pools with ownership/mode/label controls.
- **Risks**: Device path hardcoded; SELinux label may be distro/hypervisor-context specific; mode `0700` can block non-root workflows.
- **Study notes**: Useful for understanding security metadata in pool XML.

### `sources/virtualization-containers/libvirt/examples/xml/storage/pool-logical.xml`
- **Purpose**: LVM logical storage pool definition.
- **Important symbols/config**: `<pool type="logical">`, source device `/dev/sda1`, target `/dev/HostVG`, pool name `HostVG`.
- **Dependencies**: LVM stack on host; physical volume and volume group setup.
- **Integration role**: Template for block-level volume provisioning via LVM.
- **Risks**: Example assumes specific disk layout; wrong device selection is destructive in real deployments.
- **Study notes**: Demonstrates logical pool path semantics (VG device namespace).

### `sources/virtualization-containers/libvirt/examples/xml/storage/pool-netfs.xml`
- **Purpose**: Network filesystem (NFS-style) storage pool definition.
- **Important symbols/config**: `<pool type="netfs">`, source host `nfs.example.com`, source dir `/var/lib/virt/images`, target path, permissions/SELinux label.
- **Dependencies**: Network reachability, NFS server export configuration, host mount support.
- **Integration role**: Example for shared remote image storage.
- **Risks**: Hostname placeholder requires replacement; network outages impact VM I/O; security label may not match environment.
- **Study notes**: Captures both remote source metadata and local mount target constraints.

### `sources/virtualization-containers/libvirt/examples/xml/storage/vol-cow.xml`
- **Purpose**: Volume definition using legacy `cow` format.
- **Important symbols/config**: `<volume type="file">`, name `cow.img`, `allocation=0`, `capacity unit="T">1`, target format `cow`.
- **Dependencies**: Storage backend/tooling support for `cow`.
- **Integration role**: Format-specific volume template under a file-backed pool.
- **Risks**: `cow` is uncommon/legacy; sparse allocation can mislead about actual disk consumption.
- **Study notes**: Demonstrates separation of logical capacity vs physical allocation.

### `sources/virtualization-containers/libvirt/examples/xml/storage/vol-qcow.xml`
- **Purpose**: Volume definition for `qcow` format.
- **Important symbols/config**: file volume, `qcow.img`, zero allocation, 1T capacity, `<format type="qcow"/>`.
- **Dependencies**: QEMU/libvirt support for qcow format features.
- **Integration role**: Example of copy-on-write sparse image creation.
- **Risks**: Large virtual capacity with zero preallocation can overcommit host storage.
- **Study notes**: Historical predecessor to qcow2; useful when comparing formats.

### `sources/virtualization-containers/libvirt/examples/xml/storage/vol-qcow2.xml`
- **Purpose**: Volume definition for `qcow2` format.
- **Important symbols/config**: `qcow2.img`, sparse (`allocation=0`), 1T logical capacity, `<format type="qcow2"/>`.
- **Dependencies**: QEMU/libvirt qcow2 handling.
- **Integration role**: Common modern template for feature-rich VM disk images.
- **Risks**: Overcommit risk from sparse provisioning; performance depends on backing storage and qcow2 options (not specified here).
- **Study notes**: Minimal qcow2 example omits advanced options (encryption, backing file, cluster size).

### `sources/virtualization-containers/libvirt/examples/xml/storage/vol-raw.xml`
- **Purpose**: Raw-format file volume with partial preallocation.
- **Important symbols/config**: `raw.img`, `allocation 10M`, `capacity 1000M`, `<format type="raw"/>`.
- **Dependencies**: File-based pool; filesystem space.
- **Integration role**: Demonstrates non-zero initial allocation versus larger final capacity.
- **Risks**: Raw lacks snapshot metadata features of qcow2; mismatch between allocation/capacity still allows overcommit growth.
- **Study notes**: Good contrast with fully sparse examples.

### `sources/virtualization-containers/libvirt/examples/xml/storage/vol-sparse.xml`
- **Purpose**: Explicit sparse raw volume example.
- **Important symbols/config**: `sparse.img`, `allocation=0`, `capacity 1T`, raw format.
- **Dependencies**: Filesystem sparse-file support.
- **Integration role**: Teaches sparse provisioning independent of qcow/qcow2.
- **Risks**: High thin-provisioning risk; runtime failures possible when host filesystem fills.
- **Study notes**: Same raw format as `vol-raw.xml`, different allocation strategy.

### `sources/virtualization-containers/libvirt/examples/xml/storage/vol-vmdk.xml`
- **Purpose**: Volume definition for VMware VMDK-compatible format.
- **Important symbols/config**: `vmdk3.img`, sparse 1T, `<format type="vmdk"/>`.
- **Dependencies**: Hypervisor/toolchain support for vmdk in libvirt stack.
- **Integration role**: Interop-oriented example for non-native disk format.
- **Risks**: Feature/performance differences across VMDK variants; compatibility assumptions not encoded in this minimal XML.
- **Study notes**: Highlights libvirt’s format abstraction across multiple image types.

