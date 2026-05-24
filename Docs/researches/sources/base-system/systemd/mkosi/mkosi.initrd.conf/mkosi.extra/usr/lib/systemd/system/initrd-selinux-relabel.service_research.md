# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrd-selinux-relabel.service

Source group: `group-008533-cc102b9fcf53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `encrypted-var.service`
**Purpose**  
Adds an encrypted `/var` partition to the target root disk during initrd, using `systemd-repart`.

**Important symbols/configuration**  
- `ExecStart=systemd-repart --definitions /usr/lib/encrypted-var.repart.d --key-file %d/keyfile --dry-run=no /sysroot`
- `ImportCredential=keyfile` pulls a credential into `%d/keyfile`.
- `DefaultDependencies=no` with explicit boot ordering.
- `ConditionVirtualization=!container` prevents running in containers.

**Dependencies**  
- Wants/After: `modprobe@loop.service`, `modprobe@dm_mod.service`, `sysroot.mount`
- Before: `initrd-root-fs.target`, `shutdown.target`, `initrd-switch-root.target`
- Conflicts: `shutdown.target`, `initrd-switch-root.target`

**Integration role**  
Pre-switch-root provisioning step in initrd that prepares encrypted partition layout on `/sysroot` via repart definitions.

**Risks**  
- Missing/invalid credential keyfile causes failure.
- `--dry-run=no` makes real partition changes; dangerous if wrong target/path assumptions.
- Tight ordering/`DefaultDependencies=no` means mis-ordering can break boot flow.

**Study notes**  
- Inspect `/usr/lib/encrypted-var.repart.d` for exact partition spec and idempotency behavior.
- Confirm how credential delivery to initrd is configured in this mkosi setup.

---

### `initrd-run-initramfs.service`
**Purpose**  
Copies initrd filesystem into `/run/initramfs` to provide an “exitrd”-style runtime copy surviving later phases.

**Important symbols/configuration**  
- `AssertPathExists=/etc/initrd-release` gates execution to initrd environment.
- `ExecStart=cp -a --one-file-system /. /run/initramfs/`
- `RemainAfterExit=yes` keeps unit active state after completion.

**Dependencies**  
- `After=initrd.target`
- `Before=initrd-cleanup.service initrd-switch-root.target`
- `DefaultDependencies=no`

**Integration role**  
Creates preserved initrd content before cleanup/switch-root, useful for post-switch diagnostics or handoff patterns.

**Risks**  
- Broad copy of `/` may be costly in time/memory.
- `--one-file-system` avoids crossing mounts, but copy completeness depends on mount layout.
- Possible sensitivity exposure if secrets exist in initrd tree and later remain accessible.

**Study notes**  
- Validate whether `/run/initramfs` is consumed by later units/tools in this repo.
- Check cleanup/lifetime expectations for copied content after switch-root.

---

### `initrd-run-mount.service`
**Purpose**  
Demonstrates creating a bind mount under `/run` intended to survive initrd transition.

**Important symbols/configuration**  
- Creates `/run/initrd-mount-source` and `/run/initrd-mount-target`
- `mount -v --bind ...` establishes bind mount
- Copies `/etc/initrd-release` to target as `hello-world`

**Dependencies**  
- No explicit `[Unit]` ordering/dependencies beyond defaults shown.
- `Type=oneshot`, `RemainAfterExit=yes`.

**Integration role**  
Likely a test/example unit proving mount persistence semantics across switch-root.

**Risks**  
- No explicit ordering may make behavior timing-dependent.
- Non-idempotent directory creation (`mkdir` without `-p`) can fail if rerun.
- No teardown logic; leftover mount state may affect later boot/test phases.

**Study notes**  
- Determine whether this is test-only scaffolding versus production path.
- If productionized, add robust ordering, idempotency, and explicit unmount policy.

---

### `initrd-selinux-relabel.service`
**Purpose**  
Relabels `/sysroot` file contexts for SELinux during initrd before cleanup.

**Important symbols/configuration**  
- Conditional execution: `ConditionPathExists=/sysroot/etc/selinux/config`
- Shell command sources target config and runs `setfiles` with policy/context paths under `/sysroot`.
- Uses `-mFr /sysroot -T0 -c ... file_contexts /sysroot`

**Dependencies**  
- `After=initrd-root-fs.target initrd.target initrd-parse-etc.service remote-fs.target`
- `Before=initrd-cleanup.service`
- `DefaultDependencies=no`

**Integration role**  
Ensures target root has correct SELinux labels before leaving initrd, reducing mislabeled-boot issues.

**Risks**  
- Fragile shell one-liner; missing `SELINUXTYPE`, policy files, or `setfiles` will fail.
- Relabeling can be expensive on large roots and may impact boot time.
- Broad relabel scope may mask more precise policy/application issues.

**Study notes**  
- Check whether failure is fatal or tolerated by dependent targets in this build.
- Verify expected SELinux modes in target distro and policy availability in initrd.

---

### `initrdcred.service`
**Purpose**  
Populates initrd credential directory for a credentials test (`TEST-54-CREDS`).

**Important symbols/configuration**  
- Creates `/run/credentials/@initrd` with restrictive permissions.
- `umask 0077` then writes `myinitrdcred` containing `guatemala`.
- `RemainAfterExit=yes`.

**Dependencies**  
- No explicit ordering/dependency directives shown.

**Integration role**  
Test helper to seed initrd credential material for systemd credential-handling validation.

**Risks**  
- Hardcoded secret-like value; acceptable for test but unsafe pattern for real credentials.
- Non-idempotent `mkdir` for `@initrd` (no `-p`) can fail on rerun.
- Lacks explicit ordering; consumer units must ensure timing themselves.

**Study notes**  
- Confirm linkage to `TEST-54-CREDS` test harness and expected consumer of `myinitrdcred`.
- For non-test use, replace shell echo pattern with secure credential injection flow.

