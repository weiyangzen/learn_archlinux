# Research: sources/base-system/systemd/test/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue3166-fail-on-restart.service

Source group: `group-008954-4f3c6bfade26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `defer-reactivation.service`
- Purpose: Service payload for testing `DeferReactivation=yes` timer behavior; logs start times and stays active for 5 seconds.
- Key config/symbols: `Type=simple`, `ExecStart=bash -c 'date +%s >>/tmp/defer-reactivation.log; sleep 5'`.
- Dependencies: `bash`, `date`, `sleep`, writable `/tmp`.
- Integration role: Trigger target for `defer-reactivation.timer`; timestamp log is the observable test artifact.
- Risks: Timing-sensitive; host load/jitter can affect expected trigger cadence analysis.
- Study notes: Compare logged epoch values to timer interval to confirm deferred reactivation semantics.

### `defer-reactivation.timer`
- Purpose: Timer-side reproduction for deferred reactivation semantics.
- Key config/symbols: `OnCalendar=*:*:0/5` (every 5s), `AccuracySec=1us` (tight scheduling), `DeferReactivation=yes`.
- Dependencies: systemd timer engine and associated `.service` unit.
- Integration role: Drives `defer-reactivation.service`; validates that activations are deferred relative to active/running service state.
- Risks: Microsecond accuracy is aspirational in many environments; assertions should tolerate scheduler variance.
- Study notes: Pair with service runtime (`sleep 5`) to check overlap/non-overlap behavior.

### `issue14566-repro.service`
- Purpose: Reproducer unit for issue 14566 lifecycle/cleanup behavior.
- Key config/symbols: `ExecStart=/usr/lib/systemd/tests/testdata/TEST-07-PID1.units/%N.sh`, `ExecStopPost=true`, `KillMode=mixed`.
- Dependencies: Companion script resolved by `%N` (unit name), systemd kill semantics.
- Integration role: Launches leak-prone script and enforces stop-phase path for PID1 behavior testing.
- Risks: Path coupling to testdata layout; failures if script location differs.
- Study notes: `KillMode=mixed` is central; test likely inspects whether spawned child is handled correctly on stop.

### `issue14566-repro.sh`
- Purpose: Creates a persistent child process and records PID, to test service stop/cleanup behavior.
- Key config/symbols: `sleep infinity &`, `echo $! >/leakedtestpid`, `wait $!`.
- Dependencies: POSIX shell/Bash, writable root path `/leakedtestpid`.
- Integration role: Payload for `issue14566-repro.service`; exposes a “leaked child” candidate.
- Risks: Writes in `/`; permission/environment assumptions in hardened test setups.
- Study notes: `wait` keeps main script attached to child lifecycle, useful for kill-mode edge cases.

### `issue16115-repro-1.service`
- Purpose: Reproducer for issue 16115 using `Restart=on-abnormal` with failing `ExecCondition`.
- Key config/symbols: `ExecCondition=false`, `Restart=on-abnormal`, `RestartSec=1`, `ExecStart=sleep 100`.
- Dependencies: systemd condition/restart state machine.
- Integration role: Verifies whether condition failure is (or is not) classified as abnormal restart trigger.
- Risks: Easy to misread condition-failure vs start-failure semantics.
- Study notes: `ExecStart` is likely never reached; focus is restart decision path after condition failure.

### `issue16115-repro-2.service`
- Purpose: Same reproducer family but with `Restart=on-failure`.
- Key config/symbols: `ExecCondition=false`, `Restart=on-failure`, `RestartSec=1`.
- Dependencies: same as above.
- Integration role: Comparative case against `on-abnormal` and `always`.
- Risks: Test logic may depend on exact historical interpretation of `ExecCondition` result.
- Study notes: Useful for matrix testing restart policies across identical failure mode.

### `issue16115-repro-3.service`
- Purpose: Reproducer for issue 22257 path with `Restart=always` and failing condition.
- Key config/symbols: `Restart=always`, `ExecCondition=false`, `RestartSec=1`.
- Dependencies: systemd restart policy handling.
- Integration role: Third leg of restart-policy comparison set.
- Risks: Potential restart loop pressure if test harness does not cap runtime.
- Study notes: Contrast with previous two to isolate policy-specific behavior.

### `issue2467.service`
- Purpose: Service-side setup for socket-trigger/start-limit regression test.
- Key config/symbols: `Requires=issue2467.socket`, `ConditionPathExistsGlob=/tmp/nonexistent`, high `StartLimitInterval/Burst`.
- Dependencies: companion socket unit; path condition intentionally false.
- Integration role: Ensures service start is blocked by condition while socket triggers accumulate; avoids service start-limit being bottleneck.
- Risks: Relies on nonexistent path invariant; accidental file creation in `/tmp` could alter behavior.
- Study notes: Explicit comment indicates test target is socket trigger limit, not service start throttling.

### `issue2467.socket`
- Purpose: Socket trigger source for issue 2467 reproduction.
- Key config/symbols: `ListenStream=/run/test.ctl`, `TriggerLimitIntervalSec=10`.
- Dependencies: systemd socket activation.
- Integration role: Generates repeated trigger attempts into service with failing condition.
- Risks: Environment speed variance (noted in comments) affects hitting defaults; interval override stabilizes test.
- Study notes: Comment explains adaptation for slow/no-KVM/coverage environments.

### `issue2730-alias.mount`
- Purpose: Mount unit participating in alias-resolution behavior test.
- Key config/symbols: tmpfs mount at `/issue2730`, `[Install] Alias=issue2730-alias.mount`, `WantedBy=local-fs.target`.
- Dependencies: mount infrastructure and unit install/alias logic.
- Integration role: Works with `issue2730.mount` to test alias collision/equivalence handling.
- Risks: Alias name matches unit filename here; can expose ambiguous/duplicate install semantics.
- Study notes: Compare with sibling file; content is effectively identical except unit filename.

### `issue2730.mount`
- Purpose: Primary mount unit for the same alias test scenario.
- Key config/symbols: identical tmpfs + install alias (`issue2730-alias.mount`).
- Dependencies: same as above.
- Integration role: Second unit in alias mapping test, likely validating canonical-name behavior and symlink/install handling.
- Risks: Duplicate alias ownership may cause non-deterministic enable/install outcomes if not explicitly handled.
- Study notes: Critical to inspect higher-level test assertions; this file alone does not disambiguate expected winner.

### `issue27953.service`
- Purpose: Reproducer for service activity-state correctness when launcher shell exits but background child remains.
- Key config/symbols: `Type=oneshot`, `ExecStart=bash -c 'sleep infinity & exit 0'`.
- Dependencies: Bash and process tracking in PID1.
- Integration role: Verifies unit should not remain active solely due to detached/background process after oneshot command exits.
- Risks: Behavior depends on cgroup/process accounting expectations for oneshot.
- Study notes: Description states expected invariant explicitly: inactive after shell exits.

### `issue3166-fail-on-restart.service`
- Purpose: Reproducer for restart-limit behavior on consistently failing service.
- Key config/symbols: `ExecStart=false`, `Restart=always`, `StartLimitIntervalSec=1m`, `StartLimitBurst=3`, `Type=exec`.
- Dependencies: systemd restart throttling and start-limit enforcement.
- Integration role: Generates deterministic failure loop to test transition into start-limit-hit state.
- Risks: Timing-dependent assertions around burst counting and interval reset.
- Study notes: `Type=exec` ensures failure classification occurs at exec stage, not forked shell semantics.

### `pass-fds-to-exec-no.socket`
- Purpose: Negative test for `PassFileDescriptorsToExec=`; verifies Exec hooks do not inherit listen FDs.
- Key config/symbols: `Accept=yes`, dual `ListenStream` (IPv4/IPv6 localhost:1234), `FileDescriptorName=foo`, `PassFileDescriptorsToExec=no`, shell `test` checks in `ExecStartPre/Post` and `ExecStopPre/Post`.
- Dependencies: socket unit hook execution environment, `/dev/fd/*`, `test` utility.
- Integration role: Asserts `LISTEN_FDS`/`LISTEN_FDNAMES` unset and fd 3/4 absent in hooks.
- Risks: Port 1234 conflicts; environment differences in fd exposure could cause flaky failures.
- Study notes: With `Accept=yes`, no paired `.service` needed; this isolates socket-unit Exec hook behavior.

### `pass-fds-to-exec-yes.socket`
- Purpose: Positive counterpart verifying listen FDs are passed to Exec hooks when enabled.
- Key config/symbols: Same socket setup but `PassFileDescriptorsToExec=yes`; `ExecStartPre` expects none (before sockets), later hooks expect `LISTEN_FDS=2`, `LISTEN_FDNAMES=foo:foo`, and socket fds at `/dev/fd/3` and `/dev/fd/4`.
- Dependencies: same as above.
- Integration role: Confirms phase-specific propagation semantics and named FD metadata.
- Risks: Assumes deterministic fd numbering/order and dual-stack bind success.
- Study notes: Comment on `ExecStartPre` timing is important: no sockets yet, so empty env is expected there.

### `prefix-shell.service`
- Purpose: Tests command prefix parsing and shell mode variants in `ExecStart*`.
- Key config/symbols: `Type=oneshot`, `Environment=SHLVL=100`; commands using prefixes `-`, `|`, `@`, `:`.
- Dependencies: shell invocation behavior in systemd, Bash-compatible syntax.
- Integration role: Exercises error-ignoring (`-`), shell execution (`|`), argv0/login-shell style (`@`), and literal/no-substitution behavior (`:`) in one unit; writes success flag `/tmp/TEST-07-PID1.prefix-shell.flag`.
- Risks: Shell-specific behavior can differ if default shell is unexpected.
- Study notes: Final file artifact indicates path completed; middle command with `:|"str=..." printenv str` is key for prefix interaction semantics.

