# Research: sources/base-system/nftables/tests/shell/helpers/set_flush_add_atomic_helpers

Source group: `group-004205-48af62d16fb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/helpers/json-diff-pretty.sh`
- **Purpose:** Compare two JSON files twice: raw unified diff, then pretty-printed diff for readability/noise reduction.
- **Important symbols/config:** `BASEDIR`, `FILE1`, `FILE2`, local `pretty()` wrapper calling `json-pretty.sh`.
- **Dependencies:** `bash`, `diff`, process substitution (`<(...)`), sibling helper `json-pretty.sh`.
- **Integration role:** Debug helper used by shell tests/maintainers when JSON dump mismatches need triage.
- **Risks:** Uses `|| :` on both diff commands, so script always exits success; suitable for diagnostics, not enforcement.
- **Study notes:** Prints explicit command line first, useful for reproducing mismatches manually.

### `sources/base-system/nftables/tests/shell/helpers/json-pretty.sh`
- **Purpose:** Stable JSON pretty-printer with `jq` preferred and `python3` fallback.
- **Important symbols/config:** `exec_pretty()`; argument policy: stdin or one JSON file max.
- **Dependencies:** `jq` (optional), `python3` + stdlib `json`, `bash`.
- **Integration role:** Canonical formatting step for JSON dump normalization in test comparisons.
- **Risks:** “Stable identical output” assumption across `jq`/Python can drift with tool versions or key-order behavior.
- **Study notes:** Uses `exec` for tool handoff (no extra shell layer), which simplifies failure surface.

### `sources/base-system/nftables/tests/shell/helpers/json-sanitize-ruleset.sh`
- **Purpose:** Normalize unstable fields in nft JSON dumps (`version`, `release_name`, `handle`) to keep golden files reproducible.
- **Important symbols/config:** `do_sed()` with two regex transforms; supports stdin mode or in-place file edits.
- **Dependencies:** `sed`, `bash`.
- **Integration role:** Pre-diff sanitization stage in `test-wrapper.sh` before pretty-print/JSON comparison.
- **Risks:** Regex targets only first line for metainfo/handle replacement (`1s/...`), so format changes can bypass sanitization.
- **Study notes:** In file mode, validates file existence before `sed -i`, with clear fatal errors.

### `sources/base-system/nftables/tests/shell/helpers/lib.sh`
- **Purpose:** Shared minimal utility library for shell tests.
- **Important symbols/config:** `assert_pass`, `assert_fail` (consume previous command status); optional hook `assert_failout`; `wait_local_port_listen`.
- **Dependencies:** `ip netns exec`, `awk`, `grep`, `/proc/net/{tcp,udp,...}`.
- **Integration role:** Imported by tests via `NFT_TEST_LIBRARY_FILE`; provides pass/fail reporting and short polling primitive.
- **Risks:** `assert_*` correctness depends on being called immediately after target command; `wait_local_port_listen` has fixed retry budget and no explicit failure return path.
- **Study notes:** TCP check adds state `0A` (LISTEN) match; other protocols only check port presence.

### `sources/base-system/nftables/tests/shell/helpers/nft-valgrind-wrapper.sh`
- **Purpose:** Run nft binary under valgrind via libtool and capture per-process logs.
- **Important symbols/config:** `SUFFIX` timestamp+PID, `--error-exitcode=122`, `NFT_TEST_TESTTMPDIR`, `_NFT_TEST_VALGRIND_VGDB_PREFIX`, `NFT_TEST_VALGRIND_OPTS`, `NFT_REAL`.
- **Dependencies:** `libtool`, `valgrind`, shell arrays/globbing.
- **Integration role:** Failure signaling path for memory diagnostics; writes `rc-failed-valgrind` marker consumed by wrapper logic.
- **Risks:** Relies on environment variables being pre-set; if missing, logging paths/prefixes can break silently until runtime.
- **Study notes:** On valgrind error code `122`, appends args and log list to a dedicated failure file for postmortem tooling.

### `sources/base-system/nftables/tests/shell/helpers/random-source.sh`
- **Purpose:** Generate deterministic random-byte stream for tools supporting `--random-source` (`sort`, `shuf`).
- **Important symbols/config:** Seed built from argv (`len:value` framing); OpenSSL fast path vs shell/`sha256sum`/`awk` fallback.
- **Dependencies:** `openssl` (preferred), else `sha256sum`, `awk`, `bash`.
- **Integration role:** Reproducibility helper for randomized test data selection.
- **Risks:** Fallback path appears buggy/noisy: `idx="$((idx++))"` likely prevents monotonic increment; `echo ">>>$seed" >> a` writes debug junk to file `a`.
- **Study notes:** OpenSSL path intentionally does not guarantee cross-platform identical bytes, only per-environment determinism.

### `sources/base-system/nftables/tests/shell/helpers/set_flush_add_atomic_helpers`
- **Purpose:** Test skeleton for race-sensitive kernel fixes around set lookup during concurrent flush+re-add under packet flood.
- **Important symbols/config:** Global namespaces `R/S/C`, `ip_s`; `TIMEOUT`; core funcs `set_flush_add_create_topo`, `load_ruleset`, `reload_set`, `monitor_counter`, `set_flush_add_atomic_run_test`.
- **Dependencies:** `ip netns`, `nft`, `ping`, `timeout`, `sysctl`, temp files for stop signaling.
- **Integration role:** Reusable harness used by concrete tests to validate no unintended packet acceptance during dynamic set replacement.
- **Risks:** Heavy reliance on background jobs and temp-file coordination; race/timing sensitivity may cause flaky outcomes on slow/busy systems.
- **Study notes:** Uses a dynamic `bogon` set + counter as failure oracle (“must not match” path must stay at zero).

### `sources/base-system/nftables/tests/shell/helpers/set_match_nomatch_helpers`
- **Purpose:** Broad randomized skeleton validating set/map behavior for both match and nomatch paths in control plane and packet path.
- **Important symbols/config:** Topology setup (`create_topo`), rule loader (`load_ruleset`), generators (`gen_random_address/range(s)`), validators (`test_match`, `test_nomatch`, range variants), mutators (`add_to_set`, `del_from_set`), orchestrator `set_match_nomatch_run_test`.
- **Dependencies:** `ip netns`, `nft`, `ping`, `sysctl`, temp files, bash random arithmetic.
- **Integration role:** Stress-style regression harness for hash/rbtree set behaviors, including add/delete churn and per-element counters.
- **Risks:** Randomized branching can make failures hard to reproduce unless seed/control is added; many background pings amplify timing variance.
- **Study notes:** Some code looks inherited/stale (e.g., `check_counter` references chain/table names not created by this harness), worth verifying call paths for dead code.

### `sources/base-system/nftables/tests/shell/helpers/test-wrapper.sh`
- **Purpose:** Main per-test executor: run test, capture outputs, compare dumps, run syntax checks, handle skips, and emit normalized result codes/artifacts.
- **Important symbols/config:** `rc_test/rc_dump/rc_chkdump/rc_valgrind/rc_tainted`; dump files (`.nft`, `.json-nft`, `.nodump`); `DUMPGEN`; tag parser for `NFT_TEST_REQUIRES(...)`/`NFT_TEST_SKIP(...)`; environment vars `NFT_TEST_*`.
- **Dependencies:** `bash`, `sed`, `diff/cmp`, `nft`, `/proc` (`uptime`, `kernel/tainted`), helper scripts (`json-pretty`, `json-sanitize-ruleset`), optional mount namespace.
- **Integration role:** Central orchestration layer called by `run-tests.sh`; enforces expected ruleset snapshots and post-test invariants.
- **Risks:** Large, stateful script with many conditionals; subtle env misconfiguration can alter behavior (skip logic, JSON checks, dump regeneration). Also intentionally tolerates known JSON-check gaps when no `.json-nft` exists.
- **Study notes:** Exit-code mapping is deliberate: reserves `121-125` for wrapper-class failures and writes both raw test RC and wrapper RC artifacts for downstream reporting.

