# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl-nbdkit-backing.x86_64-latest.args

Source group: `group-029805-edfec770b98c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-nfs.xml`
- **Purpose:** Input fixture for network disk handling over NFS, including primary disk plus network backing store.
- **Key config/deps:** `protocol='nfs'`, per-source `<host>`, `<identity user/group>`, and nested `<backingStore type='network'>`.
- **Integration/risk/study:** Exercises libvirt XML parsing and block graph emission for NFS + identity mapping; risk is subtle auth/identity placement differences between top-level source and backing source.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-layering.x86_64-7.2.0.err`
- **Purpose:** Negative capability fixture for older QEMU.
- **Key config/deps:** Explicit failure string: librbd encryption layering unsupported.
- **Integration/risk/study:** Guards version-gated behavior; prevents silently generating unsupported layered `encrypt.parent` chains.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-layering.x86_64-latest.args`
- **Purpose:** Expected QEMU CLI for multi-layer RBD encryption on newer QEMU.
- **Key config/deps:** Three `secret` objects; single `-blockdev rbd` with nested `encrypt.parent.parent` LUKS chain.
- **Integration/risk/study:** Validates libvirt’s JSON blockdev composition; risk is secret ordering/id mismatch breaking parent-layer unlock.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-layering.x86_64-latest.xml`
- **Purpose:** Canonicalized XML for layered librbd encryption case.
- **Key config/deps:** `engine='librbd'`, three `<secret>` entries under one `<encryption format='luks'>`.
- **Integration/risk/study:** Confirms post-parse normalization (CPU, controller models, addresses) plus layered secret preservation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-layering.xml`
- **Purpose:** Source XML fixture for layered librbd encryption.
- **Key config/deps:** Same functional model as latest XML but less normalized defaults.
- **Integration/risk/study:** Baseline parse input; useful to compare normalization deltas vs `*-latest.xml`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-luks-any.x86_64-7.2.0.err`
- **Purpose:** Negative fixture for unsupported `luks-any` mode.
- **Key config/deps:** Expected error string tied to QEMU capability matrix.
- **Integration/risk/study:** Ensures strict feature gating and no silent fallback to plain `luks`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-luks-any.x86_64-latest.args`
- **Purpose:** Expected CLI for single-layer `luks-any` over RBD (librbd engine).
- **Key config/deps:** One storage encryption secret; `encrypt":{"format":"luks-any","key-secret":...}` embedded in `rbd` blockdev.
- **Integration/risk/study:** Validates alternate encryption format pass-through to QEMU JSON.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-luks-any.x86_64-latest.xml`
- **Purpose:** Canonical XML for `luks-any` + `engine='librbd'`.
- **Key config/deps:** Single passphrase secret, normalized controller/audio fields.
- **Integration/risk/study:** Confirms XML->args mapping for uncommon encryption enum.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption-luks-any.xml`
- **Purpose:** Input XML version of `luks-any` test.
- **Key config/deps:** Minimal source declaration with engine and secret.
- **Integration/risk/study:** Baseline parser coverage for this encryption mode.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption.x86_64-latest.args`
- **Purpose:** Broad expected CLI matrix for RBD encryption paths.
- **Key config/deps:** Mix of qemu-engine format layer (`driver":"luks"` blockdev wrapping rbd) and librbd-engine in-storage `encrypt`; includes `luks2` and non-raw top format (`vmdk`).
- **Integration/risk/study:** High-value integration case for engine selection logic and graph layering correctness.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption.x86_64-latest.xml`
- **Purpose:** Canonical XML expressing four encryption variants across RBD disks.
- **Key config/deps:** `engine='qemu'`, `engine='librbd'`, `format='luks'| 'luks2'`, multiple targets (`vda`..`vdd`).
- **Integration/risk/study:** Verifies per-disk engine independence and format-specific translation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-encryption.xml`
- **Purpose:** Source fixture for mixed RBD encryption handling.
- **Key config/deps:** Includes implicit/default engine on first disk, explicit on others.
- **Integration/risk/study:** Tests default-engine resolution and backward-compatible XML semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-no-colon.x86_64-latest.args`
- **Purpose:** Expected CLI for RBD image name containing colon-style option tail.
- **Key config/deps:** RBD `image` field retains `imagename:rbd_cache=...`; also includes local boot block device.
- **Integration/risk/study:** Protects against mistaken splitting of image name vs option fields.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-no-colon.x86_64-latest.xml`
- **Purpose:** Canonical XML for colon-containing RBD image reference.
- **Key config/deps:** `name='poolname/imagename:rbd_cache=...'`.
- **Integration/risk/study:** Ensures parser preserves literal image component.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd-no-colon.xml`
- **Purpose:** Input XML baseline for previous case.
- **Key config/deps:** Minimal controllers and same source naming edge case.
- **Integration/risk/study:** Catches regressions in raw string handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd.x86_64-latest.args`
- **Purpose:** Comprehensive expected CLI for plain RBD variations (hosts, snapshots, conf, auth, namespace, IPv6).
- **Key config/deps:** Multiple `-blockdev rbd` forms; cephx auth secret; snapshot and conf fields.
- **Integration/risk/study:** Core coverage for non-encrypted RBD translation and endpoint parsing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd.x86_64-latest.xml`
- **Purpose:** Canonical XML counterpart for the RBD coverage matrix.
- **Key config/deps:** Snapshot-only source, snapshot+host, config file, namespaced image, IPv6 monitors.
- **Integration/risk/study:** Validates XML grammar flexibility and canonical addressing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-rbd.xml`
- **Purpose:** Source fixture for RBD variants.
- **Key config/deps:** Same functional cases with less normalization.
- **Integration/risk/study:** Good parser-fuzz style input for ordering and optional nodes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-sheepdog.x86_64-latest.err`
- **Purpose:** Regression guard for removed protocol.
- **Key config/deps:** Expected failure message: sheepdog unsupported by all drivers.
- **Integration/risk/study:** Ensures hard rejection of deprecated transport.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-sheepdog.xml`
- **Purpose:** Input that should fail due to sheepdog protocol.
- **Key config/deps:** `protocol='sheepdog'`, comma-containing image name.
- **Integration/risk/study:** Validates deprecation path and useful error surfacing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-auth-both.x86_64-latest.err`
- **Purpose:** Negative validation for duplicate auth declaration.
- **Key config/deps:** Error states `<auth>` already defined for disk source.
- **Integration/risk/study:** Prevents ambiguous credential precedence.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-auth-both.xml`
- **Purpose:** Input fixture with both disk-level and source-level `<auth>`.
- **Key config/deps:** Duplicated auth for iSCSI and RBD disks.
- **Integration/risk/study:** Parser/validator conflict-path coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-auth.x86_64-latest.args`
- **Purpose:** Expected CLI for valid source-level auth across iSCSI/RBD.
- **Key config/deps:** iSCSI `user/password-secret`, RBD cephx with `auth-client-required` and key secrets.
- **Integration/risk/study:** Confirms secret plumbing and protocol-specific auth fields.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-auth.x86_64-latest.xml`
- **Purpose:** Canonical XML for source auth scenarios.
- **Key config/deps:** Auth inside `<source>` for iSCSI and RBD; one secret usage contains space (`client.admin secret`).
- **Integration/risk/study:** Useful for checking usage-string escaping and canonical placement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-auth.xml`
- **Purpose:** Input baseline for source-auth translation.
- **Key config/deps:** Same three authenticated network disks.
- **Integration/risk/study:** Ensures parser keeps auth under source, not hoisted.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl-nbdkit-backing.x86_64-latest.args`
- **Purpose:** Expected CLI for curl-like network sources proxied via nbdkit with backing chain.
- **Key config/deps:** Two `nbd` blockdev sockets and qcow2 top/backing relationship.
- **Integration/risk/study:** Tests nbdkit indirection layer and read-only chain assembly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl-nbdkit-backing.x86_64-latest.xml`
- **Purpose:** Canonical XML with HTTPS qcow2 disk + HTTPS backing and cookies.
- **Key config/deps:** `<cookies>` on both top and backing source; `<readonly/>`.
- **Integration/risk/study:** Verifies cookie propagation and backing resolution through helper path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl-nbdkit-backing.xml`
- **Purpose:** Source XML for previous nbdkit-backing case.
- **Key config/deps:** Same topology with looser formatting.
- **Integration/risk/study:** Good normalization comparison target.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl-nbdkit.x86_64-latest.args`
- **Purpose:** Expected CLI for HTTP/HTTPS/FTP/FTPS network media via nbdkit sockets.
- **Key config/deps:** Per-disk NBD unix socket exports; includes encrypted HTTPS disk through LUKS format layer.
- **Integration/risk/study:** Covers protocol diversity, cdrom SATA placement, and helper mediation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl-nbdkit.x86_64-latest.xml`
- **Purpose:** Canonical XML for curl protocols with cookies/auth/encryption.
- **Key config/deps:** Query string, `ssl verify='no'`, source auth, source encryption, mixed disk/cdrom devices.
- **Integration/risk/study:** Multi-feature interaction test; ordering/combination bugs are likely risk points.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl-nbdkit.xml`
- **Purpose:** Input XML for nbdkit-enabled curl protocol case.
- **Key config/deps:** Similar to latest XML but without explicit driver fields on some disks.
- **Integration/risk/study:** Exercises defaults and parser tolerance.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl.x86_64-latest.args`
- **Purpose:** Direct blockdev-URL expected CLI (without nbdkit proxy).
- **Key config/deps:** `driver":"https|http|ftp|ftps`, cookie secrets, HTTPS auth secret, `sslverify:false`, and optional LUKS format layer.
- **Integration/risk/study:** Validates direct URL backend construction and secret materialization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl.x86_64-latest.xml`
- **Purpose:** Canonical XML for direct curl-backed disks/cdroms.
- **Key config/deps:** Same protocol matrix as nbdkit XML with canonical controller/audio/address additions.
- **Integration/risk/study:** Paired with args to check whether backend selection chooses direct driver path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-source-curl.xml`
- **Purpose:** Input fixture for curl network sources.
- **Key config/deps:** Cookies, SSL verify off, inline encryption/auth on HTTPS disk.
- **Integration/risk/study:** Parser coverage for richer `<source>` subelements.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-key.x86_64-latest.args`
- **Purpose:** Expected CLI when SSH disks are transformed through nbdkit helper.
- **Key config/deps:** NBD unix socket blockdevs for two SSH sources; KVM accel.
- **Integration/risk/study:** Verifies SSH credential variants are consumed by helper, not directly exposed in blockdev JSON.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-key.x86_64-latest.xml`
- **Purpose:** Canonical XML for SSH disks with key-based identity forms.
- **Key config/deps:** One `agentsock` identity, one `keyfile` identity, per-disk `knownHosts`.
- **Integration/risk/study:** Tests distinct key auth paths and known-hosts requirement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-key.xml`
- **Purpose:** Source XML for SSH key/agent authentication case.
- **Key config/deps:** Same content, different element order/quoting.
- **Integration/risk/study:** Good for ordering-insensitive parser checks.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-nbdkit.x86_64-latest.args`
- **Purpose:** Expected helper-based CLI for simple SSH disk.
- **Key config/deps:** Single nbd socket and virtio-blk device.
- **Integration/risk/study:** Baseline SSH->nbdkit bridge behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-nbdkit.x86_64-latest.xml`
- **Purpose:** Canonical XML for SSH source intended to route via helper.
- **Key config/deps:** `knownHosts` only, no auth/identity.
- **Integration/risk/study:** Confirms default auth assumptions and helper invocation path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-nbdkit.xml`
- **Purpose:** Source XML baseline for above.
- **Key config/deps:** Minimal SSH source.
- **Integration/risk/study:** Input normalization check.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-password.x86_64-latest.args`
- **Purpose:** Expected helper CLI for password-auth SSH disk.
- **Key config/deps:** NBD socket only in final CLI, with secrets handled outside direct blockdev.
- **Integration/risk/study:** Confirms password path goes through helper flow.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-password.x86_64-latest.xml`
- **Purpose:** Canonical XML for SSH auth username+secret.
- **Key config/deps:** `<auth username='testuser'><secret type='iscsi'...`.
- **Integration/risk/study:** Validates auth schema reuse on SSH transport.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh-password.xml`
- **Purpose:** Source fixture for SSH password auth.
- **Key config/deps:** Same semantics with slightly different element order.
- **Integration/risk/study:** Parser ordering robustness.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh.x86_64-latest.args`
- **Purpose:** Expected direct QEMU SSH blockdev CLI.
- **Key config/deps:** `-blockdev {"driver":"ssh","path":"test.img","server":...}`.
- **Integration/risk/study:** Contrasts with nbdkit/helper tests; backend selection logic is key.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh.x86_64-latest.xml`
- **Purpose:** Canonical XML for simple SSH disk.
- **Key config/deps:** `knownHosts` path and remote host/port.
- **Integration/risk/study:** Ensures known-hosts survives conversion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-ssh.xml`
- **Purpose:** Input baseline for direct SSH source.
- **Key config/deps:** Minimal source definition.
- **Integration/risk/study:** Basic parser regression guard.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-tlsx509-nbd-hostname.x86_64-latest.args`
- **Purpose:** Expected CLI for NBD+TLS with explicit TLS hostname override.
- **Key config/deps:** `tls-creds-x509` object, secret password, `tls-hostname`.
- **Integration/risk/study:** Critical for cert hostname validation path and custom TLS priority string coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-tlsx509-nbd-hostname.x86_64-latest.xml`
- **Purpose:** Canonical XML for NBD TLS + hostname.
- **Key config/deps:** `<source protocol='nbd' tls='yes' tlsHostname='test-hostname'>`.
- **Integration/risk/study:** Ensures XML flag maps to both creds and hostname in CLI.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-tlsx509-nbd-hostname.xml`
- **Purpose:** Source input for same TLS-hostname case.
- **Key config/deps:** Uses mixed quoting style for tlsHostname.
- **Integration/risk/study:** Parser should normalize quoting without semantic loss.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-tlsx509-nbd.x86_64-latest.args`
- **Purpose:** Expected CLI for NBD TLS without hostname override.
- **Key config/deps:** `tls-creds-x509` object with verify-peer true; cache direct/no-flush from `cache='none'`.
- **Integration/risk/study:** Baseline TLS-on path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-tlsx509-nbd.x86_64-latest.xml`
- **Purpose:** Canonical XML for NBD TLS.
- **Key config/deps:** `tls='yes'` only.
- **Integration/risk/study:** Confirms default TLS hostname behavior when unset.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-tlsx509-nbd.xml`
- **Purpose:** Source XML baseline for NBD TLS.
- **Key config/deps:** Same semantics as latest XML with fewer normalized devices.
- **Integration/risk/study:** Parser regression coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-no-boot.x86_64-latest.args`
- **Purpose:** Expected CLI when no per-disk bootindex for floppy.
- **Key config/deps:** Explicit `-global isa-fdc.bootindexA=3`, plus bootindex on IDE disk/cdrom.
- **Integration/risk/study:** Verifies boot-order derivation from `<os><boot .../>` set.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-no-boot.x86_64-latest.xml`
- **Purpose:** Canonical XML with hd/cdrom/fd boot sequence.
- **Key config/deps:** floppy disk present without explicit disk boot attributes.
- **Integration/risk/study:** Maps global boot ordering to device-level runtime flags.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-no-boot.xml`
- **Purpose:** Source baseline for boot-order behavior.
- **Key config/deps:** Similar devices with minimal driver metadata.
- **Integration/risk/study:** Tests normalization + boot logic from sparse input.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-nvme.x86_64-latest.args`
- **Purpose:** Expected CLI for `disk type='nvme'` passthrough and formatted overlays.
- **Key config/deps:** `driver":"nvme"` blockdevs (device BDF + namespace), optional qcow2+LUKS format wrapper.
- **Integration/risk/study:** Exercises host-managed vs unmanaged NVMe and encryption layering over namespace access.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-nvme.x86_64-latest.xml`
- **Purpose:** Canonical XML for four NVMe disk variants.
- **Key config/deps:** `<source type='pci' managed='yes|no' namespace='N'>`, optional encryption inside source.
- **Integration/risk/study:** Key test for mapping PCI addresses to QEMU `device` strings.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-nvme.xml`
- **Purpose:** Input baseline for NVMe disk handling.
- **Key config/deps:** Same functional coverage as latest XML.
- **Integration/risk/study:** Parser and normalizer consistency check.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-order.x86_64-latest.args`
- **Purpose:** Expected CLI ensuring deterministic disk emission order.
- **Key config/deps:** IDE/system disks and two virtio file disks mapped to stable node-name sequence.
- **Integration/risk/study:** Prevents unstable device ordering that could change guest-visible device names.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-order.x86_64-latest.xml`
- **Purpose:** Canonical ordered XML output for mixed disk types.
- **Key config/deps:** Reordered from input into deterministic layout with addresses.
- **Integration/risk/study:** Tests canonical sorter behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-order.xml`
- **Purpose:** Deliberately shuffled input disk order fixture.
- **Key config/deps:** Mixed cdrom, block, file disks.
- **Integration/risk/study:** Ensures parse preserves semantics while output sorting stabilizes order.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-qcow2-datafile-store.x86_64-latest.args`
- **Purpose:** Expected CLI for qcow2 external data-file (`data-file`) across file/network/block stores and backing chains.
- **Key config/deps:** Extensive block graph with `data-file` links, NBD unix sources, host devices, and read-only/backing combinations.
- **Integration/risk/study:** High-complexity path; risk is wrong graph edges (`file` vs `data-file`) or read-only propagation bugs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-qcow2-datafile-store.x86_64-latest.xml`
- **Purpose:** Canonical XML for dataStore modeling in source/backing hierarchies.
- **Key config/deps:** `<dataStore type='file|block|network'>` under source and backingStore.
- **Integration/risk/study:** Validates round-trip schema for qcow2 external data files.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-qcow2-datafile-store.xml`
- **Purpose:** Source fixture for the same dataStore scenarios.
- **Key config/deps:** Mirrors canonical structure with fewer default expansions.
- **Integration/risk/study:** Parser must preserve nested dataStore/backing relationships.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-readonly-disk.x86_64-latest.args`
- **Purpose:** Expected CLI for writable block disk + readonly cdrom block device.
- **Key config/deps:** Separate blockdev nodes with `read-only:true` only on cdrom.
- **Integration/risk/study:** Confirms readonly attribute does not leak to non-cdrom disk.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-readonly-disk.x86_64-latest.xml`
- **Purpose:** Canonical XML for mixed writable/readonly block media.
- **Key config/deps:** `<readonly/>` on cdrom disk only.
- **Integration/risk/study:** Basic correctness guard for media semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-readonly-disk.xml`
- **Purpose:** Source input for readonly cdrom behavior.
- **Key config/deps:** Minimal block+cdrom model.
- **Integration/risk/study:** Parser normalization baseline.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-rotation.x86_64-latest.args`
- **Purpose:** Expected CLI for disk rotational metadata propagation.
- **Key config/deps:** `rotation_rate` on `scsi-hd` and `ide-hd`; values include `1` (SSD hint) and 7200/4500.
- **Integration/risk/study:** Validates target-level rotation attribute mapping across bus types.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-rotation.x86_64-latest.xml`
- **Purpose:** Canonical XML containing `rotation_rate` in disk target.
- **Key config/deps:** SCSI + IDE disks, virtio-scsi controller.
- **Integration/risk/study:** Ensures semantic preservation in canonical form.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-rotation.xml`
- **Purpose:** Input fixture for rotational settings.
- **Key config/deps:** Includes one disk without explicit address to test auto-allocation.
- **Integration/risk/study:** Useful to catch defaults and address synthesis interplay.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-same-targets.x86_64-latest.err`
- **Purpose:** Negative test for duplicate guest target names.
- **Key config/deps:** Error references duplicate `sda` across different source files.
- **Integration/risk/study:** Prevents guest device namespace collisions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-same-targets.xml`
- **Purpose:** Input fixture intentionally reusing `target dev='sda'` across USB/IDE/SCSI.
- **Key config/deps:** Multiple bus types but same target name.
- **Integration/risk/study:** Confirms validation is by target name, not bus-specific aliasing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-device.x86_64-latest.args`
- **Purpose:** Expected CLI for SATA disk mapping.
- **Key config/deps:** Adds AHCI controller and uses `ide-hd` on `sata0.0`.
- **Integration/risk/study:** Shows libvirt’s SATA-on-q35/pc compatibility translation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-device.x86_64-latest.xml`
- **Purpose:** Canonical XML for SATA block disk.
- **Key config/deps:** `target bus='sata'`, drive address type.
- **Integration/risk/study:** Confirms SATA controller auto materialization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-device.xml`
- **Purpose:** Source baseline for SATA disk.
- **Key config/deps:** `driver cache='default'` only, expecting normalized driver fields later.
- **Integration/risk/study:** Good normalization delta case.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-incompatible-address.x86_64-latest.err`
- **Purpose:** Negative validation for wrong address type on SATA disk.
- **Key config/deps:** Error: `address type='pci'` invalid for SATA disk.
- **Integration/risk/study:** Enforces bus-specific address schema.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-incompatible-address.xml`
- **Purpose:** Input causing SATA address-type error.
- **Key config/deps:** SATA target with PCI address element.
- **Integration/risk/study:** Validator path coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-product.x86_64-latest.args`
- **Purpose:** Expected CLI when SATA disk has `<product>`.
- **Key config/deps:** `model":"WD10EZEX-00BN5A0"` passed on `ide-hd`.
- **Integration/risk/study:** Confirms product string maps to QEMU model for SATA path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-product.x86_64-latest.xml`
- **Purpose:** Canonical XML with SATA product metadata.
- **Key config/deps:** `<product>` under disk plus AHCI controller.
- **Integration/risk/study:** Checks supported metadata length/content path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-sata-product.xml`
- **Purpose:** Source input for SATA product case.
- **Key config/deps:** Same product value with sparse controller defs.
- **Integration/risk/study:** Parser+normalizer verification.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-device-auto.x86_64-latest.args`
- **Purpose:** Expected CLI for auto-addressed SCSI disk and controller insertion.
- **Key config/deps:** `lsi` controller + `scsi-hd` with inferred addressing.
- **Integration/risk/study:** Tests auto allocation of SCSI bus/target/lun fields.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-device-auto.x86_64-latest.xml`
- **Purpose:** Canonical XML for IDE + SCSI mix with generated addresses.
- **Key config/deps:** Auto-created `<address type='drive' ...>` for SCSI disk.
- **Integration/risk/study:** Ensures deterministic auto-address output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-device-auto.xml`
- **Purpose:** Input where SCSI disk appears after controllers with minimal info.
- **Key config/deps:** No explicit SCSI address.
- **Integration/risk/study:** Parser must infer defaults safely.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-split.x86_64-latest.args`
- **Purpose:** Expected CLI for multiple SCSI controllers with disks bound only to controller 0.
- **Key config/deps:** Creates controllers 0..3 but all `scsi-hd/scsi-cd` devices attach to `scsi0.0`.
- **Integration/risk/study:** Validates controller presence vs actual attachment mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-split.x86_64-latest.xml`
- **Purpose:** Canonical XML for split SCSI target/unit placement.
- **Key config/deps:** Four SCSI disks with distinct `target/unit` pairs; multiple controller models.
- **Integration/risk/study:** Covers address disambiguation across multiple SCSI buses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-split.xml`
- **Purpose:** Source baseline for split SCSI addresses.
- **Key config/deps:** Explicit drive addresses and mixed controller models.
- **Integration/risk/study:** Good for verifying no unintended controller reassignment.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-vpd-build-error.x86_64-latest.err`
- **Purpose:** Negative validation for invalid VPD metadata usage.
- **Key config/deps:** Error says vendor allowed only for SCSI disk.
- **Integration/risk/study:** Prevents unsupported metadata on non-SCSI buses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-vpd-build-error.xml`
- **Purpose:** Input causing VPD validation error (virtio disk with vendor/product).
- **Key config/deps:** First disk `bus='virtio'` has `<vendor>/<product>`.
- **Integration/risk/study:** Confirms per-bus feature gating.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-vpd.x86_64-latest.args`
- **Purpose:** Expected CLI for valid SCSI VPD vendor/product metadata.
- **Key config/deps:** `vendor`/`product` fields on `scsi-cd` and `scsi-hd`; includes spacing in values.
- **Integration/risk/study:** Validates string passing (incl. spaces) and controller-specific device emission.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-vpd.x86_64-latest.xml`
- **Purpose:** Canonical XML for SCSI vendor/product metadata.
- **Key config/deps:** Readonly scsi cdrom + readonly scsi disk, separate controllers.
- **Integration/risk/study:** Confirms metadata survives canonicalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-vpd.xml`
- **Purpose:** Source input for SCSI VPD case.
- **Key config/deps:** Same metadata with minimal defaults.
- **Integration/risk/study:** Parser baseline for VPD elements.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-wwn.x86_64-latest.args`
- **Purpose:** Expected CLI for WWN/serial mapping on SCSI devices.
- **Key config/deps:** WWN converted to integer form for QEMU JSON; serial used as `device_id` on one cdrom.
- **Integration/risk/study:** Highlights representation conversion risk (hex string ↔ integer).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-wwn.x86_64-latest.xml`
- **Purpose:** Canonical XML for SCSI WWN/serial fields.
- **Key config/deps:** One WWN with `0x` prefix, one without; serial on cdrom.
- **Integration/risk/study:** Tests accepted WWN lexical variants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-disk-wwn.xml`
- **Purpose:** Source baseline for WWN translation.
- **Key config/deps:** Same values as latest XML.
- **Integration/risk/study:** Parser/formatter stability check.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-incompatible-address.x86_64-latest.err`
- **Purpose:** Negative test for wrong address type on SCSI target.
- **Key config/deps:** Error for `address type='pci'` on `bus='scsi'`.
- **Integration/risk/study:** Keeps address schema strict.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-incompatible-address.xml`
- **Purpose:** Input reproducing SCSI address-type violation.
- **Key config/deps:** SCSI disk with PCI address node.
- **Integration/risk/study:** Validation path coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-lun-passthrough.x86_64-latest.args`
- **Purpose:** Expected CLI for SCSI LUN passthrough disks.
- **Key config/deps:** Uses `scsi-block` driver (not `scsi-hd`) for `device='lun'`; preserves target/lun addressing.
- **Integration/risk/study:** Ensures libvirt chooses passthrough device model correctly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-lun-passthrough.x86_64-latest.xml`
- **Purpose:** Canonical XML for LUN passthrough, including `sgio='filtered'`.
- **Key config/deps:** Two LUN devices with explicit SCSI address tuples.
- **Integration/risk/study:** Covers sgio flag handling and non-disk SCSI semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-lun-passthrough.xml`
- **Purpose:** Source baseline for scsi LUN passthrough.
- **Key config/deps:** Same device model with minimal controller defaults.
- **Integration/risk/study:** Parser baseline.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-product-length.x86_64-latest.err`
- **Purpose:** Negative validation for overly long SCSI product string.
- **Key config/deps:** Error enforces 16-character product maximum.
- **Integration/risk/study:** Prevents QEMU/device-ident limits overflow.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi-product-length.xml`
- **Purpose:** Input causing SCSI product length violation.
- **Key config/deps:** Product `WD10EZEX-00BN5A00` (>16).
- **Integration/risk/study:** Validator boundary test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi.x86_64-latest.args`
- **Purpose:** Expected CLI matrix for many SCSI controller models and disk attributes.
- **Key config/deps:** Controllers `lsi/megasas/mptsas1068/spapr-vscsi/pvscsi`; disk fields `serial`, `wwn`, `dpofua`, `removable`.
- **Integration/risk/study:** Broad integration coverage for controller-model mapping and per-disk option emission.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi.x86_64-latest.xml`
- **Purpose:** Canonical XML counterpart for comprehensive SCSI features.
- **Key config/deps:** Five SCSI disks distributed over five controller indexes.
- **Integration/risk/study:** High-value reference for bus/controller/address mapping correctness.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-scsi.xml`
- **Purpose:** Source fixture for general SCSI behavior.
- **Key config/deps:** Includes `removable='on'` on one disk and multiple controller types.
- **Integration/risk/study:** Validates defaults (e.g., removable not always propagated) and normalization behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-serial.x86_64-latest.args`
- **Purpose:** Expected CLI for disk serial propagation and character escaping.
- **Key config/deps:** Serial with leading spaces/escaped chars, plus full allowed-character set string.
- **Integration/risk/study:** Tests serialization/escaping edge cases and preserves exact serial bytes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-serial.x86_64-latest.xml`
- **Purpose:** Canonical XML for serial-related disk metadata.
- **Key config/deps:** Two IDE disks with serials; one SD disk via legacy `-drive` path.
- **Integration/risk/study:** Cross-path behavior check (`-device` vs legacy `-drive`) for serial handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-serial.xml`
- **Purpose:** Source baseline for serial tests.
- **Key config/deps:** Same serial strings and mixed bus types.
- **Integration/risk/study:** Guards parser fidelity for whitespace/sign characters in serial text nodes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-shared-qcow.x86_64-latest.err`
- **Purpose:** Negative test: shareable disk with unsupported format combination.
- **Key config/deps:** Error indicates shared access on `hda` requires supported format.
- **Integration/risk/study:** Prevents unsafe shared-write configuration.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-shared-qcow.xml`
- **Purpose:** Input causing shared-access format rejection.
- **Key config/deps:** Block source with `type='qcow2'` and `<shareable/>`.
- **Integration/risk/study:** Validates format constraints for share-rw semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-shared.x86_64-latest.args`
- **Purpose:** Expected CLI for valid shared block disks across IDE/SCSI/virtio.
- **Key config/deps:** `share-rw:true` on writable shareable disks, cache/write-cache tuned accordingly.
- **Integration/risk/study:** Confirms shareable maps to per-device QEMU options and respects readonly cdrom exceptions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-shared.x86_64-latest.xml`
- **Purpose:** Canonical XML for shareable disk setup.
- **Key config/deps:** `<shareable/>` on three disks, serial on IDE disk, mixed buses.
- **Integration/risk/study:** Reference for safe shared RW policy mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-shared.xml`
- **Purpose:** Source baseline for shared disk behavior.
- **Key config/deps:** Similar content, one virtio disk without explicit address.
- **Integration/risk/study:** Useful for address auto-assignment checks with shared devices.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-slices.x86_64-latest.args`
- **Purpose:** Expected CLI for storage slices (`offset/size`) across file and NVMe sources, with backing/encryption combos.
- **Key config/deps:** Extra `driver":"raw"` blockdev layers represent slices; qcow2/luks wrappers above slices.
- **Integration/risk/study:** Complex graph transformation test; risk is incorrect slice placement relative to encryption/backing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-slices.x86_64-latest.xml`
- **Purpose:** Canonical XML for `<slices><slice type='storage' .../>`.
- **Key config/deps:** Slices on top file, backing source, encrypted file, and NVMe source.
- **Integration/risk/study:** Validates schema support for slicing across source types.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-slices.xml`
- **Purpose:** Source fixture for slice feature.
- **Key config/deps:** Same slice semantics with sparse controller defaults.
- **Integration/risk/study:** Parser and canonicalization regression coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-snapshot.x86_64-latest.args`
- **Purpose:** Expected CLI mapping for disk `snapshot='internal'|'external'|'no'`.
- **Key config/deps:** Internal/external qcow2 disks become format layers; cdrom remains raw readonly.
- **Integration/risk/study:** Confirms snapshot policy influences block graph and readonly flags.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-snapshot.x86_64-latest.xml`
- **Purpose:** Canonical XML for snapshot policy on block disks.
- **Key config/deps:** Internal + external snapshot modes and one cdrom.
- **Integration/risk/study:** Documents expected normalized ordering and addresses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-snapshot.xml`
- **Purpose:** Source input for snapshot mode handling.
- **Key config/deps:** Explicit `snapshot='no'` on cdrom.
- **Integration/risk/study:** Ensures `snapshot='no'` semantics are maintained, not dropped.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-fd.x86_64-latest.args`
- **Purpose:** Expected CLI for FD-set based disk sources (`fdgroup`).
- **Key config/deps:** Multiple `-add-fd set=N,fd=...`; blockdev filenames `/dev/fdset/N`; backing chain via fd-backed files.
- **Integration/risk/study:** Validates fdgroup->fdset expansion and multi-FD grouping for layered images.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-fd.x86_64-latest.xml`
- **Purpose:** Canonical XML for fdgroup-backed disks/cdroms with nested backing stores.
- **Key config/deps:** `source ... fdgroup='...'` on top and backing sources.
- **Integration/risk/study:** Confirms fdgroup metadata survives canonicalization and hierarchical mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-fd.xml`
- **Purpose:** Source fixture for fdgroup feature.
- **Key config/deps:** Mixed virtio disk and IDE cdroms, one nested qcow2 backing chain.
- **Integration/risk/study:** Useful for parser resilience to non-sequential disk ordering.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-pool-mode.x86_64-latest.args`
- **Purpose:** Expected CLI for volume sources with `mode='host'` vs `mode='direct'` (iSCSI mapping differences).
- **Key config/deps:** `host_device` for host mode, `iscsi` blockdev for direct mode; one authenticated iSCSI volume.
- **Integration/risk/study:** Validates storage-pool resolution path selection by mode.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-pool-mode.x86_64-latest.xml`
- **Purpose:** Canonical XML for pool volume mode semantics.
- **Key config/deps:** Three `type='volume'` cdrom disks with SELinux seclabel entries and optional auth.
- **Integration/risk/study:** Shows interaction between pool metadata, security labels, and auth resolution.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-pool-mode.xml`
- **Purpose:** Source baseline for pool mode tests.
- **Key config/deps:** Same source modes and auth with minimal normalized fields.
- **Integration/risk/study:** Parser + pool backend resolver coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-pool.x86_64-latest.args`
- **Purpose:** Expected CLI for diverse pool volume types (block, file, dir-backed/fat via vvfat).
- **Key config/deps:** Mix of `host_device`, `file`, and `vvfat` blockdev drivers; one empty cdrom device (`-device ide-cd ...` without drive).
- **Integration/risk/study:** Broad pool resolution test; risk in volume-type detection and driver fallback.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-pool.x86_64-latest.xml`
- **Purpose:** Canonical XML for pool-based disks/cdroms with different media kinds.
- **Key config/deps:** `type='volume'` with pool+volume names like `block+cdrom`, `dir+vol1`.
- **Integration/risk/study:** Ensures pool-backed directory volumes map to FAT/vvfat behavior and readonly flags.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-source-pool.xml`
- **Purpose:** Source fixture for pool resolution; includes intentionally atypical element ordering.
- **Key config/deps:** Comment explicitly stresses parser resilience; mixed volume/file disks.
- **Integration/risk/study:** Important parser robustness case against reordering.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-startuppolicy-optional-drop.x86_64-latest.args`
- **Purpose:** Expected CLI when optional startup volume is absent/inactive and dropped.
- **Key config/deps:** No disk blockdev/device emitted; only controllers remain.
- **Integration/risk/study:** Confirms `startupPolicy='optional'` suppresses hard failure and prunes missing disk.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-startuppolicy-optional-drop.x86_64-latest.xml`
- **Purpose:** Canonical XML still records optional volume definition.
- **Key config/deps:** Disk source `pool='inactive' volume='inactive' startupPolicy='optional'`.
- **Integration/risk/study:** Distinguishes config persistence from runtime omission.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-startuppolicy-optional-drop.xml`
- **Purpose:** Source input for optional-startup drop behavior.
- **Key config/deps:** Very minimal disk target (`dev='sda'` only).
- **Integration/risk/study:** Tests bus inference + optional policy semantics together.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-statistics-intervals.x86_64-latest.args`
- **Purpose:** Expected CLI for per-disk I/O statistics intervals.
- **Key config/deps:** QEMU `stats-intervals` arrays on virtio-blk and scsi-hd devices.
- **Integration/risk/study:** Ensures interval lists from XML statistics map to device-level runtime options.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-statistics-intervals.x86_64-latest.xml`
- **Purpose:** Canonical XML with statistic intervals and latency histogram bins.
- **Key config/deps:** Global histogram and typed histograms (`read/write/zone/flush`).
- **Integration/risk/study:** Verifies normalization of histogram bins (insertion of zero-start bin where applicable).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-statistics-intervals.xml`
- **Purpose:** Source fixture for statistics/histogram feature.
- **Key config/deps:** Latency bins start at 10 in typed histograms pre-normalization.
- **Integration/risk/study:** Useful to study canonical histogram expansion behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-target-nvme.x86_64-latest.args`
- **Purpose:** Expected CLI for guest NVMe target naming (`nvme0n1`, `nvme0n2`) via NVMe controllers/namespaces.
- **Key config/deps:** `-device nvme` controllers + `-device nvme-ns` namespaces bound to blockdevs.
- **Integration/risk/study:** Tests target-name parsing to controller/nsid mapping and controller driver options (`queues`, `ioeventfd`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-target-nvme.x86_64-latest.xml`
- **Purpose:** Canonical XML for NVMe-targeted block disks.
- **Key config/deps:** `target bus='nvme' dev='nvme0n1|nvme0n2'`, explicit NVMe controllers with serials.
- **Integration/risk/study:** Confirms consistent mapping between target names and controller index.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-target-nvme.xml`
- **Purpose:** Source baseline for NVMe target naming/controller synthesis.
- **Key config/deps:** Only controller index `1` provided explicitly; others inferred.
- **Integration/risk/study:** Checks auto-creation/defaulting of missing NVMe controller metadata.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-target-overflow.x86_64-latest.err`
- **Purpose:** Negative parse/validation test for invalid oversized target dev name.
- **Key config/deps:** Error: unknown disk name `hdaxxxxxxxxxx` without explicit address.
- **Integration/risk/study:** Guards against invalid target naming and ambiguous auto-address resolution.

