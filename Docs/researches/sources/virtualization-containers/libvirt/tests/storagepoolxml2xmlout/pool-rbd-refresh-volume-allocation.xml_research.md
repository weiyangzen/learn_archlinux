# Research: sources/virtualization-containers/libvirt/tests/storagepoolxml2xmlout/pool-rbd-refresh-volume-allocation.xml

Source group: `group-029830-97e5069c5da4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `pool-dir-cow.xml`
- Purpose: Golden output for a `dir` storage pool with COW capability metadata.
- Important config: `<features><cow state='yes'/></features>`, target path `/i/cant/believe/its/not/btrfs`.
- Dependencies: Libvirt storage XML parser/formatter; filesystem backend supporting COW semantics.
- Integration role: Verifies feature-flag preservation in xml2xml output for `dir` pools.
- Risks/study notes: `cow` support is backend-specific; ensure unsupported filesystems fail clearly upstream.

### `pool-dir-naming.xml`
- Purpose: `dir` pool output covering XML-escaped characters in target path.
- Important config: target path contains `&lt;images&gt;`, permissions mode `0700`, SELinux label `some_label_t`.
- Dependencies: XML escaping/serialization logic, SELinux label handling.
- Integration role: Ensures escaping survives round-trip and permissions subtree is retained.
- Risks/study notes: Path escaping bugs can produce invalid paths or diff noise in test baselines.

### `pool-dir.xml`
- Purpose: Baseline `dir` pool output fixture.
- Important config: target `/var/lib/libvirt/images`, permissions mode/label set.
- Dependencies: Generic directory pool schema support.
- Integration role: Reference case for simple directory pool serialization.
- Risks/study notes: Compare against `pool-dir-naming.xml` to isolate escaping-only behavior.

### `pool-disk-device-nopartsep.xml`
- Purpose: `disk` pool output with explicit partition separator behavior.
- Important config: `<device ... part_separator='no'/>`, source format `gpt`.
- Dependencies: Block-device discovery and partition naming rules.
- Integration role: Validates non-default `part_separator` attribute persistence.
- Risks/study notes: Incorrect separator handling can break partition path resolution on multipath devices.

### `pool-disk.xml`
- Purpose: Baseline physical-disk pool output.
- Important config: source device `/dev/sda`, label format `dos`, target `/dev` with root ownership.
- Dependencies: Disk backend, partition table format recognition.
- Integration role: Canonical `disk` pool round-trip fixture.
- Risks/study notes: Format mismatches (`dos` vs actual GPT) can cause runtime probe failures.

### `pool-fs.xml`
- Purpose: Filesystem-backed pool output fixture.
- Important config: source `/dev/sda6`, source format `ext3`, mount target `/mnt`.
- Dependencies: Host mount support and filesystem tooling.
- Integration role: Tests `fs` pool schema serialization including permissions.
- Risks/study notes: FS type strings must stay aligned with mount backend expectations.

### `pool-gluster-sub.xml`
- Purpose: Gluster pool fixture using a subdirectory within a volume.
- Important config: host `localhost`, `<dir path='/sub'/>`, volume name `volume`.
- Dependencies: Gluster client semantics for volume + subdir addressing.
- Integration role: Ensures non-root Gluster dir path survives xml2xml.
- Risks/study notes: Subpath handling differences can alter final mount URI behavior.

### `pool-gluster.xml`
- Purpose: Baseline Gluster storage pool output.
- Important config: host `localhost`, `<dir path='/'/>`, volume `volume`.
- Dependencies: Gluster backend support in libvirt.
- Integration role: Reference fixture for root-volume path behavior.
- Risks/study notes: Compare with `pool-gluster-sub.xml` for path normalization edge cases.

### `pool-iscsi-auth.xml`
- Purpose: iSCSI pool with CHAP authentication.
- Important config: host/device target, `<auth type='chap' username='admin'>`, secret UUID.
- Dependencies: iSCSI discovery/login stack and libvirt secret management.
- Integration role: Verifies auth subtree and target permissions are emitted correctly.
- Risks/study notes: Secret UUID linkage is critical; broken mapping causes login failures.

### `pool-iscsi-direct-auth.xml`
- Purpose: `iscsi-direct` pool with initiator IQN and CHAP auth.
- Important config: device IQN path, `<initiator><iqn .../></initiator>`, CHAP secret UUID.
- Dependencies: Direct iSCSI transport support, initiator identity config.
- Integration role: Tests richer direct-iSCSI schema (initiator + auth).
- Risks/study notes: Initiator/auth mismatches are common deployment failure points.

### `pool-iscsi-direct.xml`
- Purpose: Baseline `iscsi-direct` pool without auth.
- Important config: host, target IQN device path, initiator IQN.
- Dependencies: Direct iSCSI path handling.
- Integration role: Control case for `iscsi-direct` serialization without CHAP block.
- Risks/study notes: Useful diff pair with `pool-iscsi-direct-auth.xml`.

### `pool-iscsi-multiiqn.xml`
- Purpose: iSCSI pool variant with explicit initiator IQN.
- Important config: source host/device plus `<initiator><iqn name='initiator0'/>`.
- Dependencies: iSCSI initiator naming support.
- Integration role: Ensures initiator element round-trips for `iscsi` pool type.
- Risks/study notes: Filename implies multi-IQN scenarios; this fixture captures one explicit initiator entry.

### `pool-iscsi-vendor-product.xml`
- Purpose: iSCSI pool with optional vendor/product filters plus CHAP.
- Important config: `<vendor name='test-vendor'/>`, `<product name='test-product'/>`.
- Dependencies: SCSI identification metadata matching.
- Integration role: Tests optional hardware-identification fields in source block.
- Risks/study notes: Overly strict vendor/product matching can hide usable LUNs.

### `pool-iscsi.xml`
- Purpose: Baseline iSCSI pool fixture.
- Important config: host `iscsi.example.com`, device `demo-target`, target `/dev/disk/by-path`.
- Dependencies: Standard iSCSI discovery backend.
- Integration role: Canonical no-auth/no-initiator iSCSI output.
- Risks/study notes: Serves as minimal comparator for auth and vendor/product variants.

### `pool-logical-create.xml`
- Purpose: LVM logical pool with explicit PV devices for creation flow.
- Important config: multiple `<device path='/dev/sdbN'/>`, VG name `HostVG`, format `lvm2`.
- Dependencies: LVM userspace tooling and PV/VG metadata operations.
- Integration role: Validates multi-device source representation for `logical` pools.
- Risks/study notes: Device ordering and existence affect reproducibility in live environments.

### `pool-logical-noname.xml`
- Purpose: Logical pool variant using pool/source name `zily`.
- Important config: source has `<name>zily</name>` and `lvm2` format, no source devices listed.
- Dependencies: Existing VG discovery by name.
- Integration role: Tests name-only `logical` source serialization.
- Risks/study notes: Missing device hints shifts responsibility to host VG discovery.

### `pool-logical-nopath.xml`
- Purpose: Logical pool fixture variant named `nopath` (output includes canonical target path).
- Important config: same multi-device `HostVG` source, target `/dev/HostVG`.
- Dependencies: LVM backend normalization.
- Integration role: Confirms expected canonical output despite variant scenario.
- Risks/study notes: Name suggests an input-edge case; output stability is the key check here.

### `pool-logical.xml`
- Purpose: Baseline logical (LVM) pool fixture.
- Important config: source VG name `HostVG`, format `lvm2`, target `/dev/HostVG`.
- Dependencies: LVM VG addressing by name.
- Integration role: Control case for logical pool round-trip.
- Risks/study notes: Compare with `-create` and `-noname` to map optional source fields.

### `pool-mpath.xml`
- Purpose: Multipath pool baseline fixture.
- Important config: type `mpath`, empty source, target `/dev/mapper`.
- Dependencies: Device-mapper multipath stack on host.
- Integration role: Verifies minimal valid `mpath` schema emission.
- Risks/study notes: Empty source means discovery is host-driven; environment variance is high.

### `pool-netfs-auto.xml`
- Purpose: Network FS pool using auto format detection.
- Important config: host `localhost`, export dir path, `<format type='auto'/>`.
- Dependencies: Mount helper behavior for protocol autodetection.
- Integration role: Tests preservation of `auto` format token.
- Risks/study notes: Auto detection can be ambiguous across distros/helpers.

### `pool-netfs-cifs.xml`
- Purpose: NetFS pool for CIFS/Samba shares.
- Important config: host `example.com`, dir `samba_share`, format `cifs`, target `/mnt/cifs`.
- Dependencies: CIFS client stack and credentials/mount options (not shown here).
- Integration role: Ensures non-NFS netfs format serialization.
- Risks/study notes: CIFS often needs extra auth/options not represented in this minimal fixture.

### `pool-netfs-gluster.xml`
- Purpose: NetFS pool using `glusterfs` format.
- Important config: host `example.com`, dir `/volume`, format `glusterfs`, target `/mnt/gluster`.
- Dependencies: GlusterFS client via netfs pathway.
- Integration role: Verifies netfs schema handles glusterfs format string.
- Risks/study notes: Distinct from `type='gluster'`; useful for backend-path comparison tests.

### `pool-netfs-ns-mountopts.xml`
- Purpose: NetFS pool exercising namespaced extension elements.
- Important config: `xmlns:fs=.../fs/1.0`, `<protocol ver='3'/>`, `fs:mount_opts` with `sync` and `lazytime`.
- Dependencies: Namespace-aware parser/formatter and extension schema handling.
- Integration role: Critical regression guard for custom namespaced options in xml2xml.
- Risks/study notes: Namespace loss/reordering is a common serializer bug class.

### `pool-netfs-protocol-ver.xml`
- Purpose: NetFS fixture with explicit protocol version.
- Important config: format `nfs`, `<protocol ver='4.1'/>`.
- Dependencies: NFS version negotiation semantics.
- Integration role: Ensures protocol version attribute is retained.
- Risks/study notes: Version formatting must remain exact (`4.1` vs `4`).

### `pool-netfs-slash.xml`
- Purpose: NetFS variant focused on path-slash behavior (per filename).
- Important config: standard NFS source and `/mnt` target.
- Dependencies: Path normalization logic.
- Integration role: Companion case to baseline netfs output for slash-related normalization checks.
- Risks/study notes: Subtle slash canonicalization differences can break URI/path comparisons.

### `pool-netfs.xml`
- Purpose: Baseline NFS netfs pool fixture.
- Important config: host `localhost`, source dir `/var/lib/libvirt/images`, format `nfs`.
- Dependencies: NFS mount backend and standard netfs schema.
- Integration role: Canonical reference for netfs round-trip.
- Risks/study notes: Use as anchor when evaluating `auto`, protocol, and namespace variants.

### `pool-rbd-ipv6.xml`
- Purpose: Ceph RBD pool with mixed monitor endpoints including IPv6.
- Important config: multiple `<host ... port='...'>`, one IPv6 host literal, auth type `ceph`.
- Dependencies: Ceph monitor address parsing, libvirt secret integration.
- Integration role: Verifies multi-host and IPv6 serialization correctness.
- Risks/study notes: IPv6 formatting/parsing regressions can silently break monitor connectivity.

### `pool-rbd-ns-configopts.xml`
- Purpose: RBD pool with namespaced Ceph config options extension.
- Important config: `xmlns:rbd=.../rbd/1.0`, `rbd:config_opts` options with name/value pairs.
- Dependencies: Namespace extension handling and Ceph option pass-through.
- Integration role: Regression guard for preserving extension blocks outside core schema.
- Risks/study notes: Option ordering/name stability may matter for deterministic tests.

### `pool-rbd-refresh-volume-allocation.xml`
- Purpose: RBD pool with refresh policy for volume allocation reporting.
- Important config: `<refresh><volume allocation='capacity'/></refresh>`.
- Dependencies: Refresh subsystem and volume metadata retrieval behavior.
- Integration role: Ensures refresh subtree is serialized for RBD pools.
- Risks/study notes: Allocation policy changes can impact management/UI expectations.

### `pool-rbd.xml`
- Purpose: Baseline Ceph RBD pool fixture.
- Important config: monitor hosts/ports, pool name `rbd`, `ceph` auth with secret UUID.
- Dependencies: Ceph client stack and secret management.
- Integration role: Canonical RBD output for comparisons against IPv6/ns/refresh variants.
- Risks/study notes: Secret reference validity is a key runtime dependency not validated by XML alone.

### `pool-scsi-type-fc-host-managed.xml`
- Purpose: SCSI pool using FC host adapter with managed lifecycle flag.
- Important config: adapter `type='fc_host'`, parent `scsi_host5`, `managed='yes'`, WWNN/WWPN.
- Dependencies: FC HBA enumeration and managed vHBA operations.
- Integration role: Tests managed attribute retention for FC adapter form.
- Risks/study notes: Managed mode can trigger host-side reconfiguration; needs strict validation.

### `pool-scsi-type-fc-host.xml`
- Purpose: SCSI pool using FC host adapter without managed flag.
- Important config: FC adapter with parent + WWNN/WWPN.
- Dependencies: FC transport identification.
- Integration role: Control case for FC adapter serialization.
- Risks/study notes: Compare with `-managed` to isolate lifecycle-control field behavior.

### `pool-scsi-type-scsi-host-stable.xml`
- Purpose: SCSI pool using stable parent-address descriptor.
- Important config: `<parentaddr unique_id='5'>` plus PCI address tuple.
- Dependencies: Stable host adapter identification logic.
- Integration role: Verifies structured address-based adapter identity representation.
- Risks/study notes: Stable IDs are important across reboots where `hostN` names can drift.

### `pool-scsi-type-scsi-host.xml`
- Purpose: SCSI pool with classic host adapter naming.
- Important config: `<adapter type='scsi_host' name='host0'/>`.
- Dependencies: Kernel-exposed `hostN` naming.
- Integration role: Baseline scsi_host adapter form.
- Risks/study notes: `host0` style identifiers are less stable than address-based form.

### `pool-scsi.xml`
- Purpose: Baseline SCSI pool fixture (same adapter style as `type-scsi-host`).
- Important config: adapter `scsi_host name='host0'`, target `/dev/disk/by-path`.
- Dependencies: SCSI subsystem and by-path udev naming.
- Integration role: Canonical SCSI round-trip reference.
- Risks/study notes: Fixture overlap with `pool-scsi-type-scsi-host.xml` suggests alias/compat coverage.

### `pool-vstorage.xml`
- Purpose: Virtuozzo/vstorage pool fixture.
- Important config: source cluster name `vzstorage-cluster`, target mount `/mnt/vstorage_cluster`.
- Dependencies: vstorage backend support in libvirt.
- Integration role: Ensures non-mainstream pool type schema remains covered.
- Risks/study notes: Backend availability is environment-specific; tests mainly protect XML handling.

### `pool-zfs-sourcedev.xml`
- Purpose: ZFS pool variant with explicit source device.
- Important config: `<device path='/dev/ada1'/>`, source name `testpool`, target `/dev/zvol/testpool`.
- Dependencies: ZFS tooling and platform device naming (notably BSD-style `ada1`).
- Integration role: Tests optional device element in `zfs` source.
- Risks/study notes: Cross-platform device name differences can affect real deployment portability.

### `pool-zfs.xml`
- Purpose: Baseline ZFS pool fixture.
- Important config: source name `testpool`, target zvol path `/dev/zvol/testpool`.
- Dependencies: ZFS pool/zvol management.
- Integration role: Canonical ZFS round-trip output.
- Risks/study notes: Compare with `-sourcedev` to isolate optional device declaration behavior.

