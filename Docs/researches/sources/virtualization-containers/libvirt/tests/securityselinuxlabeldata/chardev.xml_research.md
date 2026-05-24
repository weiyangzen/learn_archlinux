# Research: sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/chardev.xml

Source group: `group-029825-2a78cef3993e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/chardev.txt`
- Purpose: Expected SELinux relabel outcomes for character-device backends used by a VM (file, device node, FIFO, Unix sockets).
- Important symbols/config:
  - `path;label` pairs encode expected final context.
  - `/nolabel.sock;` has no label entry, matching `relabel='no'` behavior in XML.
  - `/altlabel.sock` expects custom type `svirt_image_custom_t`.
- Dependencies: Consumed alongside `chardev.xml` by test code that applies/checks SELinux labeling logic.
- Integration role: Assertion fixture for per-chardev relabel policy, including defaults and per-device overrides.
- Risks: Misreading empty label as missing test data rather than intentional “no relabel”; fragile if SELinux policy/type names change.
- Study notes: Compare each `.txt` row to corresponding `<serial>` source in XML to understand default vs explicit seclabel behavior.

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/chardev.xml`
- Purpose: Domain fixture defining multiple serial chardev transports to exercise SELinux labeling paths.
- Important symbols/config:
  - Global domain seclabel: `model="selinux" type="dynamic" relabel="yes"`, with process label `svirt_t` and image label `svirt_image_t` at `c41,c264`.
  - Serial variants: `file`, `pipe`, `dev`, `unix` (`bind` and `connect`).
  - Per-source overrides:
    - `relabel='no'` for `/nolabel.sock`.
    - implicit/default relabel on `/yeslabel.sock`.
    - explicit custom `<label>` on `/altlabel.sock`.
- Dependencies: SELinux-enabled libvirt/QEMU labeling code; matched expected output in `chardev.txt`.
- Integration role: Inputs for test coverage of chardev relabel decisions by backend type and per-device seclabel directives.
- Risks: Assumes SELinux model and category set stability; socket mode differences (`bind` vs `connect`) can be easy to overlook in behavior analysis.
- Study notes: Track precedence: per-device `<seclabel>` should override domain defaults where present.

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/disks.txt`
- Purpose: Expected SELinux label results for disk image files under different disk flags and seclabel settings.
- Important symbols/config:
  - Default relabel target: `svirt_image_t:s0:c41,c264` (`/plain.raw`).
  - Shareable disk expected at shared context `s0` (`/shared.raw`).
  - Readonly disk expected `virt_content_t` (`/readonly.raw`).
  - `/nolabel.raw;` indicates intentional no relabel.
  - `/altlabel.raw` expects custom `svirt_image_custom_t`.
- Dependencies: Paired with `disks.xml`; evaluated by SELinux relabel test harness.
- Integration role: Golden expected-state map for disk labeling matrix.
- Risks: Subtle semantic coupling between `<shareable/>`/`<readonly/>` and expected types; empty label rows can be misinterpreted.
- Study notes: Useful compact summary of libvirt disk labeling policy branches.

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/disks.xml`
- Purpose: Domain fixture covering disk SELinux relabel behavior across standard, shareable, readonly, no-relabel, and custom-label cases.
- Important symbols/config:
  - Five `disk` entries (`vda`-`vde`) with `raw` driver.
  - Policy-driving flags:
    - `<shareable/>` on `/shared.raw`.
    - `<readonly/>` on `/readonly.raw`.
    - `<seclabel model='selinux' relabel='no'/>` on `/nolabel.raw`.
    - explicit custom `<label>` with `relabel='yes'` on `/altlabel.raw`.
  - Domain-wide dynamic SELinux label/imagelabel baseline present.
- Dependencies: SELinux-aware storage labeling implementation; expected outputs in `disks.txt`.
- Integration role: Core test input for disk source relabel policy precedence and exceptions.
- Risks: Regression-prone area where storage semantics (shared/read-only) interact with MAC labeling; depends on stable interpretation of virt types.
- Study notes: Read in tandem with expected file to infer rule ordering (global defaults vs per-disk directives).

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/kernel.txt`
- Purpose: Expected SELinux contexts for direct kernel/initrd paths used in domain boot.
- Important symbols/config:
  - Both `/vmlinuz.raw` and `/initrd.raw` expected as `virt_content_t:s0`.
- Dependencies: Paired with `kernel.xml`; SELinux labeling checks for non-disk boot artifacts.
- Integration role: Verifies kernel/initrd handling differs from regular writable image labeling (`svirt_image_t`).
- Risks: Easy to conflate with disk-label policy; kernel artifact policy may vary if SELinux conventions evolve.
- Study notes: Highlights that boot binaries are treated as content, not VM-writable images.

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/kernel.xml`
- Purpose: Domain fixture for testing SELinux behavior when booting with explicit kernel/initrd files.
- Important symbols/config:
  - `<os><kernel>/vmlinuz.raw</kernel><initrd>/initrd.raw</initrd></os>`.
  - Domain SELinux block remains dynamic/relabel `yes` with `svirt_t` + `svirt_image_t`.
- Dependencies: Consumed with `kernel.txt` expected contexts.
- Integration role: Input that isolates kernel/initrd labeling path from disk/chardev paths.
- Risks: Test could mask assumptions if direct kernel boot path is uncommon in deployment; relies on SELinux type mapping to `virt_content_t`.
- Study notes: Compare against disk fixtures to understand artifact-class-specific labeling.

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/nfs.txt`
- Purpose: Expected failure-mode fixture for relabel attempt on NFS-backed storage.
- Important symbols/config:
  - `/nfs/plain.raw;EOPNOTSUPP` signals operation-not-supported instead of a label.
- Dependencies: Used with `nfs.xml`; depends on test harness interpreting symbolic errno outcomes.
- Integration role: Negative-path coverage for filesystems lacking xattr/label support.
- Risks: Environment sensitivity if NFS/export options or kernel behavior differ; errno expectations can drift across stacks.
- Study notes: Important for validating graceful handling of relabel failures, not just success paths.

## FILE: `sources/virtualization-containers/libvirt/tests/securityselinuxlabeldata/nfs.xml`
- Purpose: Domain fixture with a single NFS-hosted disk to trigger unsupported relabel behavior.
- Important symbols/config:
  - Disk source `/nfs/plain.raw`.
  - Standard domain SELinux dynamic relabel config is still enabled.
- Dependencies: Paired with `nfs.txt` expecting `EOPNOTSUPP`; requires SELinux relabel code path to attempt labeling and surface filesystem limitation.
- Integration role: Confirms libvirt test coverage includes MAC labeling error handling on unsupported backends.
- Risks: If test environment does not emulate NFS semantics correctly, result may not reproduce expected errno.
- Study notes: Serves as a boundary-condition fixture: policy requests relabel, storage backend rejects it.

