# Research: sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/systemd-fsck-root.service

Source group: `group-009076-b3c578d75696`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sysroot-usr.mount`  
**Purpose**  
Expected generated mount unit that bind-mounts `/sysusr/usr` onto `/sysroot/usr` during initrd boot preparation.

**Important symbols / configuration**  
- `Before=initrd-fs.target`: ensures bind mount is ready before generic initrd fs target completes.  
- `SourcePath=/etc/fstab`: traceability to fstab input.  
- `[Mount] What=/sysusr/usr`, `Where=/sysroot/usr`, `Options=bind`: expresses a bind relationship, not a new block-device mount.

**Dependencies**  
- No explicit `After=` here; ordering is mainly via `Before=initrd-fs.target`.  
- Implicitly depends on `/sysusr/usr` existing (provided by another mount unit).

**Integration role**  
Bridges a separately mounted `/usr` tree into the sysroot layout expected for pivot/switch-root flow.

**Risks / edge cases**  
- If `sysusr-usr.mount` is delayed or fails, this bind mount may fail.  
- Missing target directory structure in initrd can break boot handoff.

**Study notes**  
This unit demonstrates how generator output models split-`/usr` initrd setups with a final bind into `/sysroot`.

---

### `sysroot.mount`  
**Purpose**  
Expected root sysroot mount unit for initrd, mounting `/dev/sdx1` on `/sysroot`.

**Important symbols / configuration**  
- `Before=initrd-root-fs.target`: root fs must be ready before root-fs target.  
- `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: enforces fsck before mount completion path.  
- `After=blockdev@dev-sdx1.target`: waits for block device readiness.  
- `[Mount] What=/dev/sdx1`, `Where=/sysroot`.

**Dependencies**  
- Hard requirement on generated `systemd-fsck-root.service`.  
- Ordering dependency on `blockdev@dev-sdx1.target`.

**Integration role**  
Core initrd root assembly unit: establishes the main sysroot tree consumed by later boot stages.

**Risks / edge cases**  
- Device naming (`/dev/sdx1`) fragility in real systems if not stabilized via UUID/LABEL.  
- Fsck failure blocks root mount and boot progression.

**Study notes**  
Shows generator coupling between root mount entries and dedicated fsck unit generation.

---

### `systemd-fsck-root.service`  
**Purpose**  
Expected generated fsck service for root device `/dev/sdx1` in initrd context.

**Important symbols / configuration**  
- `DefaultDependencies=no`: explicit early-boot dependency model.  
- `BindsTo=dev-sdx1.device`: service lifecycle tied to device presence.  
- `After=initrd-root-device.target local-fs-pre.target dev-sdx1.device`: waits for device and pre-fs stage.  
- `ExecStart=/usr/lib/systemd/systemd-fsck /dev/sdx1`.  
- `Type=oneshot`, `RemainAfterExit=yes`, `TimeoutSec=infinity`.  
- `ImportCredential=fsck.*`: supports credential-driven fsck behavior.

**Dependencies**  
- Device unit: `dev-sdx1.device`.  
- Interacts with shutdown ordering via `Conflicts=shutdown.target` and `Before=shutdown.target`.

**Integration role**  
Validation gate before `sysroot.mount`; ensures filesystem consistency check happens in initrd boot graph.

**Risks / edge cases**  
- Infinite timeout can stall boot indefinitely on problematic media.  
- Tight device binding means transient device loss impacts service state directly.

**Study notes**  
Good example of generator-produced early-boot fsck service with explicit ordering and no default deps.

---

### `sysusr-usr.mount`  
**Purpose**  
Expected generated mount unit for separate `/usr` source device `/dev/sdx2` onto `/sysusr/usr` during initrd.

**Important symbols / configuration**  
- `Before=initrd-usr-fs.target`: ensures `/usr` fs is prepared before usr target.  
- `After=blockdev@dev-sdx2.target`: waits for source block device.  
- `[Mount] What=/dev/sdx2`, `Where=/sysusr/usr`.

**Dependencies**  
- Ordering dependency on `blockdev@dev-sdx2.target`.  
- Functional downstream dependency from `sysroot-usr.mount` (bind source).

**Integration role**  
Provides the staged `/usr` mount that is later bind-mounted into `/sysroot/usr`, completing split-root composition.

**Risks / edge cases**  
- Failure here cascades into `sysroot-usr.mount` failure and incomplete sysroot.  
- As with root mount, raw `/dev/sdX` naming can be brittle outside deterministic test setups.

**Study notes**  
Represents the “separate `/usr` partition” branch in generator behavior under initrd sysroot tests.

