# Research: sources/base-system/coreutils/tests/install/install-C-selinux.sh

Source group: `group-001196-e6bb1e28184d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/install/basic-1.sh`
- **Purpose:** Broad regression suite for `ginstall` basics: file-to-dir install, `-s/--strip`, `-d`, `-D`, `-t`, mode handling, diagnostics, and edge-case path/permission behavior.
- **Important symbols/configuration:** Uses harness helpers from `tests/init.sh` (`fail`, `framework_failure_`, `returns_`, `compare`, `warn_`, `skip_if_root_`, `is_local_dir_`). Key options under test: `-c`, `-m`, `-d`, `-D`, `-t`, `-v`, `--mode`, `--strip`.
- **Dependencies:** Relies on built `src/ginstall`, readable built `src/dd$EXEEXT`, host `strip`, `ls`, `stat`-like behavior via `ls -l|cut`, and local filesystem semantics for some permission tests.
- **Integration role:** Acts as a high-coverage safety net against historical regressions (working-directory restoration bugs, long-`PATH` `posix_spawnp` issues, directory-creation ordering, relative mode parsing).
- **Risks:** Some checks are platform-sensitive (`strip` availability/behavior, localized diagnostics, `ls` format assumptions, non-local FS behavior). Warnings/conditional skips reduce false failures but can hide coverage gaps.
- **Study notes:** Good map of expected CLI UX: verbose creation messages, failure diagnostics (`omitting directory`, `Not a directory`), and mutually interacting options around directory creation and mode interpretation.

### `sources/base-system/coreutils/tests/install/create-leading.sh`
- **Purpose:** Focused `-D` regression tests for leading-directory creation and mixed source/target argument handling.
- **Important symbols/configuration:** `ginstall -D $file no-dir1/no-dir2/dest`; mixed call `ginstall -D "$PWD/dir1/file1" $file -t "$PWD/no-dir2/"`.
- **Dependencies:** `tests/init.sh` harness, path-prepended in-tree `ginstall`, writable filesystem.
- **Integration role:** Guards historical bugs where `-D` created wrong target or corrupted effective working-directory behavior when combining absolute paths and `-t`.
- **Risks:** Limited to existence/readability assertions; does not validate metadata (mode/owner/time) here.
- **Study notes:** Demonstrates that `-D` must create full parent hierarchy and still preserve correct copy semantics across multiple operands.

### `sources/base-system/coreutils/tests/install/d-slashdot.sh`
- **Purpose:** Verifies `ginstall -d` accepts trailing `/.` and `/..` path forms.
- **Important symbols/configuration:** `ginstall -d d1/.` and `ginstall -d d2/..`, then checks `d1`/`d2` existence.
- **Dependencies:** Standard harness plus filesystem path normalization.
- **Integration role:** Small normalization regression guard for path canonicalization in directory creation logic.
- **Risks:** Narrow assertions; does not inspect unexpected extra dirs/files.
- **Study notes:** Confirms user-facing robustness for shell-expanded or manually normalized path suffixes.

### `sources/base-system/coreutils/tests/install/install-C-root.sh`
- **Purpose:** Root-only tests ensuring `install -C` comparison includes ownership (`-o`) and group (`-g`) differences, not just content/mode.
- **Important symbols/configuration:** Preconditions `require_root_`, `skip_if_setgid_`, `skip_if_nondefault_group_`; expected verbose outputs captured in fixtures (`out_installed_first`, `out_installed_second`, `out_empty`).
- **Dependencies:** Root privileges and stable uid/gid mappings (`u1/u2/g1/g2` as numeric IDs), harness compare utilities.
- **Integration role:** Prevents false “no-op” decisions in compare mode when metadata differs; validates reinstall behavior transitions.
- **Risks:** Environment-sensitive (requires specific privilege/group conditions), so often skipped outside controlled CI.
- **Study notes:** Clarifies exact `-Cv` contract: no output if truly unchanged; “removed + copied” when reinstall triggered.

### `sources/base-system/coreutils/tests/install/install-C-selinux.sh`
- **Purpose:** SELinux-specific check that `install -C --preserve-context` compares SELinux context and reinstalls when context differs.
- **Important symbols/configuration:** `require_selinux_`, `chcon -u ...`, repeated `-Cv --preserve-context` runs with expected output transitions.
- **Dependencies:** SELinux-enabled system, working `chcon`, compatible policy/user labels.
- **Integration role:** Ensures compare mode includes security context in equality decision when context preservation is requested.
- **Risks:** High environment variability (SELinux policy/tooling); uses `skip_` to avoid spurious failures if `chcon` is ineffective.
- **Study notes:** Useful reference for how `-C` semantics expand under `--preserve-context`.

### `sources/base-system/coreutils/tests/install/install-C.sh`
- **Purpose:** Core behavioral suite for `-C/--compare`: when to skip vs reinstall based on content, mode, file type, timestamps, and option interactions.
- **Important symbols/configuration:** Modes `0644/0755/2755`; tests long option `--compare`; timestamp checks with and without `--preserve-timestamps`; verifies `-C` with `--strip` is invalid.
- **Dependencies:** Harness skip guards around setgid/nondefault-group; `stat --format=%y`; symlink operations.
- **Integration role:** Canonical regression coverage for compare logic and edge semantics (regular vs symlink destination, non-permission mode bits disabling compare optimization).
- **Risks:** Timestamp precision/format and filesystem quirks can affect assertions; comments note setgid directory complications explicitly.
- **Study notes:** Strong specification artifact for `-C`: compare is optimization only when install outcome would be identical; otherwise reinstall must occur.

### `sources/base-system/coreutils/tests/install/install-Z-selinux.sh`
- **Purpose:** Validates `install -Z` behavior for file install, `-d`, and `-D` leading-directory creation under SELinux, ensuring expected type restoration behavior.
- **Important symbols/configuration:** `require_selinux_`, crafted context (`tmp_t` + optional MLS `:s0`), `restorecon` baseline, `get_selinux_type` comparisons across created paths.
- **Dependencies:** SELinux tools (`chcon`, `restorecon`, label-query helpers), harness function `mls_enabled_`.
- **Integration role:** Ensures label assignment on newly created files/dirs is consistent with policy restoration expectations, including multi-argument/process isolation concerns.
- **Risks:** Policy-dependent outcomes; test has conditional branch if `restorecon` unavailable and debug dumps on failure.
- **Study notes:** Captures subtle interaction between default contexts and install-created intermediate dirs, including past/global-context contamination concerns.

### `sources/base-system/coreutils/tests/install/strip-program.sh`
- **Purpose:** Tests `-s --strip-program=PROGRAM` execution path, cleanup-on-strip-failure, and argument handling for names starting with `-`.
- **Important symbols/configuration:** Custom strip shim script transforms `abc`→`aBc`; failure case with nonexistent program; `no-hyphen` script verifies first arg passed to strip program is not a naked option.
- **Dependencies:** Executable shell scripts, harness `returns_`/`compare`, usable umask (`working_umask_or_skip_`).
- **Integration role:** Protects strip integration boundaries: external program invocation correctness and destination-file cleanup semantics.
- **Risks:** Assumes shell/script portability and stable strip-program argv contract.
- **Study notes:** Good example of testing command-wrapper correctness beyond pure file output (argv hygiene and failure rollback).

### `sources/base-system/coreutils/tests/install/trap.sh`
- **Purpose:** Regression test that `install -s` does not hang when parent shell traps `CHLD`.
- **Important symbols/configuration:** `require_trap_signame_`; subshell + `exec` pattern to avoid historical FreeBSD `/bin/sh` bug; invokes `ginstall -s` on built binary.
- **Dependencies:** Signal trap support, runnable in-tree `ginstall`.
- **Integration role:** Guards process-wait loop behavior around child handling during strip execution.
- **Risks:** Very platform/shell-specific; primarily catches rare deadlock/infloop regressions.
- **Study notes:** Minimal but critical reliability test for process-management correctness under non-default signal handling.

