# Research: sources/base-system/nftables/tests/shell/run-tests.sh

Source group: `group-004203-030ddfcf55f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/tests/shell/README`

- **Purpose**: Defines the shell test suite as higher-level/integration-style testing beyond syntax/netlink regression tests; tests can run arbitrary executables.
- **Test discovery contract**: Executable test files matching `name_N` pattern (new tests should use `_0`), discoverable via `find`, and allowed in subdirectories.
- **Execution model**:
  - Run from `tests/shell` using `./run-tests.sh` (typically as root).
  - `nft flush ruleset` is performed before each test invocation.
  - Tests receive `NFT` env var pointing to command under test.
- **Key operator workflows**:
  - Verbose run: `./run-tests.sh -v`
  - Dump regeneration: `./run-tests.sh -g <TESTFILE>`
  - Alternate nft binary/command: `NFT=/usr/local/sbin/nft ./run-tests.sh`
- **Critical integration note**: Tests must invoke `$NFT` **unquoted** to support composite commands like `NFT='valgrind nft'`.
- **Default dependency path**: Uses `../../src/nft` if `NFT` is unset.
- **Risks / gotchas**:
  - Quoting `$NFT` in tests breaks multi-word command injection use case.
  - Global ruleset flush means tests must not rely on preexisting nft state.
- **Study notes**: This README is the behavioral contract for test authors; the runner script is the operational source of truth for flags/env semantics.

## `sources/base-system/nftables/tests/shell/run-tests.sh`

- **Purpose**: Full-featured shell test orchestrator for nftables shell tests, including discovery, environment setup, feature probing, namespace isolation, parallel scheduling, logging, cleanup, and result aggregation.
- **Core execution flow**:
  - Normalize locale (`LANG=C`), parse options/env, discover tests, optionally shuffle, run each via `helpers/test-wrapper.sh` (optionally in `unshare`), collect exit codes, print summary, and set process exit status.
- **Important symbols/configuration**:
  - Command selection: `NFT` (command under test), `NFT_REAL` (real nft when wrapping, e.g. valgrind).
  - Behavior toggles: `VERBOSE`, `NFT_TEST_VERBOSE_TEST`, `DUMPGEN`, `VALGRIND`, `KMEMLEAK`, `NFT_TEST_KEEP_LOGS`, `NFT_TEST_FAIL_ON_SKIP`.
  - Isolation: `NFT_TEST_UNSHARE_CMD`, `NFT_TEST_HAS_UNSHARED`, `NFT_TEST_HAS_UNSHARED_MOUNT`, `NFT_TEST_HAS_REALROOT`.
  - Scheduling: `NFT_TEST_JOBS` (`0` implies sequential + global cleanup), `NFT_TEST_SHUFFLE_TESTS`, `NFT_TEST_RANDOM_SEED`.
  - Capability/skip knobs: auto-derived `NFT_TEST_HAVE_<feature>` from `features/*.nft|*.sh`, and `NFT_TEST_SKIP_slow`.
  - Filtering: explicit tests, directory expansion, `NFT_TEST_EXCLUDES`.
- **Key helper functions**:
  - Utility: `array_contains`, `array_remove_first`, `strtonum`, `align_text`, `bool_y/bool_n`.
  - Messaging/color: `_msg`, `msg_*`, `colorize_keywords`.
  - Environment probing: `detect_unshare`, `feature_probe`.
  - Host prep: `setup_host`/`sysctl_bump` for rootless prerequisites.
  - Runtime lifecycle: `job_start`, `job_wait`, `print_test_result`, `kernel_cleanup`, `cleanup_on_exit`, `check_kmemleak*`.
- **Dependencies**:
  - External tools: `bash` (prefers features from 5.1 for `wait -p`), `find`, `sort`, `shuf`, `sha256sum`, `sed`, `awk`, `tee`, `mktemp`, `diff`, `ps`, `grep`, `modprobe`, `unshare`, `id`, `cut`, `nproc`.
  - Kernel/procfs/sysfs: `/proc/uptime`, `/proc/sys/net/core/{wmem_max,rmem_max}`, `/proc/sys/kernel/tainted`, `/sys/kernel/debug/kmemleak`.
  - Repo scripts: `helpers/test-wrapper.sh`, `helpers/random-source.sh`, `helpers/nft-valgrind-wrapper.sh`, `features/*`.
- **Integration role**:
  - Central harness binding testcases, feature probes, and runtime isolation policy.
  - Exports standardized env (`NFT_TEST_BASEDIR`, `NFT_TEST_TMPDIR`, feature/skip flags, seed) consumed by test scripts and helper wrappers.
  - Produces reproducible artifacts/log roots (`$NFT_TEST_TMPDIR`, symlink `nft-test.latest.$USER`).
- **Exit/result semantics**:
  - Test RC mapping: `0` OK, `77` skipped, special failure labels for `121/122/123/124`.
  - Final exit: fail on real failures; optionally fail on skips via `NFT_TEST_FAIL_ON_SKIP=y`; return `77` if all skipped.
- **Risks / edge cases**:
  - Use of `eval` in array manipulation and dynamic export paths increases shell-safety sensitivity.
  - Unshare auto-detection failures hard-stop execution unless user disables unshare or overrides command.
  - Parallel mode and shared kernel state can hide cleanup-sensitive issues; only `NFT_TEST_JOBS=0` enables global module cleanup between tests.
  - `NFT_TEST_EXCLUDES` uses regex construction that can misbehave with unescaped special characters in names.
  - Feature probe + ruleset flush interactions depend on namespace mode (`NFT_TEST_HAS_UNSHARED`).
- **Study notes**:
  - Read in three passes: option/env normalization, namespace/feature detection, then job scheduler + result handling.
  - For debugging flaky behavior, focus on `NFT_TEST_JOBS`, `NFT_TEST_UNSHARE_CMD`, random seed/shuffle, and per-test temp dir logs.

