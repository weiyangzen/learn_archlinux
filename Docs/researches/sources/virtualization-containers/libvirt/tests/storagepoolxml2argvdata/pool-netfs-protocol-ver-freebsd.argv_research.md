# Research: sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-protocol-ver-freebsd.argv

Source group: `group-029828-9d8433ab4770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-fs-freebsd.argv`
- Purpose: Golden argv fixture for a filesystem storage pool mount on FreeBSD-flavored expectations.
- Important symbols/config: `mount -o nosuid,noexec -t ext3 /dev/sda6 /mnt`.
- Dependencies: System `mount`, ext3 support, block device `/dev/sda6`.
- Integration role: Verifies XML-to-command generation adds FreeBSD security options (`nosuid,noexec`) for FS pools.
- Risks/study notes: OS-specific option drift can break tests; compare against Linux/base variants to confirm conditional option injection.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-fs-linux.argv`
- Purpose: Linux-specific golden argv for filesystem pool mount.
- Important symbols/config: `mount -o nodev,nosuid,noexec -t ext3 /dev/sda6 /mnt`.
- Dependencies: `mount`, ext3 support, `/dev/sda6`.
- Integration role: Confirms Linux path adds `nodev` in addition to `nosuid,noexec`.
- Risks/study notes: Security defaults are platform-dependent; regression likely if option ordering/content changes.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-fs.argv`
- Purpose: Baseline (non-OS-specialized) FS pool mount argv fixture.
- Important symbols/config: `mount -t ext3 /dev/sda6 /mnt`.
- Dependencies: `mount`, ext3, device path.
- Integration role: Reference case without implicit hardening options.
- Risks/study notes: Useful control case to isolate behavior added only in `*-linux`/`*-freebsd` variants.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-logical-create.argv`
- Purpose: Golden argv for logical storage pool activation/create flow.
- Important symbols/config: `vgchange -aly HostVG`.
- Dependencies: LVM userspace (`vgchange`), volume group `HostVG`.
- Integration role: Validates logical pool XML maps to LVM activation command.
- Risks/study notes: Fixture assumes VG name resolution; rename/normalization logic changes can cause failures.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-logical-noname.argv`
- Purpose: Negative/edge naming variant for logical pool command generation.
- Important symbols/config: `vgchange -aly zily`.
- Dependencies: `vgchange`, VG name parsing.
- Integration role: Checks fallback/alternate VG name handling in XML conversion.
- Risks/study notes: Name-source precedence is likely under test; ensure parser behavior is explicit in companion XML fixture.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-logical-nopath.argv`
- Purpose: Logical pool variant where path metadata is absent but command still targets VG.
- Important symbols/config: `vgchange -aly HostVG`.
- Dependencies: LVM tooling.
- Integration role: Ensures path absence does not affect VG activation argv.
- Risks/study notes: Can mask path-validation bugs if only argv is asserted.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-logical.argv`
- Purpose: Canonical logical pool argv fixture.
- Important symbols/config: `vgchange -aly HostVG`.
- Dependencies: `vgchange`.
- Integration role: Baseline logical pool mapping for regression checks.
- Risks/study notes: Duplicates with other logical fixtures imply behavior invariants across XML permutations.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-auto-freebsd.argv`
- Purpose: FreeBSD-specific netfs auto-type mount fixture.
- Important symbols/config: `mount -o nosuid,noexec localhost:/var/lib/libvirt/images /mnt`.
- Dependencies: `mount`, network export availability.
- Integration role: Verifies auto-detected netfs command omits `-t` but includes FreeBSD security options.
- Risks/study notes: Auto protocol inference is implicit; behavior may differ by platform/runtime mount defaults.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-auto-linux.argv`
- Purpose: Linux-specific netfs auto mount golden argv.
- Important symbols/config: `mount -o nodev,nosuid,noexec localhost:/var/lib/libvirt/images /mnt`.
- Dependencies: `mount`, reachable export.
- Integration role: Confirms Linux hardening options are injected for auto netfs mode.
- Risks/study notes: Option-set divergence vs explicit `-t nfs` fixture is a key comparison point.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-auto.argv`
- Purpose: Baseline auto netfs mount fixture.
- Important symbols/config: `mount localhost:/var/lib/libvirt/images /mnt`.
- Dependencies: `mount`.
- Integration role: Control case for auto-type mounts without OS hardening.
- Risks/study notes: Sensitive to command-shaping rules (presence/absence of `-t` and `-o`).

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-cifs-freebsd.argv`
- Purpose: FreeBSD-specific CIFS netfs mount fixture.
- Important symbols/config: `mount -o nosuid,noexec,guest -t cifs //example.com/samba_share /mnt/cifs`.
- Dependencies: CIFS mount support, SMB share accessibility.
- Integration role: Validates CIFS protocol plus guest auth and FreeBSD security options.
- Risks/study notes: Option compatibility may vary across mount helpers; comma-joined option ordering can be brittle in tests.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-cifs-linux.argv`
- Purpose: Linux-specific CIFS mount argv fixture.
- Important symbols/config: `mount -o nodev,nosuid,noexec,guest -t cifs //example.com/samba_share /mnt/cifs`.
- Dependencies: Linux CIFS client tools/kernel support.
- Integration role: Checks Linux security option augmentation for CIFS pools.
- Risks/study notes: `nodev` presence is the key Linux delta; any normalization logic may alter expected string.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-cifs.argv`
- Purpose: Baseline CIFS mount fixture.
- Important symbols/config: `mount -o guest -t cifs //example.com/samba_share /mnt/cifs`.
- Dependencies: CIFS support.
- Integration role: Core protocol mapping test without OS-added hardening flags.
- Risks/study notes: Useful to separate explicit user mount options (`guest`) from platform defaults.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-freebsd.argv`
- Purpose: FreeBSD-specific NFS netfs mount fixture.
- Important symbols/config: `mount -o nosuid,noexec -t nfs localhost:/var/lib/libvirt/images /mnt`.
- Dependencies: NFS client support.
- Integration role: Ensures explicit NFS mode receives FreeBSD security options.
- Risks/study notes: Compare with `pool-netfs.argv` for platform-only deltas.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-gluster-freebsd.argv`
- Purpose: FreeBSD-specific glusterfs mount fixture.
- Important symbols/config: `mount -o nosuid,noexec,direct-io-mode=1 -t glusterfs example.com:/volume /mnt/gluster`.
- Dependencies: glusterfs client mount support.
- Integration role: Validates protocol-specific option (`direct-io-mode=1`) is merged with FreeBSD hardening flags.
- Risks/study notes: Mixed generic/security/protocol options can expose option-merging bugs.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-gluster-linux.argv`
- Purpose: Linux-specific glusterfs mount fixture.
- Important symbols/config: `mount -o nodev,nosuid,noexec,direct-io-mode=1 -t glusterfs example.com:/volume /mnt/gluster`.
- Dependencies: glusterfs client stack.
- Integration role: Confirms Linux option union (`nodev` + protocol-specific direct I/O).
- Risks/study notes: Good case for testing deterministic option ordering across injected and user-supplied options.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-gluster.argv`
- Purpose: Baseline glusterfs mount fixture.
- Important symbols/config: `mount -o direct-io-mode=1 -t glusterfs example.com:/volume /mnt/gluster`.
- Dependencies: glusterfs mount capability.
- Integration role: Baseline protocol mapping for gluster pools.
- Risks/study notes: Establishes that `direct-io-mode=1` is intentional protocol config, not OS-derived behavior.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-linux.argv`
- Purpose: Linux-specific NFS netfs mount fixture.
- Important symbols/config: `mount -o nodev,nosuid,noexec -t nfs localhost:/var/lib/libvirt/images /mnt`.
- Dependencies: Linux NFS client.
- Integration role: Verifies Linux hardening flags for explicit NFS pool mounts.
- Risks/study notes: Platform-specific policy fixture; susceptible to future security-default policy changes.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-ns-mountopts-freebsd.argv`
- Purpose: FreeBSD NFS fixture with namespace/user mount options.
- Important symbols/config: `-o nosuid,noexec,nfsvers=3,sync,lazytime -t nfs`.
- Dependencies: NFS option support in mount implementation.
- Integration role: Tests option concatenation between OS defaults and XML-provided mount options.
- Risks/study notes: `lazytime`/`sync` semantics may differ by OS/kernel; fixture asserts argv formation, not runtime validity.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-ns-mountopts-linux.argv`
- Purpose: Linux NFS fixture with explicit mount options plus Linux hardening defaults.
- Important symbols/config: `-o nodev,nosuid,noexec,nfsvers=3,sync,lazytime -t nfs`.
- Dependencies: Linux NFS/mount option parser.
- Integration role: Validates merge behavior for user options with Linux security options.
- Risks/study notes: High sensitivity to option ordering/deduplication logic in argv builder.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-ns-mountopts.argv`
- Purpose: Baseline NFS mount-options fixture without OS hardening injection.
- Important symbols/config: `-o nfsvers=3,sync,lazytime -t nfs`.
- Dependencies: NFS mount option handling.
- Integration role: Control for mount option pass-through from XML.
- Risks/study notes: Distinguishes explicit XML mount options from implicit platform defaults.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-protocol-ver-freebsd.argv`
- Purpose: FreeBSD NFS fixture testing explicit protocol version.
- Important symbols/config: `-o nosuid,noexec,nfsvers=4.1 -t nfs`.
- Dependencies: NFSv4.1-capable client stack.
- Integration role: Ensures protocol-version option is preserved with FreeBSD security defaults.
- Risks/study notes: Version formatting (`4.1`) must remain exact; parser normalization bugs are likely failure points.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-protocol-ver-linux.argv`
- Purpose: Linux counterpart for explicit NFS protocol-version mount.
- Important symbols/config: `-o nodev,nosuid,noexec,nfsvers=4.1 -t nfs`.
- Dependencies: Linux NFSv4.1 support.
- Integration role: Verifies Linux hardening + version option composition.
- Risks/study notes: Compare against non-versioned Linux fixture to isolate version-specific argv changes.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs-protocol-ver.argv`
- Purpose: Baseline NFS protocol-version fixture.
- Important symbols/config: `-o nfsvers=4.1 -t nfs`.
- Dependencies: NFS client option support.
- Integration role: Core assertion that XML protocol version maps to `nfsvers` mount option.
- Risks/study notes: Works as a minimal regression check for version option emission.

### `sources/virtualization-containers/libvirt/tests/storagepoolxml2argvdata/pool-netfs.argv`
- Purpose: Canonical baseline explicit NFS mount fixture.
- Important symbols/config: `mount -t nfs localhost:/var/lib/libvirt/images /mnt`.
- Dependencies: `mount`, NFS client.
- Integration role: Foundational netfs mapping case; other variants layer options/platform behavior onto this.
- Risks/study notes: Good anchor for diff-based review of protocol, mountopt, and OS-specific fixture families.

