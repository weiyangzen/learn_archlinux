# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-auth-secrettype-invalid.x86_64-latest.err

Source group: `group-029804-49f1da95e9b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-backing-chains-index.x86_64-latest.args`
- Purpose/integration: expected QEMU CLI for indexed backing-chain test; validates libvirt XML-to-`-blockdev` translation across mixed backends (file, nbd, rbd, host_device, vmdk, long qcow2 chains).
- Key config/deps/risks/study: dense node graph (`libvirt-1..25-*`), per-disk device wiring, Ceph secret object, read-only/backing linkage; high risk is node-name/backing order mismatches and chain truncation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-backing-chains-index.x86_64-latest.xml`
- Purpose/integration: normalized “latest” domain XML fixture for same chain scenario, including PCI addresses and explicit CPU/model defaults.
- Key config/deps/risks/study: multi-protocol disks plus deep nested `<backingStore>`; watch protocol/auth alignment (nbd/rbd) and backing depth preservation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-backing-chains-index.xml`
- Purpose/integration: input/legacy fixture using `<source ... index='N'>` and `<backingStore index='N'>` to test index-aware parser behavior.
- Key config/deps/risks/study: index ordering is the critical symbol; risk is index loss/reindex drift during normalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-backing-chains-noindex.x86_64-latest.args`
- Purpose/integration: expected CLI for same backing chains without source/backing indexes; checks functional equivalence to indexed case.
- Key config/deps/risks/study: same block graph complexity as indexed test; risk is accidental dependence on indexes in generator logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-backing-chains-noindex.x86_64-latest.xml`
- Purpose/integration: normalized XML output for no-index chains.
- Key config/deps/risks/study: verifies structural chain survives without `index`; risk is parser ambiguity when order differs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-backing-chains-noindex.xml`
- Purpose/integration: source fixture for no-index variant.
- Key config/deps/risks/study: intentionally mixed element ordering in spots; useful to study canonicalization stability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio-device-lun.x86_64-latest.err`
- Purpose/integration: negative-test expected error text for invalid `blockio` on `device='lun'`.
- Key config/deps/risks/study: dependency is validator path for disk device/type capability matrix; risk is error-string regressions breaking tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio-device-lun.xml`
- Purpose/integration: invalid input fixture that triggers above error.
- Key config/deps/risks/study: key symbol is `<blockio ...>` under LUN disk; validates prohibition logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio-no-discard.x86_64-latest.args`
- Purpose/integration: expected CLI mapping blockio with `discard_granularity=0`.
- Key config/deps/risks/study: `ide-hd` device gets logical/physical block sizes and zero discard; risk is zero treated as unset.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio-no-discard.x86_64-latest.xml`
- Purpose/integration: normalized XML with blockio for IDE disk and readonly cdrom companion.
- Key config/deps/risks/study: explicitly keeps `discard_granularity='0'`; tests exact-value preservation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio-no-discard.xml`
- Purpose/integration: source fixture for zero-discard case.
- Key config/deps/risks/study: ordering differs (`blockio` after `address`); parser must preserve semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio.x86_64-latest.args`
- Purpose/integration: expected CLI for standard blockio with `discard_granularity=4096`.
- Key config/deps/risks/study: maps XML blockio into `ide-hd` device options; risk is unit conversion mistakes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio.x86_64-latest.xml`
- Purpose/integration: normalized XML for positive blockio case.
- Key config/deps/risks/study: key symbols are block sizes + discard granularity; confirms supported on file-backed IDE disk.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-blockio.xml`
- Purpose/integration: source fixture for blockio positive path.
- Key config/deps/risks/study: baseline for parser/emitter round-trip.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-boot-cdrom.x86_64-latest.args`
- Purpose/integration: expected CLI where boot priority is on cdrom (`bootindex=1` on `ide-cd`).
- Key config/deps/risks/study: two block devices on separate IDE buses; risk is wrong bootindex assignment.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-boot-cdrom.x86_64-latest.xml`
- Purpose/integration: normalized XML representing cdrom-first boot.
- Key config/deps/risks/study: `<os><boot dev='cdrom'/>`; ensures disk-role and readonly mapping remain consistent.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-boot-cdrom.xml`
- Purpose/integration: source fixture for cdrom boot selection.
- Key config/deps/risks/study: validates conversion from `<boot dev='cdrom'/>` to per-device bootindex.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-boot-disk.x86_64-latest.args`
- Purpose/integration: expected CLI for disk-first boot (`bootindex=1` on IDE disk).
- Key config/deps/risks/study: mirrored topology with previous test; risk is stale bootindex on cdrom.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-boot-disk.x86_64-latest.xml`
- Purpose/integration: normalized XML for hd-first boot.
- Key config/deps/risks/study: confirms readonly cdrom has no boot priority.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-boot-disk.xml`
- Purpose/integration: source fixture for disk boot path.
- Key config/deps/risks/study: paired with cdrom variant to catch inversion regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cache.x86_64-latest.args`
- Purpose/integration: expected CLI for cache mode mapping across IDE/SCSI/virtio/USB disks.
- Key config/deps/risks/study: `cache.direct/no-flush` on blockdev and `write-cache` on device; risk is inconsistent mapping between driver cache mode and QEMU booleans.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cache.x86_64-latest.xml`
- Purpose/integration: normalized XML with cache modes (`writeback/unsafe/none/writethrough/directsync`).
- Key config/deps/risks/study: dependencies include lsi SCSI controller and usb-storage model; validates bus-specific cache semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cache.xml`
- Purpose/integration: source fixture for cache policy conversion.
- Key config/deps/risks/study: less explicit controller/address data; good study case for default injection in latest output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-empty-network-invalid.x86_64-latest.args`
- Purpose/integration: expected CLI for corrected interpretation of empty network cdrom as empty file cdrom (no source).
- Key config/deps/risks/study: `ide-cd` with no `drive` backend; risk is protocol-disk creation from incomplete network source.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-empty-network-invalid.x86_64-latest.xml`
- Purpose/integration: normalized XML shows empty cdrom converted to `type='file'`.
- Key config/deps/risks/study: validates sanitizer behavior for invalid empty network media.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-empty-network-invalid.xml`
- Purpose/integration: invalid input fixture (`type='network'` cdrom without source).
- Key config/deps/risks/study: parser robustness case; risk is accepting malformed network sources silently.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-network-nbdkit.x86_64-latest.args`
- Purpose/integration: expected CLI when libvirt proxies network cdrom protocols via local nbdkit sockets.
- Key config/deps/risks/study: dependencies on nbdkit helper and per-disk UNIX sockets; risk is socket lifecycle/name mismatch.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-network-nbdkit.x86_64-latest.xml`
- Purpose/integration: normalized XML still expresses ftp/ftps/https sources; runtime adapter is hidden in args.
- Key config/deps/risks/study: includes auth secrets in XML; verifies abstraction boundary between XML model and runtime transport.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-network-nbdkit.xml`
- Purpose/integration: source fixture for nbdkit-mediated network cdrom.
- Key config/deps/risks/study: baseline for protocol/auth parsing and later proxying.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-network.x86_64-latest.args`
- Purpose/integration: expected direct QEMU network block drivers for ftp/ftps/https cdrom images.
- Key config/deps/risks/study: uses secret objects for password/cookie equivalents; risk is URL/auth encoding errors.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-network.x86_64-latest.xml`
- Purpose/integration: normalized XML for direct network cdrom usage.
- Key config/deps/risks/study: validates host/port, query, and `<auth>` translation to CLI secrets.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-network.xml`
- Purpose/integration: source fixture for network cdrom protocols.
- Key config/deps/risks/study: omits many defaults; round-trip should restore explicit controller/address info.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-tray.x86_64-latest.args`
- Purpose/integration: expected CLI for mixed boot menu and CD tray state (`tray='open'` on second cdrom).
- Key config/deps/risks/study: one bootable ISO + one open tray slot; risk is tray-state loss during normalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-tray.x86_64-latest.xml`
- Purpose/integration: normalized XML preserving tray-open on `hdd`, closed/default on `hdc`.
- Key config/deps/risks/study: checks bootorder + tray semantics coexist.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-tray.xml`
- Purpose/integration: source fixture with explicit `tray='closed'` and `tray='open'`.
- Key config/deps/risks/study: parser should canonicalize default-closed behavior without semantic drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-usb-empty.x86_64-latest.abi-update.args`
- Purpose/integration: ABI-update expected CLI for empty USB cdrom using `usb-bot` + `scsi-cd` device stack.
- Key config/deps/risks/study: tests QEMU ABI model generation, not validity policy; risk is controller-model regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-usb-empty.x86_64-latest.abi-update.xml`
- Purpose/integration: normalized ABI XML for usb-bot cdrom with readonly and USB address.
- Key config/deps/risks/study: captures device model synthesis even for policy-invalid config.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-usb-empty.x86_64-latest.err`
- Purpose/integration: negative validator expectation: empty USB disk is unsupported.
- Key config/deps/risks/study: policy-level rejection text; keep exact wording stable for tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom-usb-empty.xml`
- Purpose/integration: invalid source fixture (USB cdrom with no media source).
- Key config/deps/risks/study: ensures validator catches empties before launch generation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom.x86_64-latest.args`
- Purpose/integration: expected CLI for mixed cdrom media types (host cdrom, file iso, two empty trays).
- Key config/deps/risks/study: includes cache behavior on empty cdrom (`write-cache` path maps to cache none); risk is wrong defaults for empty optical drives.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom.x86_64-latest.xml`
- Purpose/integration: normalized XML representing four IDE cdrom slots with readonly semantics.
- Key config/deps/risks/study: validates host_device vs file mapping and default empty slot handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-cdrom.xml`
- Purpose/integration: source fixture for general cdrom handling.
- Key config/deps/risks/study: baseline for empty-device canonicalization and driver defaulting.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-copy_on_read.x86_64-latest.args`
- Purpose/integration: expected CLI using explicit `copy-on-read` blockdev filter node.
- Key config/deps/risks/study: dependency on layered block graph (`storage -> format -> copy-on-read`); risk is filter placement/ordering bugs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-copy_on_read.x86_64-latest.xml`
- Purpose/integration: normalized XML with `<driver ... copy_on_read='on'/>`.
- Key config/deps/risks/study: confirms XML attribute maps to dedicated QEMU filter driver.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-copy_on_read.xml`
- Purpose/integration: source fixture for copy-on-read feature.
- Key config/deps/risks/study: useful for study of non-format block filters in libvirt pipeline.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-detect-zeroes.x86_64-latest.args`
- Purpose/integration: expected CLI for `detect-zeroes` modes (`unmap/on/off`) with backing chains and cdrom case.
- Key config/deps/risks/study: set both `discard` and `detect-zeroes` at format/storage nodes; risk is mode coercion (e.g., cdrom `on` becoming `unmap`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-detect-zeroes.x86_64-latest.xml`
- Purpose/integration: normalized XML showing per-disk detect_zeroes behavior.
- Key config/deps/risks/study: includes backingStore on three virtio disks plus cdrom; validates policy across writable vs readonly media.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-detect-zeroes.xml`
- Purpose/integration: source fixture for detect-zeroes translation.
- Key config/deps/risks/study: close to latest; good regression anchor for attribute-name mapping (`detect_zeroes` vs QEMU `detect-zeroes`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-device-lun-type-invalid.x86_64-latest.err`
- Purpose/integration: expected validator error when `device='lun'` is used with non-block disk type.
- Key config/deps/risks/study: enforces disk-type/device compatibility matrix.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-device-lun-type-invalid.xml`
- Purpose/integration: invalid fixture (`type='file' device='lun'`).
- Key config/deps/risks/study: also carries `rawio='yes'`; ensures core type check happens before optional flags.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-discard.x86_64-latest.args`
- Purpose/integration: expected CLI for discard modes (`unmap` on qcow2 disk, `ignore` on cdrom raw).
- Key config/deps/risks/study: maps into blockdev `discard` and format options; risk is incorrect fallback when driver partially specified.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-discard.x86_64-latest.xml`
- Purpose/integration: normalized XML for discard mapping.
- Key config/deps/risks/study: confirms cdrom can carry discard policy in driver XML even when readonly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-discard.xml`
- Purpose/integration: source fixture with intentionally atypical element order.
- Key config/deps/risks/study: parser resilience case; risk is order-sensitive bugs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-discard_no_unref.x86_64-latest.args`
- Purpose/integration: expected CLI for qcow2 `discard-no-unref=true`.
- Key config/deps/risks/study: key option emitted at qcow2 format blockdev; dependency on qcow2-specific feature support.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-discard_no_unref.x86_64-latest.xml`
- Purpose/integration: normalized XML with `discard_no_unref='on'`.
- Key config/deps/risks/study: validates attribute survives XML->CLI conversion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-discard_no_unref.xml`
- Purpose/integration: source fixture with unusual element ordering.
- Key config/deps/risks/study: ensures parser canonicalizes while preserving discard_no_unref semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-encryption-wrong.x86_64-latest.err`
- Purpose/integration: expected error for unsupported encrypted format (`vmdk`).
- Key config/deps/risks/study: validator guards encryption support limited to raw/qcow2.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-encryption-wrong.xml`
- Purpose/integration: invalid encryption fixture with LUKS secret under vmdk disk source.
- Key config/deps/risks/study: checks early format gate before secret processing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-error-policy-s390x.s390x-latest.args`
- Purpose/integration: expected s390x CLI for disk `error_policy`/`rerror_policy` mapping on `virtio-blk-ccw`.
- Key config/deps/risks/study: key symbols `werror`/`rerror`, ccw devnos; architecture-specific dependency on s390 machine/device model.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-error-policy-s390x.s390x-latest.xml`
- Purpose/integration: normalized s390x XML including ccw addresses and panic model.
- Key config/deps/risks/study: validates same policy semantics as x86 but different bus/address family.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-error-policy-s390x.xml`
- Purpose/integration: source fixture for s390x policy handling.
- Key config/deps/risks/study: minimal controllers in source; latest output adds platform defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-error-policy.x86_64-latest.args`
- Purpose/integration: expected x86 CLI for stop/enospc/report+ignore disk error handling.
- Key config/deps/risks/study: maps XML `error_policy` to device `werror` and optional `rerror`; risk is wrong enum translation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-error-policy.x86_64-latest.xml`
- Purpose/integration: normalized XML for three IDE disks with varied policies.
- Key config/deps/risks/study: confirms cache none + policy settings coexist.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-error-policy.xml`
- Purpose/integration: source fixture for x86 error policy mapping.
- Key config/deps/risks/study: regression pair with latest output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fdc-incompatible-address.x86_64-latest.err`
- Purpose/integration: expected error for floppy/fdc disk using invalid PCI address type.
- Key config/deps/risks/study: address-validator path for bus-specific allowed address kinds.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fdc-incompatible-address.xml`
- Purpose/integration: invalid fixture with `<target bus='fdc'>` and `<address type='pci'>`.
- Key config/deps/risks/study: checks strong bus/address consistency rules.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-pseries.ppc64-latest.err`
- Purpose/integration: expected error on pseries machine not supporting floppy devices.
- Key config/deps/risks/study: machine-capability gate test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-pseries.xml`
- Purpose/integration: invalid ppc64 fixture with two floppy disks on fdc.
- Key config/deps/risks/study: dependency on architecture/machine lookup; risk is capability table drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-q35.x86_64-latest.args`
- Purpose/integration: expected q35 CLI with ISA FDC plus floppy devices and added root ports/watchdog defaults.
- Key config/deps/risks/study: key symbols include `isa-fdc`, `floppy`, q35 PCIe topology; risk is controller auto-injection mismatch.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-q35.x86_64-latest.xml`
- Purpose/integration: normalized q35 XML reflecting expanded controller graph.
- Key config/deps/risks/study: validates floppy support on q35 via fdc controller and enriched default devices.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-q35.xml`
- Purpose/integration: source fixture for q35 floppy handling before full default expansion.
- Key config/deps/risks/study: compares against latest to study default device materialization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-tray.x86_64-latest.args`
- Purpose/integration: expected CLI for floppy tray-state scenario with one physical fd and one image.
- Key config/deps/risks/study: second floppy source maps with open tray in XML; risk is tray ignored in backend.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-tray.x86_64-latest.xml`
- Purpose/integration: normalized XML preserving `tray='open'` on `fdb` and default closed on `fda`.
- Key config/deps/risks/study: tests floppy-specific tray semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy-tray.xml`
- Purpose/integration: source fixture explicitly setting tray states.
- Key config/deps/risks/study: normalization should drop explicit closed but keep open.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy.x86_64-latest.args`
- Purpose/integration: expected baseline CLI for floppy devices (no tray state overrides).
- Key config/deps/risks/study: host_device + file-backed floppy mapping to `floppy` devices.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy.x86_64-latest.xml`
- Purpose/integration: normalized baseline floppy XML with fdc controller.
- Key config/deps/risks/study: validates mixed block/file floppy sources.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-floppy.xml`
- Purpose/integration: source fixture for standard floppy case.
- Key config/deps/risks/study: regression anchor for fdc path across parser/emitter.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-cow.x86_64-latest.err`
- Purpose/integration: expected rejection of unsupported `cow` format.
- Key config/deps/risks/study: format whitelist validation test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-cow.xml`
- Purpose/integration: invalid fixture specifying `<driver type='cow'/>`.
- Key config/deps/risks/study: ensures legacy/obsolete formats are blocked.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-dir.x86_64-latest.err`
- Purpose/integration: expected error advising disk `type='dir'` instead of storage format `dir`.
- Key config/deps/risks/study: distinguishes transport/type vs image format in validation layer.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-dir.xml`
- Purpose/integration: invalid fixture using `<driver type='dir'/>` on block disk.
- Key config/deps/risks/study: catches misuse of directory semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-iso.x86_64-latest.err`
- Purpose/integration: expected error that `iso` format must be expressed as `raw`.
- Key config/deps/risks/study: format canonicalization policy test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-iso.xml`
- Purpose/integration: invalid fixture with `<driver type='iso'/>`.
- Key config/deps/risks/study: ensures compatibility aliases are rejected where required.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-qcow.x86_64-latest.args`
- Purpose/integration: expected CLI translating accepted qcow alias to qcow2 backend.
- Key config/deps/risks/study: blockdev emits `driver":"qcow2"` for disk while cdrom remains raw; risk is alias mapping regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-qcow.x86_64-latest.xml`
- Purpose/integration: normalized XML showing qcow2 effective format.
- Key config/deps/risks/study: verifies canonical output from older/alias input.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-fmt-qcow.xml`
- Purpose/integration: source fixture for qcow/qcow2 compatibility path.
- Key config/deps/risks/study: check for silent upgrade semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-geometry.x86_64-latest.args`
- Purpose/integration: expected CLI mapping `<geometry>` to IDE device CHS and translation fields.
- Key config/deps/risks/study: `cyls/heads/secs/bios-chs-trans`; risk is overflow/invalid CHS normalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-geometry.x86_64-latest.xml`
- Purpose/integration: normalized XML with explicit geometry.
- Key config/deps/risks/study: confirms geometry only relevant on compatible bus/device types.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-geometry.xml`
- Purpose/integration: source geometry fixture with less explicit address fields.
- Key config/deps/risks/study: parser should fill missing defaults and preserve geometry.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-hostdev-scsi-address-conflict.x86_64-latest.err`
- Purpose/integration: expected error for disk target naming conflict with SCSI hostdev address occupancy.
- Key config/deps/risks/study: validates global SCSI namespace/address collision detection.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-hostdev-scsi-address-conflict.xml`
- Purpose/integration: invalid fixture with disk `sda` and hostdev mapped to same unit.
- Key config/deps/risks/study: integration point between disk allocator and hostdev allocator.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-incompatible-address.x86_64-latest.err`
- Purpose/integration: expected error for IDE disk using PCI-type address.
- Key config/deps/risks/study: bus-specific address schema enforcement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-incompatible-address.xml`
- Purpose/integration: invalid fixture causing above address-type error.
- Key config/deps/risks/study: straightforward validator coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-split.x86_64-latest.args`
- Purpose/integration: expected CLI for IDE target naming split around unit positions (`hda` cdrom at unit1, `hdc` disk at unit2).
- Key config/deps/risks/study: tests libvirt target-name derivation vs explicit drive address; risk is wrong `hd*` mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-split.x86_64-latest.xml`
- Purpose/integration: normalized XML showing computed target dev names for IDE sparse units.
- Key config/deps/risks/study: validates address-to-target consistency.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-split.xml`
- Purpose/integration: source fixture for IDE split mapping.
- Key config/deps/risks/study: good study case for bus/unit naming algorithm.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-wwn.x86_64-latest.args`
- Purpose/integration: expected CLI carrying IDE disk serial and numeric WWN.
- Key config/deps/risks/study: WWN transformed from hex XML into integer device parameter; risk is endian/format conversion errors.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-wwn.x86_64-latest.xml`
- Purpose/integration: normalized XML with `<serial>` and hex `<wwn>`.
- Key config/deps/risks/study: checks identity metadata retention through parser/emitter.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ide-wwn.xml`
- Purpose/integration: source fixture for WWN/serial on IDE.
- Key config/deps/risks/study: baseline for WWN conversion and validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ioeventfd.x86_64-latest.args`
- Purpose/integration: expected CLI for disk and NIC ioeventfd toggles.
- Key config/deps/risks/study: `ioeventfd` true on virtio-blk, false on virtio-net; risk is cross-device option bleed.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ioeventfd.x86_64-latest.xml`
- Purpose/integration: normalized XML with disk `ioeventfd='on'` and interface driver `ioeventfd='off'`.
- Key config/deps/risks/study: tests consistent mapping in both storage and net subsystems.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-ioeventfd.xml`
- Purpose/integration: source fixture for ioeventfd behavior.
- Key config/deps/risks/study: includes minimal controllers; latest output expands defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-metadata-cache.x86_64-latest.args`
- Purpose/integration: expected CLI for qcow2 metadata cache sizing on active image and backing format.
- Key config/deps/risks/study: `cache-size` appears on format nodes only; risk is wrong unit conversion or applying to wrong layer.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-metadata-cache.x86_64-latest.xml`
- Purpose/integration: normalized XML with `<metadata_cache><max_size unit='bytes'>...`.
- Key config/deps/risks/study: verifies both top-level driver and backingStore format metadata cache propagation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-metadata-cache.xml`
- Purpose/integration: source fixture using mixed units (`bytes` implicit and `kiB` in backing).
- Key config/deps/risks/study: normalization converts backing `1024 kiB` to `1048576 bytes`; unit handling is key risk.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-mirror-old.x86_64-latest.args`
- Purpose/integration: expected CLI from runtime XML that contains legacy `<mirror>` info; launch ignores mirror jobs.
- Key config/deps/risks/study: no mirror-specific QEMU launch options present; mirror is migration/runtime metadata only.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-mirror-old.x86_64-latest.xml`
- Purpose/integration: normalized XML strips runtime `<mirror>` state while preserving base disks/backingStore.
- Key config/deps/risks/study: tests cleanup of transient mirror metadata during config normalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-mirror-old.xml`
- Purpose/integration: source fixture with old-style `<mirror file=... ready=.../>`.
- Key config/deps/risks/study: compatibility test for legacy mirror syntax ingestion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-mirror.x86_64-latest.args`
- Purpose/integration: expected CLI for modern mirror runtime XML after transient mirror data is omitted.
- Key config/deps/risks/study: same disks start without mirror options; risk is accidental launch-time mirror activation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-mirror.x86_64-latest.xml`
- Purpose/integration: normalized XML for mirror test with mirrors removed.
- Key config/deps/risks/study: validates that runtime migration job metadata does not persist to saved domain config.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-mirror.xml`
- Purpose/integration: source fixture with detailed modern `<mirror>` subtrees (type/job/ready/backing/index/metadata_cache).
- Key config/deps/risks/study: stress test for parser compatibility and transient-field pruning logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-missing-target-invalid.x86_64-latest.err`
- Purpose/integration: expected error when disk target info is absent.
- Key config/deps/risks/study: validates required-field checks before device addressing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-missing-target-invalid.xml`
- Purpose/integration: invalid fixture with two block disks missing `<target>`.
- Key config/deps/risks/study: confirms error references offending source path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-gluster.x86_64-9.1.0.args`
- Purpose/integration: expected QEMU 9.1-specific CLI for gluster network disks (raw and qcow2 layered).
- Key config/deps/risks/study: key symbols `driver":"gluster"`, volume/path, multi-host list, debug level; risk is version-specific arg drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-gluster.x86_64-9.1.0.xml`
- Purpose/integration: normalized XML for gluster sources with inet/unix hosts and qcow2 format on one disk.
- Key config/deps/risks/study: verifies host list canonicalization and format inference from path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-gluster.xml`
- Purpose/integration: source fixture with less explicit defaults (missing type/port in places).
- Key config/deps/risks/study: normalization adds defaults (port 24007 for second host); good study for protocol defaulting.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-http-nbdkit.x86_64-latest.args`
- Purpose/integration: expected CLI when HTTP/HTTPS network disks are proxied via nbdkit sockets.
- Key config/deps/risks/study: dependency on generated socket per disk; risk in auxiliary process orchestration.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-http-nbdkit.x86_64-latest.xml`
- Purpose/integration: normalized XML still models original http/https disks with timeout/readahead/cookies/ssl.
- Key config/deps/risks/study: separation of declarative source and runtime transport shim is key integration pattern.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-http-nbdkit.xml`
- Purpose/integration: source fixture for same scenario with partially implicit ports/escaping.
- Key config/deps/risks/study: cookie quoting/escaping normalization is important (`"blurb"` entity handling).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-http.x86_64-latest.args`
- Purpose/integration: expected direct HTTP/HTTPS blockdev CLI including timeout/readahead/cookie-secret/sslverify.
- Key config/deps/risks/study: secret objects hold cookie payloads; risk is URL query serialization and secret wiring errors.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-http.x86_64-latest.xml`
- Purpose/integration: normalized XML for HTTP family disks with cookies and SSL settings.
- Key config/deps/risks/study: confirms bidirectional mapping between `<cookies>/<ssl>` and blockdev parameters.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-http.xml`
- Purpose/integration: source fixture for HTTP disks.
- Key config/deps/risks/study: includes mixed quoting forms for cookies; normalization should preserve value semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-auth-secrettype-invalid.x86_64-latest.err`
- Purpose/integration: expected error for missing iSCSI secret type.
- Key config/deps/risks/study: auth validator requires explicit supported secret type.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-auth-secrettype-invalid.xml`
- Purpose/integration: invalid fixture with `<secret usage=...>` but no `type`.
- Key config/deps/risks/study: enforces strict auth schema.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-auth-wrong-secrettype.x86_64-latest.err`
- Purpose/integration: expected error for wrong secret type (`ceph`) on iSCSI auth.
- Key config/deps/risks/study: protocol-specific auth type gate.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-auth-wrong-secrettype.xml`
- Purpose/integration: invalid fixture exercising above mismatch.
- Key config/deps/risks/study: verifies error path before launch assembly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-zero-hosts-invalid.x86_64-latest.err`
- Purpose/integration: expected internal error when iSCSI source has zero hosts.
- Key config/deps/risks/study: iSCSI parser requires exactly one portal host.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-zero-hosts-invalid.x86_64-latest.xml`
- Purpose/integration: normalized invalid XML retaining no host entries.
- Key config/deps/risks/study: includes full device defaults; still should fail host-count check.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi-zero-hosts-invalid.xml`
- Purpose/integration: minimal invalid source fixture for missing iSCSI host.
- Key config/deps/risks/study: direct validator coverage of host cardinality.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi.x86_64-latest.args`
- Purpose/integration: expected comprehensive iSCSI CLI mapping for disk and LUN devices, CHAP auth, initiator IQN, mixed buses.
- Key config/deps/risks/study: key symbols `driver":"iscsi"`, portal/target/lun, auth secrets, `scsi-block` attachment; risk is target-name parsing (`iqn/...`), LUN extraction, and auth placement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi.x86_64-latest.xml`
- Purpose/integration: normalized XML for multiple iSCSI permutations.
- Key config/deps/risks/study: includes virtio disks and scsi LUNs with initiator/auth; validates wide protocol surface.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-iscsi.xml`
- Purpose/integration: source fixture with one intentionally abbreviated iSCSI name form.
- Key config/deps/risks/study: normalization resolves ambiguous source names to explicit `.../0` where needed.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-nbd.x86_64-latest.args`
- Purpose/integration: expected CLI for NBD variants (TCP v4/v6, UNIX socket, named exports, reconnect delay).
- Key config/deps/risks/study: key options `export`, `server`, `reconnect-delay`; risk is IPv6 formatting and reconnect support drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-nbd.x86_64-latest.xml`
- Purpose/integration: normalized XML for six NBD disks.
- Key config/deps/risks/study: maps export names and `<reconnect delay='10'/>`; good coverage of source permutations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-nbd.xml`
- Purpose/integration: source fixture for NBD handling.
- Key config/deps/risks/study: includes one driver without type; normalization should default to raw.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-nfs.x86_64-latest.args`
- Purpose/integration: expected CLI for NFS disks with uid/gid identity and qcow2 backing over NFS.
- Key config/deps/risks/study: uses blockdev `driver":"nfs"` plus qcow2 format node/backing; risk is identity sign/format and cache policy mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-network-nfs.x86_64-latest.xml`
- Purpose/integration: normalized XML for NFS raw disk and NFS-backed qcow2 chain.
- Key config/deps/risks/study: `<identity user='+uid' group='+gid'/>` normalization and nested network backingStore are key study points.

