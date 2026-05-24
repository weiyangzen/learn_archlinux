# Research: sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-automount1.automount

Source group: `group-009099-effc7ba5a8fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `mnt-after.mount`
- **Purpose:** Expected generated mount unit validating `x-systemd.after=` translation from `/etc/fstab`.
- **Important symbols/config:** `After=foo.service`, `Before=local-fs.target`, `[Mount] What=/dev/sdx3`, `Where=/mnt/after`, `Options=x-systemd.after=foo.service`.
- **Dependencies:** Ordered after both `foo.service` and `blockdev@dev-sdx3.target`; no hard requirement on `foo.service` (ordering only).
- **Integration role:** Confirms fstab generator injects custom ordering edges while still wiring local filesystem boot sequencing.
- **Risks:** Misreading `After=` as dependency; if `foo.service` is absent/fails, mount ordering behavior may differ from expectations.
- **Study notes:** Compare with `mnt-requires.mount` to see ordering-only vs ordering+requirement behavior.

### `mnt-automount1.automount`
- **Purpose:** Expected automount unit validating automount option handling (idle timeout path).
- **Important symbols/config:** `[Automount] Where=/mnt/automount1`, `TimeoutIdleSec=30min`.
- **Dependencies:** Minimal explicit deps in this unit; pairing with corresponding `.mount` is implied by automount semantics.
- **Integration role:** Verifies generator emits `.automount` artifact with timeout policy from fstab option mapping.
- **Risks:** Without matching mount unit in test set, this file alone can hide coupling errors.
- **Study notes:** Check companion expected `.mount` in same test fixture for full automount wiring.

### `mnt-before.mount`
- **Purpose:** Expected generated mount unit validating `x-systemd.before=` mapping.
- **Important symbols/config:** `Before=foo.service`, `Before=local-fs.target`, `After=blockdev@dev-sdx4.target`, mount on `/mnt/before`.
- **Dependencies:** Device availability ordering via blockdev target; ordering edge ahead of `foo.service`.
- **Integration role:** Ensures generator can place mount earlier than a named unit while preserving boot target relationship.
- **Risks:** Aggressive `Before=` constraints can create ordering cycles in real systems.
- **Study notes:** Contrast with `mnt-after.mount` for inverse ordering semantics.

### `mnt-growfs.mount`
- **Purpose:** Validates pass-through/recognition of `x-systemd.growfs` in generated mount unit.
- **Important symbols/config:** `Options=x-systemd.growfs`, `After=blockdev@dev-sdx13.target`, `Before=local-fs.target`.
- **Dependencies:** Standard local-fs boot ordering plus device readiness.
- **Integration role:** Confirms generator preserves growfs marker for later systemd components to act on.
- **Risks:** If downstream growfs handling is missing, option becomes inert despite successful generation.
- **Study notes:** Follow where `x-systemd.growfs` is consumed (likely helper/service wiring outside this fixture).

### `mnt-mkfs.mount`
- **Purpose:** Validates `x-systemd.makefs` handling with explicit filesystem type.
- **Important symbols/config:** `Type=ext4`, `Options=x-systemd.makefs`, mount `/dev/sdx12` on `/mnt/mkfs`.
- **Dependencies:** Ordered after `blockdev@dev-sdx12.target`, before `local-fs.target`.
- **Integration role:** Confirms generator keeps makefs hint and FS type together for first-boot formatting workflows.
- **Risks:** Dangerous if applied to non-empty devices; tests only unit text, not operational safety.
- **Study notes:** Trace whether generator adds auxiliary makefs service dependencies in other expected units.

### `mnt-pcrfs.mount`
- **Purpose:** Validates `x-systemd.pcrfs` option propagation.
- **Important symbols/config:** `Options=x-systemd.pcrfs`, standard source/doc headers, local-fs ordering.
- **Dependencies:** Device-order dependency through `blockdev@dev-sdx14.target`.
- **Integration role:** Ensures generator emits mount metadata needed for PCR-related filesystem measurement workflows.
- **Risks:** Security expectations may be overstated if downstream PCR integration is not active.
- **Study notes:** Locate consumer logic for `x-systemd.pcrfs` to verify end-to-end effect.

### `mnt-reqmounts.mount`
- **Purpose:** Validates `x-systemd.requires-mounts-for=` conversion into unit-level mount prerequisite.
- **Important symbols/config:** `RequiresMountsFor=/hoge`, `Options=x-systemd.requires-mounts-for=/hoge`.
- **Dependencies:** Adds mount-path dependency semantics in addition to block device ordering.
- **Integration role:** Tests generator’s ability to translate fstab option into canonical `RequiresMountsFor=` directive.
- **Risks:** Hidden boot delays/failures if required path mount chain is unavailable.
- **Study notes:** Inspect resolution behavior when `/hoge` itself is remote or late-mounted.

### `mnt-requires.mount`
- **Purpose:** Validates `x-systemd.requires=` mapping to both dependency and ordering.
- **Important symbols/config:** `Requires=foo.service` plus `After=foo.service`; mount `/dev/sdx5` on `/mnt/requires`.
- **Dependencies:** Hard dependency on `foo.service` and ordering after it; also after block device target.
- **Integration role:** Confirms generator emits stronger coupling than `x-systemd.after=` case.
- **Risks:** Boot can fail or mount skipped if required unit fails/missing.
- **Study notes:** Useful reference for testing failure propagation semantics in systemd graph.

### `mnt-rwonly.mount`
- **Purpose:** Validates `x-systemd.rw-only` translation.
- **Important symbols/config:** `ReadWriteOnly=yes`, `Options=x-systemd.rw-only`.
- **Dependencies:** Standard block device and local-fs ordering.
- **Integration role:** Ensures generator sets explicit mount policy flag beyond raw option string.
- **Risks:** Systems that temporarily need RO fallback may fail mount under strict RW-only policy.
- **Study notes:** Check interaction with fsck/recovery modes where read-only remount is common.

### `mnt-timeout.mount`
- **Purpose:** Validates `x-systemd.mount-timeout=10m` conversion to native timeout directive.
- **Important symbols/config:** `TimeoutSec=10min` plus preserved original option string.
- **Dependencies:** Normal local mount ordering with device target.
- **Integration role:** Confirms parser normalizes shorthand (`10m`) into unit time syntax (`10min`).
- **Risks:** Timeout misconfiguration can stall boot or prematurely fail slow devices.
- **Study notes:** Compare timeout normalization across units/options for consistency (seconds/minutes edge cases).

