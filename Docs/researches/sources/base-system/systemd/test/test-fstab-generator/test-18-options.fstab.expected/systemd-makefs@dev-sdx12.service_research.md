# Research: sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected/systemd-makefs@dev-sdx12.service

Source group: `group-009084-10a4f07559aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `mnt-after.mount`
- **Purpose:** Expected generated mount unit validating `x-systemd.after=` translation from `fstab`.
- **Important symbols/config:** `After=foo.service`; `Before=local-fs.target`; mount `What=/dev/sdx3`, `Where=/mnt/after`, `Options=x-systemd.after=foo.service`.
- **Dependencies:** Ordered after both `foo.service` and `blockdev@dev-sdx3.target`.
- **Integration role:** Confirms generator injects explicit post-order constraint while keeping normal local-fs ordering.
- **Risks:** Misordered startup if `After=` is dropped/ignored.
- **Study notes:** Compare with `mnt-before.mount` to understand directional ordering mapping.

### `mnt-automount1.automount`
- **Purpose:** Expected automount companion for `x-systemd.automount` with idle timeout.
- **Important symbols/config:** `[Automount] Where=/mnt/automount1`, `TimeoutIdleSec=30min`.
- **Dependencies:** Minimal; no explicit ordering beyond defaults.
- **Integration role:** Validates timeout normalization (`30m` -> `30min`) in automount unit.
- **Risks:** Missing timeout mapping can keep mounts active unnecessarily.
- **Study notes:** Cross-check with paired `.mount` for source options.

### `mnt-automount1.mount`
- **Purpose:** Backing mount unit for `/mnt/automount1` when automount triggers.
- **Important symbols/config:** `Options=x-systemd.automount,x-systemd.idle-timeout=30m`; `Before=local-fs.target`.
- **Dependencies:** `After=blockdev@dev-sdx9.target`.
- **Integration role:** Ensures automount option remains in mount metadata while automount behavior is split into `.automount`.
- **Risks:** Incorrect split can cause eager mount or no automount activation.
- **Study notes:** Pair behavior with `mnt-automount1.automount`.

### `mnt-automount2.automount`
- **Purpose:** Expected automount unit without idle timeout.
- **Important symbols/config:** `[Automount] Where=/mnt/automount2`.
- **Dependencies:** None explicit.
- **Integration role:** Confirms basic `x-systemd.automount` emits `.automount` even without timeout.
- **Risks:** Missing `.automount` would regress to regular mount semantics.
- **Study notes:** Contrast with automount1 for timeout field presence/absence.

### `mnt-automount2.mount`
- **Purpose:** Backing mount for automount2, also marked `nofail`.
- **Important symbols/config:** `Options=x-systemd.automount,nofail`; no `Before=local-fs.target`.
- **Dependencies:** `After=blockdev@dev-sdx10.target`.
- **Integration role:** Shows `nofail` suppresses strict local-fs boot ordering expectations.
- **Risks:** If `nofail` handling is wrong, boot may block on optional mount.
- **Study notes:** Compare to `mnt-nofail.mount` for same boot-criticality behavior.

### `mnt-before.mount`
- **Purpose:** Expected output for `x-systemd.before=`.
- **Important symbols/config:** `Before=foo.service` and `Before=local-fs.target`; option preserved.
- **Dependencies:** `After=blockdev@dev-sdx4.target`.
- **Integration role:** Verifies pre-order dependency injection.
- **Risks:** Ordering inversion could break service assumptions.
- **Study notes:** Symmetric test counterpart to `mnt-after.mount`.

### `mnt-growfs.mount`
- **Purpose:** Mount with `x-systemd.growfs` marker.
- **Important symbols/config:** `Options=x-systemd.growfs`; `Before=local-fs.target`.
- **Dependencies:** `After=blockdev@dev-sdx13.target`.
- **Integration role:** Confirms growfs directive is propagated into generated mount config.
- **Risks:** Missing linkage could skip intended online filesystem growth workflow.
- **Study notes:** Check related generated growfs service behavior in other test fixtures (not shown here).

### `mnt-mkfs.mount`
- **Purpose:** Mount requiring filesystem creation.
- **Important symbols/config:** `Type=ext4`; `Options=x-systemd.makefs`.
- **Dependencies:** `After=blockdev@dev-sdx12.target`, `Before=local-fs.target`; paired with `systemd-makefs@dev-sdx12.service`.
- **Integration role:** Verifies makefs option plus filesystem type propagate correctly.
- **Risks:** Wrong type or missing makefs orchestration can create/mount incorrect FS.
- **Study notes:** Read alongside `systemd-makefs@dev-sdx12.service`.

### `mnt-noauto.mount`
- **Purpose:** Expected mount for `noauto` entry.
- **Important symbols/config:** `Options=noauto` yet still `Before=local-fs.target` appears in this expected output.
- **Dependencies:** `After=blockdev@dev-sdx15.target`.
- **Integration role:** Captures generator’s exact output semantics for noauto in this test.
- **Risks:** Behavior interpretation can be subtle; ordering metadata may exist while activation stays manual.
- **Study notes:** Validate runtime enablement behavior separately from static unit text.

### `mnt-nofail.mount`
- **Purpose:** Expected mount unit for optional mount (`nofail`).
- **Important symbols/config:** `Options=nofail`; notably no `Before=local-fs.target`.
- **Dependencies:** `After=blockdev@dev-sdx16.target`.
- **Integration role:** Confirms `nofail` de-couples mount from critical boot path.
- **Risks:** Regression may reintroduce boot hard-failure on missing device.
- **Study notes:** Compare with non-`nofail` units to see target ordering differences.

### `mnt-pcrfs.mount`
- **Purpose:** Mount carrying `x-systemd.pcrfs`.
- **Important symbols/config:** `Options=x-systemd.pcrfs`; standard local-fs ordering.
- **Dependencies:** `After=blockdev@dev-sdx14.target`; `Before=local-fs.target`.
- **Integration role:** Ensures pcrfs option is preserved in generated unit.
- **Risks:** Dropped option may break measured-boot or attestation flows relying on PCR FS integration.
- **Study notes:** Requires broader systemd docs/context to interpret runtime side effects.

### `mnt-reqmounts.mount`
- **Purpose:** Validate `x-systemd.requires-mounts-for=`.
- **Important symbols/config:** `RequiresMountsFor=/hoge`; option preserved.
- **Dependencies:** `After=blockdev@dev-sdx6.target`; `Before=local-fs.target`.
- **Integration role:** Tests translation from fstab option to unit-level mount requirement chain.
- **Risks:** Missing `RequiresMountsFor` causes late failures when path dependencies are unmet.
- **Study notes:** Useful example of option mapping to a different unit directive.

### `mnt-requiredby.mount`
- **Purpose:** Mount tied to consumer via `x-systemd.required-by=foo.service`.
- **Important symbols/config:** `DefaultDependencies=no`, `Conflicts=umount.target`, `Before=umount.target`.
- **Dependencies:** `After=blockdev@dev-sdx8.target`; shutdown-order hardening applied.
- **Integration role:** Shows required-by changes dependency model away from default local-fs wiring.
- **Risks:** Incorrect default dependency suppression can cause shutdown ordering bugs.
- **Study notes:** Compare with `mnt-wantedby.mount` for similar pattern.

### `mnt-requires.mount`
- **Purpose:** Validate `x-systemd.requires=foo.service`.
- **Important symbols/config:** `Requires=foo.service` and `After=foo.service`.
- **Dependencies:** Also `After=blockdev@dev-sdx5.target`, `Before=local-fs.target`.
- **Integration role:** Confirms both hard requirement and ordering edge are generated.
- **Risks:** Partial mapping (only `After` or only `Requires`) changes failure semantics.
- **Study notes:** Distinguish from `x-systemd.after=` (ordering only).

### `mnt-rwonly.mount`
- **Purpose:** Mount with `x-systemd.rw-only`.
- **Important symbols/config:** `ReadWriteOnly=yes` plus option retention.
- **Dependencies:** `After=blockdev@dev-sdx11.target`; `Before=local-fs.target`.
- **Integration role:** Confirms option becomes explicit mount-unit boolean.
- **Risks:** If not enforced, system may incorrectly fall back to read-only mount.
- **Study notes:** Good example where option maps to dedicated unit key.

### `mnt-timeout.mount`
- **Purpose:** Validate mount timeout option mapping.
- **Important symbols/config:** `TimeoutSec=10min`; source option `x-systemd.mount-timeout=10m`.
- **Dependencies:** `After=blockdev@dev-sdx2.target`; `Before=local-fs.target`.
- **Integration role:** Confirms duration normalization and mount timeout wiring.
- **Risks:** Bad timeout parsing can hang boot or timeout too aggressively.
- **Study notes:** Check parser behavior for other units/suffixes in related tests.

### `mnt-wantedby-automount.automount`
- **Purpose:** Automount unit corresponding to wanted-by automount case.
- **Important symbols/config:** `[Automount] Where=/mnt/wantedby-automount`.
- **Dependencies:** No explicit ones in unit body.
- **Integration role:** Verifies `.automount` is emitted when `x-systemd.wanted-by` coexists with `x-systemd.automount`.
- **Risks:** Mismatch between automount `Where` and mount `Where` would be critical.
- **Study notes:** Here `Where` differs from paired mount file path; likely intentional test edge.

### `mnt-wantedby-automount.mount`
- **Purpose:** Mount unit for wanted-by + automount combo.
- **Important symbols/config:** `DefaultDependencies=no`, `Conflicts=umount.target`, `Before=umount.target`; options include `x-systemd.wanted-by=foo.service,x-systemd.automount`.
- **Dependencies:** `After=blockdev@dev-sdx17.target`.
- **Integration role:** Tests non-default dependency mode with automount-enabled wanted-by binding.
- **Risks:** Complex option combos can create inconsistent lifecycle/shutdown behavior.
- **Study notes:** Compare with plain `mnt-wantedby.mount`.

### `mnt-wantedby.mount`
- **Purpose:** Mount tied via `x-systemd.wanted-by=foo.service`.
- **Important symbols/config:** `DefaultDependencies=no`; `Conflicts=umount.target`; `Before=umount.target`.
- **Dependencies:** `After=blockdev@dev-sdx7.target`.
- **Integration role:** Confirms wanted-by option shifts unit from standard local-fs integration.
- **Risks:** Incorrect handling may produce dangling mounts on shutdown.
- **Study notes:** Sibling case to required-by with weaker relationship semantics.

### `sysroot.mount`
- **Purpose:** Root filesystem mount in initrd context.
- **Important symbols/config:** `Where=/sysroot`; `Before=initrd-root-fs.target`; `Requires/After=systemd-fsck-root.service`.
- **Dependencies:** Also `After=blockdev@dev-sdx1.target`.
- **Integration role:** Validates root-mount pipeline includes fsck dependency in initrd boot stage.
- **Risks:** Missing fsck ordering may boot with unchecked root FS.
- **Study notes:** Pair with generated `systemd-fsck-root.service`.

### `systemd-fsck-root.service`
- **Purpose:** Generated fsck service for root device.
- **Important symbols/config:** `ExecStart=/usr/lib/systemd/systemd-fsck /dev/sdx1`; `Type=oneshot`; `RemainAfterExit=yes`; `ImportCredential=fsck.*`.
- **Dependencies:** `BindsTo=dev-sdx1.device`; `After=initrd-root-device.target local-fs-pre.target dev-sdx1.device`; shutdown conflict/order directives.
- **Integration role:** Prepares root filesystem integrity check before `sysroot.mount`.
- **Risks:** Device binding/order mistakes can skip fsck or race device availability.
- **Study notes:** Central for understanding generator’s initrd root path logic.

### `systemd-makefs@dev-sdx12.service`
- **Purpose:** Generated instance service to create FS on `/dev/sdx12` for `x-systemd.makefs`.
- **Important symbols/config:** `ExecStart=/usr/lib/systemd/systemd-makefs ext4 /dev/sdx12`; template-style `%i/%f`; `Type=oneshot`.
- **Dependencies:** `BindsTo=%i.device`; `After=%i.device`; `Before=systemd-fsck@%i.service mnt-mkfs.mount`; shutdown conflict ordering.
- **Integration role:** Ensures filesystem creation runs before fsck/mount of target.
- **Risks:** Wrong ordering can mount unformatted disk or fsck nonexistent FS.
- **Study notes:** Directly coupled to `mnt-mkfs.mount` test expectations.

