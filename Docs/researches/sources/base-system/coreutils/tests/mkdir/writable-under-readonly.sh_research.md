# Research: sources/base-system/coreutils/tests/mkdir/writable-under-readonly.sh

Source group: `group-001201-dd02f05e667e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `p-1.sh`
- **Purpose:** Baseline check that `mkdir --parents` works for an absolute target rooted at current `pwd`.
- **Important symbols/config:** `path_prepend_ ./src`, `print_ver_ mkdir`, `fail`, final `Exit $fail`.
- **Dependencies:** Harness from `tests/init.sh`; `mkdir`, `test`.
- **Integration role:** Minimal smoke test for `-p` path creation semantics.
- **Risks/study notes:** Very narrow coverage (single-level create); no permission, mode, or pre-existing path cases.

### `p-2.sh`
- **Purpose:** Confirms `mkdir -p` creates a deeper absolute path (`$(pwd)/t/u`).
- **Important symbols/config:** Same harness pattern; asserts `test -d t/u`.
- **Dependencies:** `tests/init.sh`, `mkdir`, shell `test`.
- **Integration role:** Extends `p-1` to multi-component parent creation.
- **Risks/study notes:** Still no negative-path validation; relies on writable cwd.

### `p-3.sh`
- **Purpose:** Regression test for `mkdir-p.c` cwd-restore failures and incorrect handling of subsequent relative args.
- **Important symbols/config:** `skip_if_root_`, `is_local_dir_`, inaccessible dirs via `chmod 0` / `chmod a-rx`, checks exit code and created paths.
- **Dependencies:** `tests/init.sh` helpers, `mkdir`, `chmod`, subshells, `ls`, `tr`.
- **Integration role:** High-value behavioral guard around mixed absolute/relative args and error isolation.
- **Risks/study notes:** Filesystem-sensitive; explicitly gates one case to local FS to avoid NFS behavior variance.

### `p-acl.sh`
- **Purpose:** Verifies `mkdir -p` respects default ACL inheritance.
- **Important symbols/config:** `require_setfacl_`, `setfacl -d -m group::rwx`, `umask 077`, mode pattern check `d???rw[sx]*`.
- **Dependencies:** ACL tooling (`setfacl`), `ls -ld`, harness.
- **Integration role:** Ensures ACL semantics override/merge correctly with umask during parent creation.
- **Risks/study notes:** Output pattern matching may vary by platform `ls` formatting; ACL availability required.

### `p-slashdot.sh`
- **Purpose:** Confirms `mkdir -p` accepts trailing `/.` and `/..` forms.
- **Important symbols/config:** `mkdir -p d1/.` and `mkdir -p d2/..`, then directory existence checks.
- **Dependencies:** Harness + `mkdir`.
- **Integration role:** Path normalization edge-case coverage.
- **Risks/study notes:** `d2/..` effectively targets current dir; test mainly ensures command tolerance, not deep structure.

### `p-thru-slink.sh`
- **Purpose:** Ensures `mkdir -p` traverses symlink-to-directory correctly.
- **Important symbols/config:** `ln -s . slink`; create `slink/x`; assert real `x` exists.
- **Dependencies:** `ln`, `mkdir`, harness.
- **Integration role:** Symlink traversal behavior regression guard.
- **Risks/study notes:** Only covers symlink to `.`; not broken symlinks or symlink-to-file cases.

### `p-v.sh`
- **Purpose:** Verifies verbose output (`-pv`) reports each created component in order.
- **Important symbols/config:** Captures `stdout` to `out`; exact `compare` against expected lines.
- **Dependencies:** Harness `compare`, `mkdir`.
- **Integration role:** CLI UX/contract test for deterministic verbose messaging.
- **Risks/study notes:** Sensitive to message text/quoting/localization; assumes default English output.

### `parents.sh`
- **Purpose:** Comprehensive `-p` semantics: existing dirs, failure without `-p`, mode behavior on existing vs new components.
- **Important symbols/config:** `skip_if_setgid_`, `require_no_default_acl_ .`, `returns_`, `rwx_to_mode_`, `umask 077`, multiple `ls -ld|cut` permission checks.
- **Dependencies:** Harness helpers plus `mkdir`, `ls`, `cut`.
- **Integration role:** Core conformance test for parent-creation permission rules.
- **Risks/study notes:** Permission-string assertions can be platform-sensitive; test intentionally avoids ACL/setgid environments.

### `perm.sh`
- **Purpose:** Matrix test for `mkdir -m` under varied umask values, with and without `-p`.
- **Important symbols/config:** Table-driven `tests` string, `working_umask_or_skip_`, dynamic loop parsing by `IFS=':'`, permission checks via `stat --printf %A`.
- **Dependencies:** GNU `stat` format behavior, harness utilities, `chmod`, `rm`.
- **Integration role:** Broad permission semantics regression coverage.
- **Risks/study notes:** Portability risk on non-GNU `stat`; careful cleanup (`chmod -R` then `rm -rf`) needed to prevent sticky failures.

### `restorecon.sh`
- **Purpose:** Tests SELinux `-Z` handling for `mkdir`, `mknod`, `mkfifo`, ensuring created object type matches `restorecon` default.
- **Important symbols/config:** `require_selinux_`, `mls_enabled_`, `chcon`, `restorecon`, `get_selinux_type`, loop over `single_p`, `multi/ple`; `env --` to bypass shell built-in `mknod`.
- **Dependencies:** SELinux toolchain (`chcon`, `restorecon`, `ls -Z`), harness SELinux helpers.
- **Integration role:** Security-label correctness and process-isolation behavior for context-setting options.
- **Risks/study notes:** Highly environment-dependent (policy, MLS, restorecon availability); includes debug dumps on failure.

### `selinux.sh`
- **Purpose:** Ensures invalid SELinux context errors cleanly (no segfault) for `mkdir/mknod/mkfifo`.
- **Important symbols/config:** `require_selinux_enforcing_`, expected prefix message, normalization of OS-specific errno tails via `sed`, `compare exp out`.
- **Dependencies:** Enforcing SELinux system, `sed`, harness.
- **Integration role:** Robust error-path validation across heterogeneous Unix errno strings.
- **Risks/study notes:** Message normalization is intentionally broad; still sensitive to unexpected wording changes.

### `smack-no-root.sh`
- **Purpose:** SMACK negative-path test: unprivileged context set should fail predictably without crash.
- **Important symbols/config:** `require_smack_`, `getlimits_`, expected `EPERM`-based message, loop over `mkdir/mknod/mkfifo`.
- **Dependencies:** SMACK-enabled kernel/userspace, harness for `$EPERM`.
- **Integration role:** Mandatory access control error-path parity with SELinux-style tests.
- **Risks/study notes:** Exact stderr matching tied to harness-provided errno text.

### `smack-root.sh`
- **Purpose:** SMACK positive-path test: root can set label via `--context`, and label is actually applied.
- **Important symbols/config:** `require_smack_`, `require_root_`, `ls -dZ` + `cut` to verify first field equals label.
- **Dependencies:** Root privileges, SMACK label reporting in `ls -Z`.
- **Integration role:** Confirms success-path label propagation for all three commands.
- **Risks/study notes:** Output parsing assumes stable `ls -Z` field layout.

### `special-1.sh`
- **Purpose:** Verifies special mode bits and symbolic mode expressions are honored, including with `--parents`.
- **Important symbols/config:** `set_mode_string=u=rwx,g=rx,o=w,-s,+t`, expected `drwxr-x-wT`, `returns_ 1` for missing parent without `-p`.
- **Dependencies:** Harness + `mkdir`, `ls`, `cut`, `rmdir`.
- **Integration role:** Mode-parser and sticky/setuid/setgid handling regression coverage.
- **Risks/study notes:** Permission-string checks depend on platform `ls` semantics and filesystem capabilities.

### `t-slash.sh`
- **Purpose:** Confirms mkdir accepts trailing slash arguments both with and without `-p`.
- **Important symbols/config:** `mkdir -p dir/`; `mkdir d2/` (historical NetBSD regression note).
- **Dependencies:** Harness + `mkdir`.
- **Integration role:** Path parser compatibility test for slash-terminated names.
- **Risks/study notes:** Narrow scope; no interaction with existing files/symlinks.

### `writable-under-readonly.sh`
- **Purpose:** Regression for bug where `mkdir -p` failed when leading prefix is read-only FS but deeper mount is writable.
- **Important symbols/config:** `require_root_`; loopback images via `dd`; `mkfs ext2`; nested mounts with outer remounted read-only; final `mkdir -p mnt-ro/rw/sub`.
- **Dependencies:** Root, loop mounts, `mkfs`, mount/umount support; harness `skip_`.
- **Integration role:** Realistic VFS/mount topology test for path traversal logic in `mkdir -p`.
- **Risks/study notes:** Heavy integration test, fragile in constrained CI/container environments; defines `cleanup_` but relies on harness lifecycle to execute it.

