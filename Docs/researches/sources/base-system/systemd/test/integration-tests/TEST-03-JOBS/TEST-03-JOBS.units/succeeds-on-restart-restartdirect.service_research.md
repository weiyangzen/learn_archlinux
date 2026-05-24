# Research: sources/base-system/systemd/test/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.service

Source group: `group-008947-592eb8e66381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `always-activating.service`
- **Purpose:** Test a service that stays in `activating` indefinitely.
- **Key config:** `Type=notify` + `ExecStart=sleep infinity`; no `systemd-notify --ready`, so activation never completes.
- **Dependencies:** `Requires=` and `After=` on `always-activating.socket`.
- **Integration role:** Exercises job handling with units stuck in activation state.
- **Risks/study notes:** Can hang test flows if teardown/timeout logic is weak.

### `always-activating.socket`
- **Purpose:** Socket unit that triggers `always-activating.service`.
- **Key config:** `ListenStream=/run/test-03-always-activating.sock`.
- **Dependencies:** Implicitly paired with service via naming/activation pattern.
- **Integration role:** Provides socket-activation path into a never-ready service.
- **Risks/study notes:** Requires writable `/run`; stale socket paths can interfere between runs.

### `counter.service`
- **Purpose:** Count restart-related events while tied to two restart-mode test services.
- **Key config:** `BindsTo=` + `After=` both `sleep-infinity-restart-{normal,direct}.service`; `Type=notify`; runs `counter.sh`.
- **Dependencies:** External script path under `/usr/lib/systemd/tests/testdata/...`.
- **Integration role:** Observability helper for restart behavior comparisons.
- **Risks/study notes:** Strong lifecycle coupling via `BindsTo`; script path must exist in test image.

### `counter.sh`
- **Purpose:** Increment persistent counter, signal readiness, then stay alive.
- **Key config/symbols:** `COUNTER_FILE=/tmp/test-03-restart-counter`; increment via arithmetic expansion; `systemd-notify --ready`; `sleep infinity`.
- **Dependencies:** Bash, writable `/tmp`, `systemd-notify`.
- **Integration role:** Used by `counter.service` to expose restart count state.
- **Risks/study notes:** Fails if counter file missing/unreadable; `set -eux` makes failures immediate and visible.

### `fails-on-restart-restartdirect.service`
- **Purpose:** Deterministic failure service to test restart throttling with direct mode.
- **Key config:** `ExecStart=false`, `Restart=on-failure`, `RestartMode=direct`, `StartLimitIntervalSec=1m`, `StartLimitBurst=3`.
- **Dependencies:** None beyond service manager semantics.
- **Integration role:** Negative case for restart policy + rate limiting.
- **Risks/study notes:** Quickly hits start-limit; expected failure path, not a functional service.

### `fails-on-restart-restartdirect.target`
- **Purpose:** Pull-in wrapper for direct-mode failing service.
- **Key config:** `Requires=fails-on-restart-restartdirect.service`.
- **Dependencies:** Required service must be loadable.
- **Integration role:** Makes transaction/job testing easier via target start.
- **Risks/study notes:** Target start fails if required service cannot be activated.

### `fails-on-restart.service`
- **Purpose:** Same deterministic failure case, but `RestartMode=normal`.
- **Key config:** `ExecStart=false`, `Restart=on-failure`, `RestartMode=normal`, same start-limit settings.
- **Dependencies:** None external.
- **Integration role:** Baseline to compare with direct mode behavior.
- **Risks/study notes:** Also expected to hit start limit rapidly.

### `fails-on-restart.target`
- **Purpose:** Pull-in wrapper for normal-mode failing service.
- **Key config:** `Requires=fails-on-restart.service`.
- **Dependencies:** Required service unit.
- **Integration role:** Entry point for transaction-level assertions.
- **Risks/study notes:** Failure propagates through `Requires`.

### `hello-after-sleep.target`
- **Purpose:** Ordering test: delay “hello” until sleep completes.
- **Key config:** `Wants=sleep.service hello.service`, `After=sleep.service`, `Before=hello.service`.
- **Dependencies:** `sleep.service`, `hello.service`.
- **Integration role:** Verifies ordering edges in a target transaction.
- **Risks/study notes:** `Wants` is non-fatal pull-in; ordering still applies if both queued.

### `hello.service`
- **Purpose:** Minimal observable action unit.
- **Key config:** `ExecStart=echo "Hello World"` (oneshot-like behavior by default for short command).
- **Dependencies:** Shell/echo availability.
- **Integration role:** Marker endpoint after ordering constraints.
- **Risks/study notes:** Very short-lived; log capture timing matters in tests.

### `propagatestopto-and-pullin.target`
- **Purpose:** Test `PropagatesStopTo` with explicit pull-in.
- **Key config:** `Requires=` + `After=` `sleep-infinity-simple.service`; `PropagatesStopTo=` same service.
- **Dependencies:** `sleep-infinity-simple.service`.
- **Integration role:** Ensures stop propagation works when dependency is also part of transaction.
- **Risks/study notes:** Distinguishes propagation semantics from ordinary dependency stop behavior.

### `propagatestopto-indirect.target`
- **Purpose:** Test stop propagation through an intermediate target.
- **Key config:** `PropagatesStopTo=propagatestopto-and-pullin.target`.
- **Dependencies:** Upstream target behavior.
- **Integration role:** Checks indirect propagation paths.
- **Risks/study notes:** Interpretation depends on whether propagation is evaluated transitively in scenario.

### `propagatestopto-only.target`
- **Purpose:** Test `PropagatesStopTo` without pull-in requirements.
- **Key config:** `PropagatesStopTo=sleep-infinity-simple.service`.
- **Dependencies:** Target service exists; not required for start.
- **Integration role:** Separates stop-propagation effect from `Requires/Wants`.
- **Risks/study notes:** Starting this target alone may not start the service, but stopping should propagate if active.

### `restart-on-failure.service`
- **Purpose:** Side-effect marker service for failure hooks.
- **Key config:** `Type=oneshot`, `ExecStart=touch /tmp/test-03-restart-failure-flag`.
- **Dependencies:** Writable `/tmp`.
- **Integration role:** Referenced by `OnFailure=` in restart-mode tests.
- **Risks/study notes:** File-based assertion is simple but sensitive to cleanup between tests.

### `sleep-infinity-restart-direct.service`
- **Purpose:** Long-running service with restart-on-failure in direct mode.
- **Key config:** `ExecStart=sleep infinity`, `Restart=on-failure`, `RestartMode=direct`, `OnFailure=restart-on-failure.service`.
- **Dependencies:** Failure marker unit.
- **Integration role:** Compared against normal mode for `OnFailure`/restart job semantics.
- **Risks/study notes:** Needs induced failure to exercise path; otherwise sleeps forever.

### `sleep-infinity-restart-normal.service`
- **Purpose:** Same as above, but normal restart mode.
- **Key config:** `ExecStart=sleep infinity`, `Restart=on-failure`, `RestartMode=normal`, `OnFailure=restart-on-failure.service`.
- **Dependencies:** Failure marker unit.
- **Integration role:** Baseline for restart-mode comparison.
- **Risks/study notes:** Behavioral differences likely appear around failure state transitions and hook triggering.

### `sleep-infinity-simple.service`
- **Purpose:** Stable always-running service used in stop-propagation tests.
- **Key config:** `Type=simple`, `ExecStart=sleep infinity`.
- **Dependencies:** None special.
- **Integration role:** Target of `PropagatesStopTo` from multiple targets.
- **Risks/study notes:** Must be cleaned up explicitly; otherwise persists.

### `sleep.service`
- **Purpose:** Deterministic delay unit.
- **Key config:** `Type=oneshot`, `ExecStart=sleep 60`.
- **Dependencies:** `sleep` utility.
- **Integration role:** Provides ordering anchor before `hello.service`.
- **Risks/study notes:** Adds real-time test latency; may need timeout margins.

### `succeeds-on-restart-restartdirect.service`
- **Purpose:** Flaky-then-successful unit to validate restart recovery in direct mode.
- **Key config:** `Type=oneshot`, script `succeeds-on-restart.sh`, `Restart=on-failure`, `RestartMode=direct`.
- **Dependencies:** Script path under `/usr/lib/systemd/tests/testdata/...`.
- **Integration role:** Positive restart case for direct mode.
- **Risks/study notes:** Relies on marker file state; leftover file can invert expected outcome.

### `succeeds-on-restart-restartdirect.target`
- **Purpose:** Pull-in wrapper for direct-mode success-on-restart service.
- **Key config:** `Requires=succeeds-on-restart-restartdirect.service`.
- **Dependencies:** Required service unit.
- **Integration role:** Clean trigger surface for test transactions.
- **Risks/study notes:** Requirement makes target result tightly coupled to service behavior.

### `succeeds-on-restart.service`
- **Purpose:** Same flaky-then-successful case in normal restart mode.
- **Key config:** `Type=oneshot`, same script, `Restart=on-failure`, `RestartMode=normal`.
- **Dependencies:** Script path + filesystem marker behavior.
- **Integration role:** Baseline for direct-vs-normal success path comparison.
- **Risks/study notes:** Same marker-file sensitivity as direct variant.

### `succeeds-on-restart.sh`
- **Purpose:** First run fails, second run succeeds.
- **Key config/symbols:** Uses sentinel `/succeeds-on-restart.ko`; create+`exit 1` if absent, remove+`exit 0` if present.
- **Dependencies:** Root filesystem write permission at `/`.
- **Integration role:** Deterministic restart test payload.
- **Risks/study notes:** Writes to `/` can fail in restricted environments; stale sentinel breaks determinism.

### `succeeds-on-restart.target`
- **Purpose:** Pull-in wrapper for normal-mode success-on-restart service.
- **Key config:** `Requires=succeeds-on-restart.service`.
- **Dependencies:** Service unit availability.
- **Integration role:** Entry point for normal-mode restart success assertions.
- **Risks/study notes:** Propagates required-service failure directly.

### `unstoppable.service`
- **Purpose:** Test pathological stop behavior / self-resurrection.
- **Key config:** `Type=oneshot`, `RemainAfterExit=yes`, `ExecStart=echo ...`, `ExecStop=systemctl start --no-block unstoppable.service`.
- **Dependencies:** `systemctl` callable during stop.
- **Integration role:** Exercises job engine handling of stop/start feedback loops.
- **Risks/study notes:** Can create hard-to-stop loops; requires strong test isolation and cleanup logic.

