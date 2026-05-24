# Research: sources/base-system/coreutils/tests/mv/symlink-onto-hardlink-to-self.sh

Source group: `group-001203-27c7014d17c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `acl.sh`
- **Purpose:** Verifies cross-filesystem `mv` preserves ACLs for files, directory access ACLs, and directory default ACLs.
- **Important symbols/config:** `require_acl_`, `USE_ACL` check in `$CONFIG_HEADER`, `other_partition_tmpdir`, `skip_partition`.
- **Dependencies:** `setfacl`, `getfacl`, test harness (`init.sh`, `other-fs-tmpdir`), working ACL support on both filesystems.
- **Integration role:** Guards `mv` copy+remove path metadata fidelity when `rename(2)` is impossible (`EXDEV`).
- **Risks:** ACL text comparison can be platform-sensitive; unsuitable FS features cause skips.
- **Study notes:** Good reference for capability-gated tests (`skip_` vs `framework_failure_`) and dual-filesystem probing.

### `atomic.sh`
- **Purpose:** Ensures `mv -T s1 s2` does not unlink destination symlink preemptively.
- **Important symbols/config:** `require_strace_ unlink`, grep for `unlink.*"s1"` in trace output.
- **Dependencies:** `strace`, symlink semantics, harness helpers.
- **Integration role:** Regression test for atomic replace behavior in same-filesystem symlink rename path.
- **Risks:** Trace-based checks depend on syscall naming/format.
- **Study notes:** Distinguishes “no `unlink` call” from final state checks (`s1` gone, `s2` retargeted).

### `atomic2.sh`
- **Purpose:** Ensures `mv a b` avoids unlinking multi-hardlinked destination before replacement.
- **Important symbols/config:** `ln b b2`, `strace -qe unlink`, `stat --printf=%h`.
- **Dependencies:** `strace`, hardlink behavior.
- **Integration role:** Protects destination link graph from unnecessary unlink-first logic.
- **Risks:** Syscall-trace fragility; link count assumptions rely on filesystem semantics.
- **Study notes:** Combines syscall-level invariant with postcondition (`b` link count becomes 1).

### `backup-dir.sh`
- **Purpose:** Checks `mv --verbose --backup` consistency for directories and files; covers historical bugs.
- **Important symbols/config:** `--backup=numbered`, `-T`, expected verbose suffix `(backup: '...')`.
- **Dependencies:** core harness, `compare`.
- **Integration role:** Validates backup naming, overwrite semantics, and regressions (#52410, #55029).
- **Risks:** Exact diagnostics/verbose text is brittle across localization (tests assume C locale by harness).
- **Study notes:** Useful for understanding backup behavior differences with directory targets.

### `backup-is-src.sh`
- **Purpose:** Verifies `mv --backup` rejects operations where backup target would destroy source.
- **Important symbols/config:** Cross-partition setup via `other-fs-tmpdir`, path-normalizing `sed`.
- **Dependencies:** Copy fallback path (`EXDEV`) and deterministic diagnostics.
- **Integration role:** Safety guard against destructive self-overlap in backup mode.
- **Risks:** Diagnostic text coupling.
- **Study notes:** Shows pattern for normalizing host-dependent error paths before comparison.

### `childproof.sh`
- **Purpose:** Ensures `cp`/`mv`/`ln -f` don’t overwrite files they just created in multi-source collisions.
- **Important symbols/config:** `returns_ 1` failure assertions, `--backup=numbered`, inode comparisons for `ln`.
- **Dependencies:** non-root execution (`skip_if_root_`), hardlink/inode semantics.
- **Integration role:** Regression coverage for “just-created destination clobber” races/logic errors.
- **Risks:** Complex multi-step state checks can hide failure cause if one assertion trips early.
- **Study notes:** Strong specimen for transactional behavior expectations under partial-failure scenarios.

### `diag.sh`
- **Purpose:** Verifies specific diagnostics for invalid argument patterns.
- **Important symbols/config:** `mv --target=.`, missing operands, non-directory target errors.
- **Dependencies:** exact stderr messages, harness `compare`.
- **Integration role:** CLI UX contract test for argument validation.
- **Risks:** Message text changes break test.
- **Study notes:** Captures distinction between “missing file operand” and “missing destination after X”.

### `dir-file.sh`
- **Purpose:** Ensures `mv` fails when source/destination types mismatch (dir vs non-dir).
- **Important symbols/config:** `returns_ 1 mv dir file` and `mv file dir`.
- **Dependencies:** basic filesystem ops.
- **Integration role:** Prevents silent destructive/undefined replacement behavior.
- **Risks:** Minimal diagnostics checked; only exit status enforced.
- **Study notes:** Quick sanity test for type mismatch guardrails.

### `dir2dir.sh`
- **Purpose:** Checks correct diagnostic when moving dir onto non-empty dir.
- **Important symbols/config:** `getlimits_`; normalize `$EEXIST`/`$EBUSY` to `$ENOTEMPTY` with `sed`.
- **Dependencies:** platform errno string variations.
- **Integration role:** Stabilizes expected user-facing error across OS differences.
- **Risks:** Still tied to exact message template.
- **Study notes:** Demonstrates errno-normalization pattern for portability.

### `dup-source.sh`
- **Purpose:** Confirms duplicate source handling differs correctly: `cp` warns, `mv` fails.
- **Important symbols/config:** `reset_files`, loops over `cp` then `mv`, backup option variants.
- **Dependencies:** non-root execution, warning/error text expectations.
- **Integration role:** Enforces semantics around duplicate operands, self-copy prevention, and source==dest cases.
- **Risks:** Heavy diagnostic matching; multiple scenarios in one file can be harder to debug.
- **Study notes:** Good matrix-style regression test covering both files and directories.

### `force.sh`
- **Purpose:** Ensures moving file onto itself (same path or hardlink alias) fails safely.
- **Important symbols/config:** hardlink setup (`ln`), expected “same file” diagnostic.
- **Dependencies:** same-file detection logic in `mv`.
- **Integration role:** Prevents no-op success that could trigger unsafe unlink emulation.
- **Risks:** Assumes standardized message wording.
- **Study notes:** Documents rationale against unlink-on-success emulation due to race risk.

### `hard-2.sh`
- **Purpose:** Ensures `cp --preserve=link` and `mv` preserve hardlink relationships across multiple args onto existing destinations.
- **Important symbols/config:** inode extraction via `ls -i | sed`.
- **Dependencies:** non-root execution, hardlink support.
- **Integration role:** Validates link-preservation map in copy/move code paths.
- **Risks:** Parsing `ls` output can be locale/format sensitive.
- **Study notes:** Useful for understanding destination inode-equivalence expectations.

### `hard-3.sh`
- **Purpose:** Tests `cp --preserve=link` behavior when one link creation fails mid-operation.
- **Important symbols/config:** `--parents`, unwritable `dst/x`, inode comparisons (`a` and `c` same; `x/b` different).
- **Dependencies:** non-root execution, permission failure mechanics.
- **Integration role:** Ensures link-preservation state remains correct after partial failure.
- **Risks:** Setup is delicate; failure mode depends on unlink permission details.
- **Study notes:** Shows complex regression for rollback/continuation correctness.

### `hard-4.sh`
- **Purpose:** Ensures `mv a b` where `a` and `b` are hardlinks fails without deleting either; validates `--backup` behavior.
- **Important symbols/config:** expected same-file error, then `mv --backup=simple`.
- **Dependencies:** hardlink semantics.
- **Integration role:** Protects against historical bug removing source link.
- **Risks:** Backup behavior differs from non-backup path; both must stay consistent with policy.
- **Study notes:** Captures subtle “same inode, different names” handling.

### `hard-link-1.sh`
- **Purpose:** Verifies cross-partition move of directory preserves internal hardlinks.
- **Important symbols/config:** `other_partition_tmpdir`, inode comparison from `ls -1i`.
- **Dependencies:** alternate filesystem mount from test harness.
- **Integration role:** Tests copy-recursive path’s link-preservation for intra-tree links.
- **Risks:** `ls` parsing assumptions.
- **Study notes:** Minimal but important for directory-tree metadata fidelity.

### `hardlink-case.sh`
- **Purpose:** Ensures multi-hardlinked files are not lost when case-only rename on case-insensitive filesystem.
- **Important symbols/config:** requires root, loopback FS creation (`ext4 casefold` fallback `hfsplus`), `chattr +F`, `mv foo Foo` expected failure.
- **Dependencies:** `mkfs`, `mount`, kernel/fs casefold features.
- **Integration role:** Covers filesystem-specific edge case with link safety.
- **Risks:** Highly environment-dependent; many skip paths.
- **Study notes:** Shows portable probing strategy for special FS capabilities.

### `i-1.pl`
- **Purpose:** Verifies `mv -i` with user reply `n` aborts move.
- **Important symbols/config:** Perl `run_tests` harness, env locale forced to `C`.
- **Dependencies:** Perl test framework functions (`run_tests` provided externally).
- **Integration role:** Interactive prompt behavior regression for refusal path.
- **Risks:** Relies on prompt text exactness and Perl harness availability.
- **Study notes:** Example of non-shell harness for interactive IO scripting.

### `i-2.sh`
- **Purpose:** Tests `-if` vs `-fi` behavior for `cp` and `mv` per standards quirks.
- **Important symbols/config:** unwritable targets (`chmod 0`), redirected `y` input, prompt match for `cp -if`.
- **Dependencies:** non-root execution, prompt semantics.
- **Integration role:** Ensures option precedence and prompting behavior compatibility.
- **Risks:** Prompt string includes permission bits; format changes may break.
- **Study notes:** Documents intentionally inconsistent standards-driven behavior.

### `i-3.sh`
- **Purpose:** Ensures `mv` prompts on unwritable destination by default, but not with `-f` or `-f --update=all`.
- **Important symbols/config:** `require_controlling_input_terminal_`, background prompt polling (`retry_delay_`), `timeout`.
- **Dependencies:** real tty access, non-root user, not BSD (explicit skip).
- **Integration role:** Critical interactive/non-interactive correctness and regression for 9.3–9.5 prompt bug.
- **Risks:** Timing/TTY race sensitivity; platform skips.
- **Study notes:** Good template for asynchronous prompt detection in shell tests.

### `i-4.sh`
- **Purpose:** Confirms positive `mv -i` response performs overwrite; also same-file hardlink case still errors.
- **Important symbols/config:** scripted `y`/`n` input files; expected same-file diagnostic.
- **Dependencies:** interactive prompt path via stdin redirect.
- **Integration role:** Balances interactive acceptance behavior with same-file safety checks.
- **Risks:** Minimal prompt verification (infers by content outcome).
- **Study notes:** Demonstrates mixed behavior test in one script.

### `i-5.sh`
- **Purpose:** Ensures `mv -i dir file` prompts before failing.
- **Important symbols/config:** `echo n | returns_ 1 mv -i a b`.
- **Dependencies:** interactive path, directory/file mismatch handling.
- **Integration role:** Regression for missing prompt in old versions.
- **Risks:** Does not inspect prompt text, only control flow.
- **Study notes:** Focused check for prompt ordering relative to failure.

### `i-link-no.sh`
- **Purpose:** Shows `mv` does not preserve link relationships for files user declined to overwrite.
- **Important symbols/config:** hardlinked source and destination setups, unwritable destination link, input `no`.
- **Dependencies:** interactive refusal behavior.
- **Integration role:** Ensures refusal leaves unrelated link topology sane and destination content correct.
- **Risks:** Implicitly tests complex internals with few explicit inode checks.
- **Study notes:** Useful edge case around declined operations and link caches.

### `into-self-2.sh`
- **Purpose:** Cross-partition case where destination is symlink to source; verifies same-file rejection and reverse move success.
- **Important symbols/config:** `other_partition_tmpdir`, path-normalizing `sed`.
- **Dependencies:** symlink resolution semantics across filesystems.
- **Integration role:** Protects against destructive aliasing in copy-based move path.
- **Risks:** Diagnostic text matching.
- **Study notes:** Captures asymmetric behavior (`mv symlink file` fails, `mv file symlink` succeeds).

### `into-self-3.sh`
- **Purpose:** Tests multi-arg move leading to “move directory into itself” error.
- **Important symbols/config:** `mv dir1 dir2 dir2`, expected subdirectory-of-itself message.
- **Dependencies:** argument dispatch to target-dir semantics.
- **Integration role:** Validates path-cycle prevention and messaging.
- **Risks:** Message text coupling.
- **Study notes:** Compact reproduction for recursive containment guard.

### `into-self-4.sh`
- **Purpose:** Ensures `mv symlink symlink` fails without deleting symlink.
- **Important symbols/config:** `returns_ 1 mv s s`.
- **Dependencies:** symlink handling in same-file detection.
- **Integration role:** Regression against accidental unlink on self-move.
- **Risks:** Only checks existence, not link target.
- **Study notes:** Minimal safety invariant test.

### `into-self.sh`
- **Purpose:** Demonstrates partial multi-source move where one source would be moved into itself; checks resulting state.
- **Important symbols/config:** `mv dir file dir`, normalized diagnostics, post-state assertions.
- **Dependencies:** multi-operand move semantics.
- **Integration role:** Ensures failure is precise while valid operands still moved as expected.
- **Risks:** Mixed success/failure behavior can be subtle across implementations.
- **Study notes:** Good test for transactional granularity (not all-or-nothing).

### `leak-fd.sh`
- **Purpose:** Stress test for historical file-descriptor leak during massive cross-partition move.
- **Important symbols/config:** `expensive_`, generated directory matrix `.dirs`, large `mv *`.
- **Dependencies:** non-root, other partition setup, enough command-line/system resources.
- **Integration role:** Guards resource-management correctness under large traversal/copy workloads.
- **Risks:** Expensive and potentially flaky on constrained systems.
- **Study notes:** Emphasizes scalability/regression testing beyond functional correctness.

### `meta-to-xpart.sh`
- **Purpose:** Ensures cross-partition move preserves ownership and setuid bit.
- **Important symbols/config:** root-required, `NON_ROOT_USERNAME`, `chown`, `chmod u+s`.
- **Dependencies:** privilege operations and metadata copy order correctness.
- **Integration role:** Security-sensitive metadata preservation on copy fallback path.
- **Risks:** Environment user availability and privilege capability can trigger skips.
- **Study notes:** Highlights order-dependent metadata restoration issues.

### `mv-exchange.sh`
- **Purpose:** Tests `mv --exchange` behavior for supported and unsupported filesystems plus argument validation.
- **Important symbols/config:** `-T --exchange`, fallback acceptance of `$ENOTSUP`, wrong-arity checks.
- **Dependencies:** kernel/filesystem support for exchange rename primitive.
- **Integration role:** Validates new feature contract and graceful unsupported-path diagnostics.
- **Risks:** Feature availability varies widely.
- **Study notes:** Good model for optional-kernel-feature testing.

### `mv-n.sh`
- **Purpose:** Verifies `-n/--no-clobber` precedence with `-f/-i/-v`; checks mutual exclusivity with backup/update modes.
- **Important symbols/config:** expected verbose output file, empty-output checks, `returns_ 1` for invalid option combos.
- **Dependencies:** option parser and operation mode precedence logic.
- **Integration role:** Ensures command-line semantics match documentation.
- **Risks:** Relies on exact verbose phrasing.
- **Study notes:** Clear precedence matrix for conflict resolution behavior.

### `mv-special-1.sh`
- **Purpose:** Tests cross-partition move of special files (FIFO) and directory trees with verbose output normalization.
- **Important symbols/config:** `mknod ... p`, `timeout 60 mv -v`, output canonicalization via `sed`+`sort`.
- **Dependencies:** FIFO support, other filesystem mount, stable traversal reporting.
- **Integration role:** Validates special-file handling and recursive move behavior in copy path.
- **Risks:** Special file creation may fail on some platforms; verbose output format sensitivity.
- **Study notes:** Strong example of normalizing noisy verbose output for deterministic comparisons.

### `mv-special-2.sh`
- **Purpose:** Ensures cross-filesystem `mv` handles non-standard objects: huge sparse file, device node, symlinks (including broken), unix socket.
- **Important symbols/config:** root-only, loop-mounted ext2 via `make_fs`, object-type assertions (`-c`, `-L`, `-S`).
- **Dependencies:** `dd`, `mkfs`, `mount`, `mknod`, Python socket.
- **Integration role:** Broad compatibility coverage for copy fallback across diverse inode types.
- **Risks:** High environment dependency; socket test conditional.
- **Study notes:** Valuable for understanding object-type preservation expectations.

### `no-copy.sh`
- **Purpose:** Tests `mv --no-copy` refusal across filesystems and confirms normal `mv` still succeeds.
- **Important symbols/config:** `returns_ 1 mv --no-copy ...` against dir and file.
- **Dependencies:** alternate partition setup.
- **Integration role:** Ensures explicit opt-out from copy fallback is honored.
- **Risks:** Assumes source and destination are truly different filesystems.
- **Study notes:** Small focused test for a modern safety/performance flag.

### `no-target-dir.sh`
- **Purpose:** Validates `-T/--no-target-directory` behavior with empty/non-empty dirs and non-dir sources.
- **Important symbols/config:** kernel bug probe (`mv a b` skip), `LS_FAILURE=2`, forced `mv -fT`.
- **Dependencies:** rename semantics from kernel/filesystem.
- **Integration role:** Guards strict destination interpretation under `-T`.
- **Risks:** Kernel-dependent skip; exit code assumption for `ls -d` missing path.
- **Study notes:** Covers both success and expected rename failures.

### `part-fail.sh`
- **Purpose:** Ensures sensible diagnostic when cross-device `mv` fails removing destination due to permissions.
- **Important symbols/config:** non-root, destination dir unwritable, compares two accepted diagnostic forms.
- **Dependencies:** errno string variables (`$EACCES`, etc.), cross-partition path.
- **Integration role:** Error-path quality for copy+unlink failure scenarios.
- **Risks:** Message wording and errno mapping are platform-sensitive.
- **Study notes:** Example of accepting multiple valid diagnostics for portability.

### `part-hardlink.sh`
- **Purpose:** Verifies hardlinks are preserved across partitions even when links appear in separate command-line args.
- **Important symbols/config:** `ls -Ci` inode checks for file pair and dir-contained pair.
- **Dependencies:** cross-partition move, hardlink support.
- **Integration role:** Protects copy engine link-tracking across argument boundaries.
- **Risks:** inode output parsing assumptions.
- **Study notes:** Ties to `copy.c` link-preservation constraints explicitly.

### `part-rename.sh`
- **Purpose:** Tests several cross-filesystem directory move edge cases (trailing slash rename, dir/non-dir replacement rules, POSIX replace-empty-dir behavior).
- **Important symbols/config:** multiple `returns_ 1` checks and post-state assertions.
- **Dependencies:** copy fallback path and POSIX-conformant directory replacement behavior.
- **Integration role:** Regression suite for nuanced directory replacement semantics.
- **Risks:** Behavior can vary by filesystem/kernel on edge replacements.
- **Study notes:** Good compact catalog of cross-device directory policy cases.

### `part-symlink.sh`
- **Purpose:** Exhaustive matrix for `cp`/`mv` with local/remote regular files and symlinks under multiple options.
- **Important symbols/config:** loops over `args`+`options`, `--rem`/`-d`/`-b`, generated `actual` vs embedded `expected`.
- **Dependencies:** local-only temp dir requirement (`require_local_dir_`), deterministic `ls` formatting assumptions.
- **Integration role:** High-coverage behavioral matrix for aliasing, backup, dereference/preserve modes across filesystems.
- **Risks:** Very brittle to output format, option semantics shifts, or platform `ls` differences.
- **Study notes:** Most comprehensive scenario matrix in this set; strong candidate for targeted refactoring when behavior changes.

### `partition-perm.sh`
- **Purpose:** Ensures permissions survive cross-partition move despite restrictive process umask.
- **Important symbols/config:** source mode `a=rwx`, `umask 077`, string-check of final mode.
- **Dependencies:** other partition setup and mode-preservation logic.
- **Integration role:** Verifies metadata copy is source-driven, not current-umask-driven.
- **Risks:** Uses `ls -l | cut` parsing instead of `stat`.
- **Study notes:** Historical regression for older fileutils permission loss.

### `perm-1.sh`
- **Purpose:** Checks `mv` emits one clear permission-denied diagnostic (not duplicated diagnostics).
- **Important symbols/config:** non-root, remove write from parent dir, compare exact stderr.
- **Dependencies:** errno variable `$EACCES`.
- **Integration role:** Error-reporting hygiene for permission failures.
- **Risks:** Exact message dependence.
- **Study notes:** Simple targeted test for diagnostic deduplication.

### `sticky-to-xpart.sh`
- **Purpose:** Reproduces sticky-bit cross-partition move by non-root of root-owned file; validates correct EPERM-style diagnostics.
- **Important symbols/config:** root setup, `chroot --user=$NON_ROOT_USERNAME`, sticky dir `chmod ... o+t`, normalize EACCES->EPERM.
- **Dependencies:** chroot user switching support, cross-filesystem temp dir.
- **Integration role:** Ensures correct failure attribution when source unlink is forbidden by sticky directory rules.
- **Risks:** Complex environment requirements; allows two accepted diagnostic paths.
- **Study notes:** Strong example of privilege-context testing inside coreutils harness.

### `symlink-onto-hardlink-to-self.sh`
- **Purpose:** Ensures moving symlink onto hardlink-to-that-symlink errors without backup, but works with `--backup`.
- **Important symbols/config:** requires real hardlink-to-symlink support (`test -h s1`), loop over `''` and `--backup`.
- **Dependencies:** filesystem/kernel symlink hardlink semantics.
- **Integration role:** Protects same-file detection and backup behavior in symlink-hardlink edge cases.
- **Risks:** Unsupported kernels/filesystems skip this path.
- **Study notes:** Nicely contrasts normal vs backup semantics for same-file-like aliases.

### `symlink-onto-hardlink.sh`
- **Purpose:** Validates `mv s f` fails when `s` symlink points to hardlinked file `f`, while `mv s l` succeeds.
- **Important symbols/config:** expected same-file error for first case; silent success for second.
- **Dependencies:** hardlink + symlink semantics.
- **Integration role:** Protects discoverability/safety of hardlink graph during symlink moves.
- **Risks:** Behavioral rationale is subtle and platform aliasing rules can be non-intuitive.
- **Study notes:** Captures policy distinction between overwriting referent name vs moving symlink to new name.

### `to-symlink.sh`
- **Purpose:** Ensures cross-partition move unlinks destination symlink before copying, preserving referent content.
- **Important symbols/config:** `rem_file`, `rem_symlink`, post-check that `rem_file` stays `remote`.
- **Dependencies:** cross-device copy path and symlink overwrite logic.
- **Integration role:** Prevents clobbering symlink target contents during destination handling.
- **Risks:** Assumes stable symlink-resolution and overwrite order behavior.
- **Study notes:** Key safety test for symlink destination handling in copy fallback path.

### `trailing-slash.sh`
- **Purpose:** Tests trailing-slash robustness in `mv` and `cp -r`, including `-T`/`-u` combinations and a cp-specific diagnostic.
- **Important symbols/config:** loop over commands/options, diagnostic normalization (`No such file...` -> `Not a directory`).
- **Dependencies:** rename trailing-slash behavior varies by OS.
- **Integration role:** Portability coverage for path normalization and directory-creation semantics.
- **Risks:** Some semantics intentionally kernel-dependent; one commented-out uncertain test.
- **Study notes:** Useful portability regression file for trailing slash edge cases.

### `update.sh`
- **Purpose:** Verifies `--update` semantics across `cp`/`mv`, with/without `-i`, and all update modes (`older`, `all`, `none`, `none-fail`).
- **Important symbols/config:** `test_reset`, timestamp setup (`touch -d yesterday`), matrix of option combinations including `--no-clobber`.
- **Dependencies:** mtime behavior, interactive prompt behavior, option precedence/parser logic.
- **Integration role:** Central contract test for update policy and regressions (prompt/no-prompt bugs in noted versions).
- **Risks:** Time-based assumptions (`yesterday`) and exact prompt behavior can be environment-sensitive.
- **Study notes:** High-value semantic matrix; good starting point when modifying update/no-clobber logic.

