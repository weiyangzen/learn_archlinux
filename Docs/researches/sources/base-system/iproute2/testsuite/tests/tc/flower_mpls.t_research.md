# Research: sources/base-system/iproute2/testsuite/tests/tc/flower_mpls.t

Source group: `group-003371-529f5d6cf12d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/testsuite/tests/tc/batch.t`
- **Purpose:** Negative test for `tc -b` batch execution; verifies duplicate filter commands in one batch fail and emit an error.
- **Important symbols/config:** `DEV="$(rand_dev)"`; `clsact` qdisc on dummy link; temp batch file with two identical `filt add ... pref 1000 matchall action pass`; run via `"$TC" -b "$TMP"` with `STD_ERR`/`STD_OUT` capture.
- **Dependencies:** `lib/generic.sh` (`rand_dev`, `ts_ip`, `ts_tc`, `ts_err`, likely `TC`, `STD_ERR`, `STD_OUT`), `ip`, `tc`, `mktemp`, kernel support for dummy links and `clsact`.
- **Integration role:** Guards transactional/error-path behavior of tc batch mode in the iproute2 testsuite.
- **Risks:** Assumes duplicate insertion is rejected consistently; brittle if kernel/userspace semantics around duplicate filters change. No `trap` for cleanup on early abort.
- **Study notes:** Good reference for expected failure criteria: non-zero exit and non-empty stderr.

## FILE: `sources/base-system/iproute2/testsuite/tests/tc/flower_mpls.t`
- **Purpose:** Validates `flower` classifier MPLS match syntax and dump output for first/second LSE and multi-LSE cases.
- **Important symbols/config:** `reset_qdisc()` re-creates ingress qdisc between cases; uses `protocol mpls_uc flower`; tests min/max values (`label 0..1048575`, `tc 0..7`, `bos 0/1`, `ttl 0..255`), plus `mpls lse depth N ...`.
- **Dependencies:** `lib/generic.sh` (`ts_ip`, `ts_tc`, `test_on`, `rand_dev`), `tc` flower+MPLS support in kernel/userspace.
- **Integration role:** Regression coverage for parser/netlink encoding and `tc filter show` textual round-trip of MPLS match fields.
- **Risks:** `test_on` string checks are output-format sensitive; failures can come from formatting changes, not functional breakage.
- **Study notes:** Distinguishes shorthand first-LSE fields (`mpls_label`, `mpls_tc`, etc.) from structured multi-LSE form (`mpls lse depth ...`).

## FILE: `sources/base-system/iproute2/testsuite/tests/tc/mpls.t`
- **Purpose:** Exercises MPLS tc actions and verifies action dump text for key verbs.
- **Important symbols/config:** Cases for `action mpls pop`, `push`, `mac_push`, `modify`, `dec_ttl`; `reset_qdisc()` isolates each test; `matchall` filter used throughout.
- **Dependencies:** `lib/generic.sh` helpers, `tc` MPLS action support, ingress qdisc support.
- **Integration role:** Ensures CLI grammar and display output for MPLS actions remain stable across iproute2/kernel changes.
- **Risks:** Assertions rely on exact output tokens like `pipe`; output wording changes can cause false failures.
- **Study notes:** Useful quick matrix of MPLS action forms and required/optional parameters.

## FILE: `sources/base-system/iproute2/testsuite/tests/tc/pedit.t`
- **Purpose:** Comprehensive coverage of `pedit munge` translation into internal key/value/mask representation shown by `tc filter show`.
- **Important symbols/config:** `do_pedit()` resets ingress qdisc, adds `u32 match u32 0 0` with `action pedit munge ...`, then checks emitted `key #0 ... val ... mask ...`; covers raw offsets (`u32/u16/u8`) and named IP fields (`ihl/src/dst/tos/protocol/flags/ports/icmp_*`) with `set/preserve/invert/clear`.
- **Dependencies:** `lib/generic.sh` (`ts_ip`, `ts_tc`, `test_on`, `rand_dev`), `tc` pedit/u32 support, stable pedit dump formatting.
- **Integration role:** High-value regression suite for bitfield packing and mask semantics in pedit parser/encoder.
- **Risks:** Highly brittle to output formatting and representation details; large case count increases runtime and maintenance cost; semantic changes in mask display can trigger broad failures.
- **Study notes:** Embedded generator comments document how many assertions were derived, which helps regenerate expected lines when behavior intentionally changes.

## FILE: `sources/base-system/iproute2/testsuite/tests/tc/vlan.t`
- **Purpose:** Tests VLAN tc actions and their displayed parameters for both defaults and explicit values.
- **Important symbols/config:** Cases: `vlan pop`, `push`, `modify`, `pop_eth`, `push_eth`; verifies default `push/modify` protocol (`802.1Q`) and explicit protocol/priority (`802.1ad`, `priority 2`), plus MAC args for `push_eth`.
- **Dependencies:** `lib/generic.sh` helpers, kernel/userspace support for VLAN tc actions.
- **Integration role:** Regression coverage for VLAN action CLI parsing, netlink emission, and `tc filter show` rendering.
- **Risks:** Output-token matching (`test_on`) can fail on harmless formatting changes; depends on consistent naming (`802.1Q` vs equivalent formatting).
- **Study notes:** Clear side-by-side default-vs-explicit parameter behavior for `push`/`modify`, useful when validating docs or parser changes.

