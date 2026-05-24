# Research: sources/base-system/systemd/test/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service

Source group: `group-008969-2cbd7e1e80f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `TEST-23-UNIT-FILE-ExtraFileDescriptors-child.sh`
- Purpose: Verifies systemd-passed extra file descriptors are exposed as expected.
- Key symbols/config: `LISTEN_FDS`, `LISTEN_FDNAMES`, FD loop from `3..(3+LISTEN_FDS-1)`, indirect expansion `${!i}`.
- Dependencies/integration: Sources `../units/util.sh` for `assert_eq`; reads `/proc/self/fd/<n>` symlink targets.
- Risks/study notes: `/proc/self/fd` target string formatting can vary; strict `set -eux -o pipefail` makes minor mismatch fail hard.

### `TEST-23-UNIT-FILE-binds-to.service`
- Purpose: Exercises `BindsTo=` lifecycle coupling against another unit.
- Key symbols/config: `BindsTo=` + `After=` on `...bound-by.service`; `ExecStopPost=systemctl kill ... -sRTMIN+1 TEST-23-UNIT-FILE.service`.
- Dependencies/integration: Depends on `...bound-by.service`; uses signal back to test harness unit.
- Risks/study notes: Inline comment references `--kill-who` while command uses `--kill-whom` (possible comment drift being tested).

### `TEST-23-UNIT-FILE-bound-by.service`
- Purpose: Short-lived bound target used to drive `BindsTo=` behavior.
- Key symbols/config: `ExecStart=sleep 0.7`.
- Dependencies/integration: Paired with `...binds-to.service`.
- Risks/study notes: Timing-sensitive; short sleep can expose scheduler/race variance.

### `TEST-23-UNIT-FILE-fail.service`
- Purpose: Deterministic failing unit for failure-path dependency tests.
- Key symbols/config: `OnFailure=...uphold.service`, `ExecStart=false`.
- Dependencies/integration: Triggers uphold chain after failure.
- Risks/study notes: No retries in this unit; behavior relies on `OnFailure` semantics only.

### `TEST-23-UNIT-FILE-joins-namespace-of-1.service`
- Purpose: Namespace anchor service for `JoinsNamespaceOf=` tests.
- Key symbols/config: `Type=notify`, `NotifyAccess=all`, `MountAPIVFS=yes`, `PrivateTmp=yes`, creates `/tmp/shared-private-file`.
- Dependencies/integration: Other units join its namespace and validate shared `/tmp`.
- Risks/study notes: Requires notify readiness to avoid race; long-running `sleep infinity`.

### `TEST-23-UNIT-FILE-joins-namespace-of-2.service`
- Purpose: Validates joined namespace can see anchor-created file and write new file.
- Key symbols/config: `JoinsNamespaceOf=...-1.service`, oneshot `ExecStart=test -e /tmp/shared-private-file` then `touch /tmp/hoge`.
- Dependencies/integration: Must run while namespace from `-1` is active.
- Risks/study notes: Ordering is external; unit file alone does not encode `After=`.

### `TEST-23-UNIT-FILE-joins-namespace-of-3.service`
- Purpose: Verifies previous joined unit side effects persist in same namespace.
- Key symbols/config: Joins `...-1.service`; checks `/tmp/shared-private-file` and `/tmp/hoge`.
- Dependencies/integration: Depends on prior execution of `...-2.service`.
- Risks/study notes: Strongly order-dependent across test steps.

### `TEST-23-UNIT-FILE-joins-namespace-of-4.service`
- Purpose: Tests joining namespace of another unit while itself being notify/long-lived.
- Key symbols/config: `JoinsNamespaceOf=...-5.service`; creates `/tmp/shared-private-file`.
- Dependencies/integration: Coupled with `...-5.service` check.
- Risks/study notes: Directionality of namespace join is subtle; study with execution order.

### `TEST-23-UNIT-FILE-joins-namespace-of-5.service`
- Purpose: Consumer check for file visibility in namespace-join pair (`4`/`5`).
- Key symbols/config: oneshot test for `/tmp/shared-private-file`; `PrivateTmp=yes`.
- Dependencies/integration: Works with `...-4.service`.
- Risks/study notes: Pass/fail depends on startup sequencing external to this unit.

### `TEST-23-UNIT-FILE-joins-namespace-of-6.service`
- Purpose: Creates marker `x` in namespace graph centered on unit `8`.
- Key symbols/config: `JoinsNamespaceOf=...-8.service`; notify service touches `/tmp/shared-private-file-x`.
- Dependencies/integration: Feeds preconditions for units `7`, `8`, `9`.
- Risks/study notes: Inter-unit ordering must ensure marker exists before `8` prechecks.

### `TEST-23-UNIT-FILE-joins-namespace-of-7.service`
- Purpose: Intermediate validator/writer in shared namespace scenario.
- Key symbols/config: checks `x` exists and `y` absent, then `touch /tmp/hoge`.
- Dependencies/integration: Joins `...-8.service`; prepares `/tmp/hoge` for `8` pre-start.
- Risks/study notes: Encodes a temporal assertion (`y` must not exist yet).

### `TEST-23-UNIT-FILE-joins-namespace-of-8.service`
- Purpose: Central service verifying preconditions then creating marker `y`.
- Key symbols/config: `ExecStartPre` requires `/tmp/shared-private-file-x` and `/tmp/hoge`; `ExecStart` touches `/tmp/shared-private-file-y`.
- Dependencies/integration: Namespace joined by `6`, `7`, `9`.
- Risks/study notes: Pre-start checks make race conditions explicit and intentionally strict.

### `TEST-23-UNIT-FILE-joins-namespace-of-9.service`
- Purpose: Final state verifier for namespace-sharing sequence.
- Key symbols/config: checks `x`, `y`, and `hoge` all exist.
- Dependencies/integration: Joins `...-8.service`; expects effects from `6/7/8`.
- Risks/study notes: Fails if any prior unit didn’t run or shared namespace wasn’t reused.

### `TEST-23-UNIT-FILE-namespaced.service`
- Purpose: Tests runtime mount/namespace behavior in active service.
- Key symbols/config: `Type=notify`, `RemainAfterExit=yes`, `PrivateTmp=yes`, `BindPaths=...marker-fixed`, `InaccessiblePaths=/run/inaccessible`; waits for runtime marker.
- Dependencies/integration: Reads fixed marker file and runtime-updated marker; verifies inaccessible path isolation.
- Risks/study notes: Poll loop (`sleep 0.1`) can prolong/flake under slow I/O; relies on external creation of runtime marker.

### `TEST-23-UNIT-FILE-non-namespaced.service`
- Purpose: Control unit for marker-wait logic without namespace hardening.
- Key symbols/config: `Type=notify`, `RemainAfterExit=yes`, `RuntimeMaxSec=5`; polls `/tmp/testfile-marker-runtime`.
- Dependencies/integration: Compared against `...namespaced.service` behavior.
- Risks/study notes: Short runtime cap may terminate before marker appears if orchestration is delayed.

### `TEST-23-UNIT-FILE-oneshot-restartforce.sh`
- Purpose: Script that fails once then succeeds, for restart-force semantics tests.
- Key symbols/config: if file exists exit `0`; else create file and exit `2`.
- Dependencies/integration: Caller provides marker path argument.
- Risks/study notes: Exit code `2` is intentional signal; semantics depend on unit restart policy mapping.

### `TEST-23-UNIT-FILE-openfile-child.sh`
- Purpose: Verifies opened file descriptors carry expected stream contents.
- Key symbols/config: checks `LISTEN_FDS`, `LISTEN_FDNAMES`; `read -u <fd>` and compare to `${!i}`.
- Dependencies/integration: Uses `assert_eq` from `util.sh`; expects pre-opened readable FDs.
- Risks/study notes: Blocking `read` behavior can hang if FD data not prewritten.

### `TEST-23-UNIT-FILE-openfile-server.socket`
- Purpose: Socket-activated endpoint for OpenFile/socket tests.
- Key symbols/config: `ListenStream=/tmp/test.sock`, `Accept=yes`.
- Dependencies/integration: Spawns `openfile-server@.service` per connection.
- Risks/study notes: `/tmp/test.sock` cleanup/leftovers can affect reruns.

### `TEST-23-UNIT-FILE-openfile-server@.service`
- Purpose: Per-connection echo-like service for socket test path.
- Key symbols/config: `StandardInput=socket`, `StandardOutput=socket`, `ExecStart=echo "Socket"`.
- Dependencies/integration: Triggered by template activation from `.socket` unit.
- Risks/study notes: Minimal handler; primarily validates socket plumbing not protocol logic.

### `TEST-23-UNIT-FILE-prop-stop-one.service`
- Purpose: Receiver side of stop-propagation test.
- Key symbols/config: `StopPropagatedFrom=...-two.service`, `Wants`/`After` sender, `ExecStopPost` sends `USR2` to harness.
- Dependencies/integration: Coupled directly with `...-prop-stop-two.service` and test driver unit.
- Risks/study notes: Observability relies on signal delivery from `ExecStopPost`.

### `TEST-23-UNIT-FILE-prop-stop-two.service`
- Purpose: Sender/trigger unit for stop-propagation behavior.
- Key symbols/config: `ExecStart=sleep 1.5`.
- Dependencies/integration: Stopped lifecycle should propagate to `...-prop-stop-one.service`.
- Risks/study notes: Duration-based trigger can be timing-sensitive under load.

### `TEST-23-UNIT-FILE-retry-fail.service`
- Purpose: Conditional failure dependency for retry/uphold path.
- Key symbols/config: oneshot + `RemainAfterExit=yes`; exits success only if `/tmp/TEST-23-UNIT-FILE-retry-fail` exists; `Restart=no`.
- Dependencies/integration: Required by `...retry-upheld.service`.
- Risks/study notes: External file toggle controls behavior; explicit no-restart isolates retry logic elsewhere.

### `TEST-23-UNIT-FILE-retry-upheld.service`
- Purpose: Dependent unit meant to be upheld once dependency succeeds.
- Key symbols/config: `Requires=` + `After=` on `...retry-fail.service`; oneshot `ExecStart=echo ok`.
- Dependencies/integration: Target of uphold by `...retry-uphold.service`.
- Risks/study notes: Success hinges entirely on dependency state transition.

### `TEST-23-UNIT-FILE-retry-uphold.service`
- Purpose: Long-running unit that `Upholds=` another unit.
- Key symbols/config: `Upholds=...retry-upheld.service`, `ExecStart=sleep infinity`.
- Dependencies/integration: Drives automatic keeping/retry behavior for upheld unit set.
- Risks/study notes: Infinite sleep means cleanup/teardown correctness matters in tests.

### `TEST-23-UNIT-FILE-short-lived.service`
- Purpose: Repeatedly restartable short-lived service for uphold/start-limit behavior.
- Key symbols/config: `StopWhenUnneeded=yes`, `StartLimitBurst=15`, `StartLimitIntervalSec=1h`, runs `...short-lived.sh`.
- Dependencies/integration: Typically upheld by `...uphold.service`.
- Risks/study notes: Increased burst avoids throttling during stress; still susceptible to timing flakiness.

### `TEST-23-UNIT-FILE-short-lived.sh`
- Purpose: Stateful helper script to count invocations and signal harness at threshold.
- Key symbols/config: counter file `/tmp/TEST-23-UNIT-FILE.counter`; on count `5`, sends `USR1` to `TEST-23-UNIT-FILE.service`; then `sleep 1.5`.
- Dependencies/integration: Used by `...short-lived.service`; signal consumed by test harness.
- Risks/study notes: Shared `/tmp` state must be reset between runs to avoid cross-test contamination.

### `TEST-23-UNIT-FILE-specifier-j-depends-wants.service`
- Purpose: Dependency endpoint for `%j` specifier expansion test.
- Key symbols/config: oneshot touches `/tmp/test-specifier-j-wants`.
- Dependencies/integration: Pulled by `...specifier-j-wants.service` through specifier-expanded unit name.
- Risks/study notes: Validates dependency resolution rather than runtime complexity.

### `TEST-23-UNIT-FILE-specifier-j-wants.service`
- Purpose: Tests `%j` expansion in `Wants=`/`After=` and command path checks.
- Key symbols/config: `Wants=...depends-%j.service`; tests `/tmp/test-specifier-j-%j`; touches `/tmp/tetsuite-23-specifier-j-done`.
- Dependencies/integration: Must resolve `%j` consistently across dependency and `ExecStart`.
- Risks/study notes: Output filename contains `tetsuite` spelling (likely intentional or typo to note during assertions).

### `TEST-23-UNIT-FILE-success.service`
- Purpose: Deterministic success unit that triggers failure unit via `OnSuccess=`.
- Key symbols/config: `OnSuccess=...fail.service`, `ExecStart=true`.
- Dependencies/integration: Chains into failure-path tests from a success event.
- Risks/study notes: Useful to verify `OnSuccess` hook execution ordering.

### `TEST-23-UNIT-FILE-upheldby-install.service`
- Purpose: Tests `UpheldBy=` declaration through `[Install]` metadata.
- Key symbols/config: `[Install] UpheldBy=...retry-uphold.service`; service itself is `sleep infinity`.
- Dependencies/integration: Installation-time relationship expected to back-link uphold behavior.
- Risks/study notes: Requires enable/install step to materialize relationship; runtime alone is insufficient.

### `TEST-23-UNIT-FILE-uphold.service`
- Purpose: Base uphold service for short-lived unit.
- Key symbols/config: `Upholds=...short-lived.service`, `ExecStart=sleep infinity`.
- Dependencies/integration: Keeps/restarts short-lived unit under test.
- Risks/study notes: Behavior depends on precise `Upholds=` semantics and start-limit configuration of target.

### `success-failure-test-failure.service`
- Purpose: Failure hook target that records failure path execution.
- Key symbols/config: `Type=notify`; appends `failure` to `/tmp/success-failure-test-result`; notifies ready; sleeps.
- Dependencies/integration: Triggered by `OnFailure=` from `success-failure-test.service`.
- Risks/study notes: Persistent sleep keeps evidence unit active for inspection.

### `success-failure-test-success.service`
- Purpose: Success hook target that records success path execution.
- Key symbols/config: `Type=notify`; appends `success` to result file; notify + sleep.
- Dependencies/integration: Triggered by `OnSuccess=` from `success-failure-test.service`.
- Risks/study notes: Combined with failure hook, helps verify both paths across restarts.

### `success-failure-test.service`
- Purpose: Core scenario for `OnSuccess`/`OnFailure` behavior under `Restart=always`.
- Key symbols/config: `OnSuccess=` and `OnFailure=` hooks; `ExecStart` succeeds only after `ExecStopPost` has created `/tmp/success-failure-test-ran`; writes `/tmp/success-failure-test-ran2` on later run.
- Dependencies/integration: Drives both hook units and uses notify readiness for synchronization.
- Risks/study notes: Multi-cycle behavior is stateful and restart-order sensitive; artifact files must be cleaned for deterministic results.

