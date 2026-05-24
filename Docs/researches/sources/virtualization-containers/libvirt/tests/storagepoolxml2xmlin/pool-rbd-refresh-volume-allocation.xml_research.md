# Research: sources/virtualization-containers/libvirt/tests/storagepoolxml2xmlin/pool-rbd-refresh-volume-allocation.xml

Source group: `group-029829-fdcc37de008c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `pool-dir-cow.xml`
- Purpose: Fixture for a `dir` storage pool enabling copy-on-write feature parsing.
- Important symbols/configuration: `<features><cow state="yes"/></features>`, target path `/i/cant/believe/its/not/btrfs`.
- Dependencies: Libvirt storage pool XML parser/formatter support for `dir` pools and optional `features`.
- Integration role: Validates round-trip handling of `cow` feature state in `storagepoolxml2xml` tests.
- Risks: `cow` semantics are backend/filesystem-sensitive; parser may accept XML even if runtime backend cannot honor COW.
- Study notes: Compare with plain `pool-dir.xml` to isolate impact of `<features>` block.

### `pool-dir-naming.xml`
- Purpose: Tests path/name escaping and normalization behavior for `dir` pools.
- Important symbols/configuration: Encoded path `///var/////lib/libvirt/&lt;images&gt;//`, permissions with `owner/group=-1`, SELinux label.
- Dependencies: XML escaping, path canonicalization logic, permission field handling.
- Integration role: Ensures serializer preserves/normalizes unusual path text and special owner/group sentinel values.
- Risks: Over-normalization could alter intended literal path text (`<images>`), under-normalization could keep invalid path forms.
- Study notes: Useful pair with `pool-dir.xml` to see how literal `<`/`>` differ from normal path tokens.

### `pool-dir.xml`
- Purpose: Baseline `dir` pool fixture with standard fields.
- Important symbols/configuration: Path with redundant slashes `///var/////lib/libvirt/images//`; permissions `0700`, `owner/group=-1`, label.
- Dependencies: Core `dir` pool schema and parser defaults.
- Integration role: Reference case for normalization tests across variants.
- Risks: Slash collapsing behavior differences can cause golden-file drift.
- Study notes: Treat as control sample for `pool-dir-*` edge cases.

### `pool-disk-device-nopartsep.xml`
- Purpose: Tests `disk` pool source device option `part_separator='no'`.
- Important symbols/configuration: `<device path='/dev/mapper/mpatha' part_separator='no'/>`, format `gpt`.
- Dependencies: Disk backend partition naming rules and parser support for `part_separator`.
- Integration role: Verifies XML I/O for multipath-like device naming without partition separator insertion.
- Risks: Misinterpreting `part_separator` may generate wrong partition device paths.
- Study notes: Compare with regular `pool-disk.xml` where free extents and permissions are present.

### `pool-disk.xml`
- Purpose: Full `disk` pool example including capacity accounting and free extents.
- Important symbols/configuration: `<freeExtent start='...' end='...'>` entries, `format type='dos'`, target `/dev`.
- Dependencies: Disk discovery metadata model and unit defaults (implicit bytes if unspecified here).
- Integration role: Exercises parser for extent lists and permission blocks.
- Risks: Extent boundaries are sensitive to off-by-one/unit interpretation.
- Study notes: Good fixture for testing preservation of detailed discovered metadata.

### `pool-fs.xml`
- Purpose: Local filesystem-backed pool using block device and FS type.
- Important symbols/configuration: `type='fs'`, source device `/dev/sda6`, format `ext3`, mount target `/mnt`.
- Dependencies: FS pool backend and mount workflow semantics.
- Integration role: Baseline for fs-type pools with explicit source format.
- Risks: Runtime mount behavior depends on host FS support; XML may validate but fail operationally.
- Study notes: Contrast with `netfs` pools to separate local vs network filesystem handling.

### `pool-gluster-sub.xml`
- Purpose: Gluster pool fixture with subdirectory selection.
- Important symbols/configuration: `<dir path='/sub'/>` inside source with volume name and host.
- Dependencies: Gluster backend source schema (`name`, `host`, optional subdir).
- Integration role: Verifies optional `<dir>` round-trip for gluster pools.
- Risks: Subdir path normalization may differ (leading slash expectations).
- Study notes: Compare directly with `pool-gluster.xml` (no `<dir>`).

### `pool-gluster.xml`
- Purpose: Minimal gluster storage pool fixture.
- Important symbols/configuration: `type='gluster'`, source volume `volume`, host `localhost`.
- Dependencies: Gluster source parser.
- Integration role: Control case for gluster pool XML without subpath extensions.
- Risks: Missing target section means consumers must rely on backend defaults.
- Study notes: Baseline for gluster variants adding optional fields.

### `pool-iscsi-auth.xml`
- Purpose: iSCSI pool with CHAP authentication.
- Important symbols/configuration: `<auth type='chap' username='admin'><secret uuid='...'/></auth>`, target `/dev/disk/by-path`.
- Dependencies: iSCSI discovery schema, secret lookup by UUID.
- Integration role: Tests auth block placement and serialization for iSCSI pools.
- Risks: Secret UUID references external secret objects; invalid linkage breaks runtime login.
- Study notes: Pair with non-auth `pool-iscsi.xml` for delta-focused tests.

### `pool-iscsi-direct-auth.xml`
- Purpose: `iscsi-direct` pool with explicit initiator IQN and CHAP auth.
- Important symbols/configuration: source `host`, target IQN-like `device path`, `<initiator><iqn .../></initiator>`, auth secret UUID.
- Dependencies: `iscsi-direct` backend schema (distinct from classic `iscsi` pool).
- Integration role: Validates combined initiator + auth parsing for direct mode.
- Risks: Misrouting between `iscsi` and `iscsi-direct` schemas can drop fields.
- Study notes: Compare with `pool-iscsi-direct.xml` to isolate auth contribution.

### `pool-iscsi-direct.xml`
- Purpose: Minimal authenticated-disabled `iscsi-direct` pool.
- Important symbols/configuration: initiator IQN present; no `<auth>`.
- Dependencies: `iscsi-direct` parser, initiator subelement support.
- Integration role: Control case for direct iSCSI without credential material.
- Risks: Implementations may incorrectly assume auth required.
- Study notes: Useful baseline for optional element presence checks.

### `pool-iscsi-multiiqn.xml`
- Purpose: iSCSI pool testing initiator IQN representation.
- Important symbols/configuration: `<initiator><iqn name='initiator0'/></initiator>`.
- Dependencies: iSCSI source schema with optional initiator identity.
- Integration role: Ensures initiator section is preserved in classic `iscsi` pools.
- Risks: Name `multiiqn` suggests broader IQN scenarios; fixture only shows one IQN, so coverage may be narrower than filename implies.
- Study notes: Check neighboring tests for actual multi-IQN negative/validation behavior.

### `pool-iscsi-vendor-product.xml`
- Purpose: iSCSI pool including vendor/product filters plus auth.
- Important symbols/configuration: `<vendor name='test-vendor'/>`, `<product name='test-product'/>`, CHAP auth.
- Dependencies: iSCSI source parser extensions for device identification metadata.
- Integration role: Confirms optional vendor/product tags survive XML transformations.
- Risks: Vendor/product may be ignored by backend logic even if XML parses.
- Study notes: Combine with `pool-iscsi-auth.xml` to separate auth vs identification metadata.

### `pool-iscsi.xml`
- Purpose: Baseline iSCSI pool fixture.
- Important symbols/configuration: source host + device target name, target path `/dev/disk/by-path`, permissions.
- Dependencies: Core iSCSI pool schema.
- Integration role: Reference case for iSCSI variants (auth, vendor/product, initiator).
- Risks: Minimal source info may depend on environment-specific discovery behavior.
- Study notes: Use as canonical “no extras” fixture.

### `pool-logical-create.xml`
- Purpose: Logical (LVM) pool creation-style input listing PV devices.
- Important symbols/configuration: multiple `<device path="/dev/sdb*"/>`, target path intentionally invalid-looking.
- Dependencies: Logical pool parser and device-list handling.
- Integration role: Tests acceptance/round-trip of create-time source device sets.
- Risks: Target path `/invalid/nonexistent/path` may be intentionally non-runtime; avoid assuming operational validity in tests.
- Study notes: Distinct from `pool-logical.xml` which references existing VG by name.

### `pool-logical-noname.xml`
- Purpose: Logical pool fixture missing top-level `<name>`.
- Important symbols/configuration: top-level `uuid/capacity/...` present; source has `<name>zily</name>` and `format lvm2`.
- Dependencies: Validation rules for required top-level pool name.
- Integration role: Likely negative or edge-case parse test around missing required identifiers.
- Risks: Ambiguity between pool name and source VG name could mask validation bugs.
- Study notes: Check expected test outcome (accept/reject/normalize) in corresponding expected-output set.

### `pool-logical-nopath.xml`
- Purpose: Logical pool fixture missing `<target><path>`.
- Important symbols/configuration: device list present; permissions present without path.
- Dependencies: Validation/defaulting behavior for target path in logical pools.
- Integration role: Edge-case fixture for incomplete target configuration.
- Risks: Backend may require `/dev/<VG>`; omission can trigger parse or runtime failures.
- Study notes: Compare with `pool-logical.xml` and `pool-logical-create.xml` to map required vs optional target fields.

### `pool-logical.xml`
- Purpose: Standard LVM logical pool definition.
- Important symbols/configuration: source `<name>HostVG</name>`, `format lvm2`, target `/dev/HostVG`.
- Dependencies: LVM metadata conventions and logical pool schema.
- Integration role: Baseline fixture for logical pool round-trip behavior.
- Risks: Name/path coupling (`HostVG` in two places) can drift if normalization changes one side.
- Study notes: Good control for logical variants missing fields.

### `pool-mpath.xml`
- Purpose: Multipath device pool fixture.
- Important symbols/configuration: `type="mpath"`, target `/dev/mapper`, standard permissions.
- Dependencies: Multipath backend schema; little/no source section expected.
- Integration role: Ensures minimal `mpath` form is accepted and serialized.
- Risks: Runtime availability depends on host multipath setup; XML alone not sufficient.
- Study notes: Useful contrast against `disk` pool using `/dev/mapper/...` source devices.

### `pool-netfs-auto.xml`
- Purpose: `netfs` pool without explicit format/protocol (auto-detection path).
- Important symbols/configuration: source host + dir only.
- Dependencies: Netfs backend default format inference.
- Integration role: Exercises omitted optional format handling.
- Risks: Auto-detection may vary by backend/environment, reducing deterministic runtime behavior.
- Study notes: Compare with explicit `nfs`, `cifs`, `glusterfs` fixtures.

### `pool-netfs-cifs.xml`
- Purpose: `netfs` pool explicitly configured for CIFS.
- Important symbols/configuration: `<format type='cifs'/>`, dir `samba_share`, target `/mnt/cifs`.
- Dependencies: CIFS mount option support through netfs pool backend.
- Integration role: Validates non-NFS netfs format parsing.
- Risks: Relative-looking share path semantics may differ from absolute NFS-style paths.
- Study notes: Good format-branch coverage alongside nfs/gluster fixtures.

### `pool-netfs-gluster-without-slash.xml`
- Purpose: Netfs glusterfs fixture with dir path missing leading slash.
- Important symbols/configuration: `format glusterfs`, `<dir path='volume'/>`.
- Dependencies: Path normalization rules specific to glusterfs exports.
- Integration role: Edge-case for canonicalization of gluster volume path format.
- Risks: Incorrect normalization can create invalid mount source strings.
- Study notes: Directly paired with `pool-netfs-gluster.xml`.

### `pool-netfs-gluster.xml`
- Purpose: Netfs glusterfs fixture with leading slash in dir path.
- Important symbols/configuration: `<dir path='/volume'/>`.
- Dependencies: Same as above, but canonical input form.
- Integration role: Control case for gluster path canonicalization tests.
- Risks: Serializer may normalize both slash/no-slash forms identically, hiding input distinction.
- Study notes: Compare output diffs against no-slash variant.

### `pool-netfs-ns-mountopts.xml`
- Purpose: Netfs fixture using XML namespace extensions for mount options.
- Important symbols/configuration: `xmlns:fs=.../fs/1.0`, `<fs:mount_opts>` with options `sync`, `lazytime`; source `format nfs`, `protocol ver='3'`.
- Dependencies: Namespace-aware parser and extension schema handling.
- Integration role: Tests preservation of namespaced extension elements beyond core schema.
- Risks: Namespace stripping or reordering can break round-trip equivalence.
- Study notes: Key fixture for extension compatibility and forward-compat behavior.

### `pool-netfs-protocol-ver.xml`
- Purpose: Netfs NFS fixture with explicit protocol version.
- Important symbols/configuration: `<protocol ver='4.1'/>`.
- Dependencies: Parser support for protocol subelement and version string handling.
- Integration role: Verifies optional protocol version persistence.
- Risks: Version formatting (`4.1`) may be parsed as string vs numeric; normalization bugs possible.
- Study notes: Pair with base `pool-netfs.xml` where protocol is omitted.

### `pool-netfs-slash.xml`
- Purpose: Netfs NFS fixture with trailing slash in source dir.
- Important symbols/configuration: `<dir path='/var/lib/libvirt/images/'/>`.
- Dependencies: Path normalization logic.
- Integration role: Tests whether trailing slashes are preserved/canonicalized.
- Risks: Mount source equality checks can fail if slash normalization is inconsistent.
- Study notes: Compare with `pool-netfs.xml` (no trailing slash).

### `pool-netfs.xml`
- Purpose: Baseline netfs NFS pool.
- Important symbols/configuration: source host, dir `/var/lib/libvirt/images`, format `nfs`, target `/mnt`.
- Dependencies: Core netfs schema.
- Integration role: Reference fixture for netfs feature variants.
- Risks: None beyond standard mount-environment dependence.
- Study notes: Use as control for protocol/version/slash/mount-options changes.

### `pool-rbd-ipv6.xml`
- Purpose: Ceph RBD pool fixture including IPv6 monitor host entry.
- Important symbols/configuration: multiple `<host name=... port=.../>` including IPv6 literal, ceph auth secret.
- Dependencies: RBD backend source parser, host list parsing, auth secret linkage.
- Integration role: Ensures IPv6 host literals serialize/parse correctly in monitor list.
- Risks: IPv6 textual normalization (compressed vs expanded) can cause string-diff churn.
- Study notes: Compare with base `pool-rbd.xml` for host-list complexity delta.

### `pool-rbd-ns-configopts.xml`
- Purpose: RBD fixture with namespaced Ceph config options extension.
- Important symbols/configuration: `xmlns:rbd=.../rbd/1.0`, `<rbd:config_opts>` options with name/value pairs.
- Dependencies: Namespace extension parsing plus base RBD schema.
- Integration role: Verifies preservation of advanced backend tuning options in XML round-trip.
- Risks: Unknown-option handling may differ by libvirt/Ceph versions.
- Study notes: Important for compatibility tests when extending pool schema non-disruptively.

### `pool-rbd-refresh-volume-allocation.xml`
- Purpose: RBD fixture enabling custom refresh behavior for volume allocation.
- Important symbols/configuration: `<refresh><volume allocation='capacity'/></refresh>`.
- Dependencies: Refresh-policy parser for pool/volume metadata updates.
- Integration role: Tests non-default refresh policy serialization.
- Risks: Semantics of `allocation='capacity'` can affect monitoring/accounting expectations.
- Study notes: Pair with `pool-rbd.xml` to confirm default-vs-explicit refresh behavior.

### `pool-rbd.xml`
- Purpose: Baseline Ceph RBD pool definition.
- Important symbols/configuration: source name `rbd`, two monitor hosts, ceph auth block.
- Dependencies: Core RBD backend schema and secret handling.
- Integration role: Control case for RBD extension fixtures (IPv6/config opts/refresh).
- Risks: External secret and monitor endpoints are required at runtime.
- Study notes: Use as baseline for all RBD-related diffs.

### `pool-scsi-type-fc-host-managed.xml`
- Purpose: SCSI pool using FC host adapter with managed NPIV-style attributes.
- Important symbols/configuration: adapter `type='fc_host'`, `managed='yes'`, `parent`, `wwnn`, `wwpn`.
- Dependencies: SCSI backend adapter subtype parsing; FC-specific attributes.
- Integration role: Tests richer adapter attributes and managed flag persistence.
- Risks: FC identifiers are format-sensitive; malformed WWNs can pass XML but fail runtime setup.
- Study notes: Compare with non-managed `pool-scsi-type-fc-host.xml`.

### `pool-scsi-type-fc-host.xml`
- Purpose: SCSI pool with FC host adapter, unmanaged.
- Important symbols/configuration: adapter `type='fc_host'`, `parent`, `wwnn/wwpn`, no `managed`.
- Dependencies: Same FC adapter schema without management flag.
- Integration role: Control case for optional `managed` handling.
- Risks: Parent host binding (`scsi_host5`) is host-specific and non-portable.
- Study notes: Delta from managed variant should be only one attribute.

### `pool-scsi-type-scsi-host-stable.xml`
- Purpose: SCSI pool using stable parent-address identification instead of simple host name.
- Important symbols/configuration: adapter `type='scsi_host'` with `<parentaddr unique_id='5'><address domain/bus/slot/function/></parentaddr>`.
- Dependencies: PCI-address-based stable host mapping support.
- Integration role: Tests modern/stable adapter addressing XML paths.
- Risks: Stable addressing logic is complex; serialization order/hex formatting can regress.
- Study notes: Compare with `pool-scsi-type-scsi-host.xml` (`name='host0'` approach).

### `pool-scsi-type-scsi-host.xml`
- Purpose: SCSI pool explicitly typed as `scsi_host` with host name.
- Important symbols/configuration: `<adapter type='scsi_host' name='host0'/>`.
- Dependencies: Adapter type attribute parsing for classic host naming mode.
- Integration role: Intermediate case between implicit and advanced stable-address fixtures.
- Risks: Ambiguity with implicit default adapter type handling.
- Study notes: Check against `pool-scsi.xml` to validate type defaulting behavior.

### `pool-scsi.xml`
- Purpose: Baseline SCSI pool with minimal adapter declaration.
- Important symbols/configuration: `<adapter name='host0'/>` without explicit type.
- Dependencies: Default adapter type inference in parser.
- Integration role: Control fixture for adapter-type variants.
- Risks: Default inference changes can break backward compatibility.
- Study notes: Useful for regression checks on schema evolution/default rules.

### `pool-vstorage.xml`
- Purpose: Virtuozzo/PCS-like `vstorage` backend pool fixture.
- Important symbols/configuration: source cluster name `vzstorage-cluster`, target mount `/mnt/vstorage_cluster`.
- Dependencies: `vstorage` pool driver support.
- Integration role: Covers less-common backend type in XML parser matrix.
- Risks: Backend availability is environment-specific; tests mainly parser-level.
- Study notes: Minimal fixture; good for type recognition and required field checks.

### `pool-zfs-sourcedev.xml`
- Purpose: ZFS pool fixture including explicit source device.
- Important symbols/configuration: source pool name `testpool` plus `<device path="/dev/ada1"/>`.
- Dependencies: ZFS pool schema with optional sourcedev extension.
- Integration role: Tests parsing of optional device binding for ZFS pools.
- Risks: Device-path support may vary across platforms and libvirt versions.
- Study notes: Compare with `pool-zfs.xml` (name-only source).

### `pool-zfs.xml`
- Purpose: Minimal ZFS pool definition.
- Important symbols/configuration: `type="zfs"`, source `<name>testpool</name>`.
- Dependencies: Core ZFS pool parser support.
- Integration role: Baseline for ZFS variant tests.
- Risks: No target/source device details means heavy reliance on backend defaults.
- Study notes: Control case for optional ZFS source device behavior.

