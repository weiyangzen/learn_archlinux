# Research: sources/base-system/nftables/tools/nftables.service.in

Source group: `group-004252-14f83e729ee0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tools/.gitignore`
- **Purpose**: Ignore build/runtime artifacts in `tools/` so generated files are not committed.
- **Important entries**: `nftables.service` (generated unit), `*.o`, `.deps/`, `.libs/`, `nft-afl` (fuzzer binary).
- **Dependencies/assumptions**: Matches autotools/libtool-style outputs and local fuzzing builds.
- **Integration role**: Keeps source tree clean during service-file generation and fuzzing/tool compilation.
- **Risks**: Broad `*.o` ignore is expected here but could hide manually dropped object files in this dir.
- **Study notes**: Presence of `nftables.service` here confirms `.in` template is transformed at build/install time.

### `sources/base-system/nftables/tools/check-tree.sh`
- **Purpose**: Source-tree consistency gate for shell tests and expected dump artifacts.
- **Important symbols/config**:
  - `die`, `msg_err`, `msg_warn` for reporting and exit semantics (`EXIT_CODE` aggregation).
  - `array_contains` utility for whitelist checks.
  - `check_shell_dumps(TEST)` enforces `{test}.nft` xor `{test}.nodump`, optional `.json-nft`, and JSON validation via `jq`.
  - Test discovery: `find tests/shell/testcases/ -type f -executable`.
  - Shebang policy: only `#!/bin/bash` or `#!/bin/bash -e`.
  - Cross-check with `./tests/shell/run-tests.sh --list-tests`.
- **Dependencies**: `bash`, `find`, `sort`, `grep`, `sed`, `head`, optional `jq`, and project script `tests/shell/run-tests.sh`.
- **Integration role**: CI/pre-commit style sanity checker for test layout, metadata, and dump pairing.
- **Risks**:
  - Uses arrays from command substitution (`SHELL_TESTS=( $(...) )`), so filenames with whitespace are fragile.
  - JSON dump absence is only warning (known parser gap), reducing strictness.
  - Shebang policy is intentionally strict and may reject valid non-bash scripts.
- **Study notes**: Good map of expected `tests/shell/testcases/*/dumps/*.{nft,nodump,json-nft}` conventions.

### `sources/base-system/nftables/tools/nft-afl.c`
- **Purpose**: AFL/AFL++ fuzzing harness around libnftables command parsing/evaluation/netlink paths.
- **Important symbols/config**:
  - AFL compatibility layer: real AFL macros when instrumented, stdin fallback otherwise.
  - `enum nft_fuzzer_opts` + `options[]`: `--check`, `--json`, `--fuzzer`, `--random-outflags`.
  - `fuzzer_stage_param[]`: `parser`, `eval`, `netlink-ro`, `netlink-rw`.
  - `self_fault_inject_file` (`/proc/self/make-it-fail`) + `fault_inject_*` helpers for kernel fault injection during RW stage.
  - `kernel_is_tainted()` guard before/after execution.
  - `nft_afl_init()` sets `NFT_CTX_INPUT_NO_DNS`, dry-run for stages `< NETLINK_RW`, and instrumentation banner.
  - `random_outflags()` masks out `NFT_CTX_OUTPUT_JSON` unless explicitly requested.
- **Dependencies**:
  - Internal/project headers: `<nft.h>`, `<nftables.h>`, `<afl++.h>`.
  - Kernel interfaces: `/proc/sys/kernel/tainted`, `/proc/self/make-it-fail`, `getrandom`.
  - Build-time macros: `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`, `HAVE_LIBJANSSON`, AFL macros.
- **Integration role**: Dedicated fuzz target binary (`nft-afl`) for parser/evaluator/netlink robustness testing, with optional JSON-output perturbation and fault-injection stress.
- **Risks**:
  - `nft_afl_state_init()` always returns `true`; failures to open fault injector are silently treated as “no fault injection”.
  - `sleep(60)` in `nft_afl_exit` and taint sleeps can reduce fuzz throughput (intentional crash pacing).
  - For `netlink-rw`, safety relies on environment and optional `--check`; can touch kernel state if misused.
  - Option switch fallthrough from `OPT_JSON` to `OPT_INVALID` is guarded by preprocessor branch, but worth careful maintenance.
- **Study notes**: Key control point is `ctx->afl_ctx_stage` in `nft_afl_run_cmd`; this determines dry-run vs kernel-write behavior.

### `sources/base-system/nftables/tools/nftables.service.8`
- **Purpose**: Man page for systemd-based static nftables rule loading service.
- **Important content/config**:
  - Expected config path: `/etc/nftables/rules/main.nft`.
  - Template source hint: `/usr/share/doc/nftables/main.nft`.
  - Operational commands: `systemctl start nftables.service`, `systemctl enable nftables.service`.
- **Dependencies**: `systemd`, `nft(8)`, filesystem layout under `/etc/nftables`.
- **Integration role**: User/admin documentation corresponding to the unit template in `nftables.service.in`.
- **Risks**: Documentation assumes static-file workflow; runtime-generated/dynamic orchestration use cases are out of scope.
- **Study notes**: Directly ties service behavior to `main.nft` include model.

### `sources/base-system/nftables/tools/nftables.service.in`
- **Purpose**: systemd unit template for loading/flushing a static nftables ruleset.
- **Important symbols/config**:
  - Unit ordering: `Wants=network-pre.target`, `Before=network-pre.target shutdown.target`, `DefaultDependencies=no`.
  - Activation guard: `ConditionPathExists=@pkgsysconfdir@/rules/main.nft`.
  - Service hardening: `ProtectSystem=full`, `ProtectHome=true`, `StandardInput=null`.
  - Actions:
    - `ExecStart`/`ExecReload`: `flush ruleset; include ".../rules/main.nft"`.
    - `ExecStop`: `nft flush ruleset`.
  - Install target: `WantedBy=sysinit.target`.
- **Dependencies**: systemd unit parser, substituted build vars (`@sbindir@`, `@pkgsysconfdir@`), `nft` binary.
- **Integration role**: Boot-time firewall initialization unit generated from template and documented by `nftables.service.8`.
- **Risks**:
  - Uses full `flush ruleset` on start/reload/stop; misconfiguration can remove active policy before include succeeds.
  - `RemainAfterExit=yes` with oneshot is standard but can mask transient execution issues unless logs are checked.
- **Study notes**: Service is intentionally “static ruleset” oriented and runs very early (`sysinit.target` + `network-pre.target` ordering).

