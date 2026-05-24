# Research: sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/foo-also_in_initrd.mount

Source group: `group-009105-79584735c16e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/foo-also_in_initrd.mount`

- **Purpose:** Expected generated mount unit for `/foo/also_in_initrd` from kernel cmdline, used to validate `systemd-fstab-generator` behavior in sysroot context.
- **Important symbols/config:**  
  - `[Unit] SourcePath=/proc/cmdline` ties origin to kernel command line parsing.  
  - `Before=local-fs.target` ensures mount completes before local filesystems target.  
  - `Requires=systemd-fsck@dev-sdx6.service` + `After=...` makes fsck a hard dependency before mounting.  
  - `After=blockdev@dev-sdx6.target` gates mount on block device readiness.  
  - `[Mount] What=/dev/sdx6`, `Where=/foo/also_in_initrd`, `Options=x-initrd.mount` preserves initrd-related mount flag.
- **Dependencies:** `systemd-fsck@dev-sdx6.service`, `blockdev@dev-sdx6.target`, and target ordering with `local-fs.target`.
- **Integration role:** Part of regression expectations verifying cmdline-derived mounts are transformed into correct unit dependencies and options.
- **Risks/edge points:** Hard `Requires=` means fsck failure blocks mount path; device node naming (`/dev/sdx6`) is non-persistent in real deployments; `x-initrd.mount` handling is sensitive across initrd vs real-root transition tests.
- **Study notes:** Compare with non-initrd mount expectations to confirm only intended fields differ (notably `Options=` and maybe dependency strictness rules elsewhere).

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/foo-not_in_initrd.mount`

- **Purpose:** Expected mount unit for `/foo/not_in_initrd` generated from cmdline, validating normal (non-`x-initrd.mount`) case.
- **Important symbols/config:**  
  - `SourcePath=/proc/cmdline` confirms generator input source.  
  - `Before=local-fs.target` maintains boot ordering.  
  - `Requires=systemd-fsck@dev-sdx7.service` and `After=` enforce fsck-before-mount with hard dependency.  
  - `After=blockdev@dev-sdx7.target` requires device availability.  
  - `[Mount] What=/dev/sdx7`, `Where=/foo/not_in_initrd` with no extra options.
- **Dependencies:** `systemd-fsck@dev-sdx7.service`, `blockdev@dev-sdx7.target`, and local-fs ordering.
- **Integration role:** Baseline comparison unit for cmdline mounts without initrd-specific option propagation.
- **Risks/edge points:** Boot fragility if fsck service fails (hard require); no explicit mount options may depend on system defaults; raw `/dev/sdx7` naming is test-friendly but less robust in production.
- **Study notes:** Pairwise diff against `foo-also_in_initrd.mount` highlights option-specific behavior; useful for verifying parser path for `x-initrd.mount`.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/usr.mount`

- **Purpose:** Expected generated `/usr` mount unit from cmdline in sysroot test scenario.
- **Important symbols/config:**  
  - `SourcePath=/proc/cmdline`, `Before=local-fs.target`, and `After=blockdev@dev-sdx5.target` follow the same generator pattern.  
  - Notable difference: `Wants=systemd-fsck@dev-sdx5.service` (soft dependency) instead of `Requires=`.  
  - Still ordered `After=systemd-fsck@dev-sdx5.service`, so fsck runs first when present, but is not strictly required.
  - `[Mount] What=/dev/sdx5`, `Where=/usr`.
- **Dependencies:** Soft dependency on `systemd-fsck@dev-sdx5.service`; ordering on both fsck and `blockdev@dev-sdx5.target`.
- **Integration role:** Validates special dependency semantics for `/usr` mount generation in this test matrix.
- **Risks/edge points:** `Wants=` can allow boot to proceed without successful fsck requirement, which may be intentional but changes failure behavior versus other mounts.
- **Study notes:** This file is the key expectation for dependency-mode differences (`Wants` vs `Requires`) in cmdline mount generation logic.

