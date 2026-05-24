# Research: sources/base-system/systemd/test/units/TEST-04-JOURNAL.stopped-socket-activation.sh

Source group: `group-009168-08296d6f5558`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/units/TEST-01-BASIC.sh`
- **Purpose:** Smoke test for basic PID1 behavior: colored version output, `daemon-reexec` “light setup” vs full setup, no failed units, and no early-setup re-run regressions.
- **Important symbols/config:** `SYSTEMD_COLORS=256`; container path `/run/systemd/container`; host path checks on loopback `lo`; `kernel.core_pattern`; sentinel files `/failed`, `/testok`.
- **Dependencies:** `systemctl`, `systemd-detect-virt`, `ip`, `sysctl`, `diff`, `systemd-analyze`.
- **Integration role:** Early gate validating manager lifecycle correctness before deeper suites.
- **Risks:** Environment-sensitive assertions (container/non-container branches); can fail if external network/sysctl policy is unusual.
- **Study notes:** Tied to regressions #27106 and #27187; this is a “reexec invariants” test.

## `sources/base-system/systemd/test/units/TEST-02-UNITTESTS.sh`
- **Purpose:** Orchestrates execution of unit-test binaries under `systemd-run`, with parallelization and per-test result accounting.
- **Important symbols/config:** `SYSTEMD_LIBC` export (`musl`/`glibc`), `TEST_MATCH_SUBTEST`, `TEST_PREFER_NSPAWN`, `MAX_QUEUE_SIZE`, result files `/failed`, `/skipped`, `/testok`.
- **Dependencies:** `util.sh` helpers, `xargs`, `flock`, `journalctl`, test binaries in `/usr/lib/systemd/tests/unit-tests/`.
- **Integration role:** Main fan-out harness for compiled systemd unit tests.
- **Risks:** Flaky logs under fast shutdown; behavior differs in QEMU/container modes; parallel output races mitigated via lock.
- **Study notes:** Exit codes `77/127` are normalized to “skipped”.

## `sources/base-system/systemd/test/units/TEST-03-JOBS.sh`
- **Purpose:** Broad transactional/job-engine regression suite: merge modes, `--show-transaction`, restart propagation, irreversible jobs, wait semantics, cycles, PropagatesStopTo, restart modes/direct restart logic.
- **Important symbols/config:** transient units under `/run/systemd/system`; `InvocationID` comparisons; varlink `Describe` + `TransactionsWithOrderingCycle`; temp files for counters/flags.
- **Dependencies:** `util.sh` assertions, `systemctl`, `systemd-run`, `varlinkctl`, `jq`, `journalctl`.
- **Integration role:** High-coverage check of PID1 job queueing/state transition semantics.
- **Risks:** Timing-heavy (`timeout` loops), sensitive to scheduler speed; many assertions depend on exact unit behavior.
- **Study notes:** Includes explicit issue coverage (#26872, #26839 and others).

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.LogFilterPatterns.sh`
- **Purpose:** Validates `LogFilterPatterns=` include/deny regex behavior, precedence, escaping, and delegated cgroup logging.
- **Important symbols/config:** runtime drop-ins in `/run/systemd/system/*.service.d`; `NEEDS_RELOAD`; temporary log-level downgrade to `info`.
- **Dependencies:** `util.sh`, `journalctl -I`, `systemctl`.
- **Integration role:** Exercises journald filtering path from unit properties to query results.
- **Risks:** Depends on cgroup xattr support; invocation filtering unstable at debug log level (explicitly worked around).
- **Study notes:** Good map of filter precedence and escaping edge cases.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.SYSTEMD_JOURNAL_COMPRESS.sh`
- **Purpose:** Tests journald and journal-remote compression selection via `SYSTEMD_JOURNAL_COMPRESS`.
- **Important symbols/config:** drop-ins for `systemd-journald.service`; `Compress=yes` in journald config; loop over `NONE/XZ/LZ4/ZSTD`.
- **Dependencies:** `systemctl`, `journalctl --verify`, `systemd-cat`, `systemd-journal-remote`.
- **Integration role:** Confirms compression config propagates to local and remote journal writers.
- **Risks:** Repeated journald restart/rotation; optional remote binary branch.
- **Study notes:** Verifies both metadata (`compress=`) and payload readability.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.bsod.sh`
- **Purpose:** Tests `systemd-bsod` rendering behavior against emergency logs and service mode.
- **Important symbols/config:** VM-only gate, tmpfs over `/var/log/journal`, VCS dump checks, temporary override of `ConditionVirtualization=`.
- **Dependencies:** `setterm`, `journalctl`, `systemd-cat`, `systemd-run --user --machine`.
- **Integration role:** Validates operator-facing crash screen pipeline from journal to console.
- **Risks:** Highly environment-dependent (console device behavior, virtualization, timing).
- **Study notes:** Cleanup path preserves prior journal state carefully (`rotate/relinquish/sync/flush` dance).

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.cat.sh`
- **Purpose:** Tests namespaced journald socket activation and `systemd-cat` injection into namespace.
- **Important symbols/config:** `systemd-journald@cat-test.socket`; namespace queries with `journalctl --namespace`.
- **Dependencies:** `systemctl`, `systemd-cat`, `journalctl`.
- **Integration role:** Lightweight namespace-path correctness check for journald instance templates.
- **Risks:** Startup timing (wait loop on service active).
- **Study notes:** Verifies both stream metadata and payload env key.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.corrupted-journals.sh`
- **Purpose:** Fuzz-regression robustness test against many corrupted journal files.
- **Important symbols/config:** extracted corpora from testdata; sequential and aggregate read/verify/export operations with timeouts.
- **Dependencies:** `unzstd`, `tar`, `journalctl`, optionally `systemd-journal-remote`.
- **Integration role:** Hardening against hangs/crashes/parsing failures on broken input.
- **Risks:** Heavy runtime; QEMU path skips slow per-file phase.
- **Study notes:** Exit-code policy cares mainly about timeout/signal failures (>=124).

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.fss.sh`
- **Purpose:** Tests Forward Secure Sealing setup and verification behavior.
- **Important symbols/config:** `journalctl --setup-keys --interval=2`; `FSS_VKEY`; remote sealing check.
- **Dependencies:** build must include `+GCRYPT`; `journalctl`, `systemd-journal-remote`.
- **Integration role:** Coverage of cryptographic sealing pipeline and key handling.
- **Risks:** Known FIXME (`#27532`) weakens strictness by tolerating verify failures.
- **Study notes:** Includes negative-key verification cases and cleanup back to non-FSS journals.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.invocation.sh`
- **Purpose:** Validates invocation listing/indexing (`--list-invocation`) and retrieval (`--invocation=`) consistency.
- **Important symbols/config:** generated transient unit names, multiple output snapshots in temp dir, reverse and range comparisons.
- **Dependencies:** `util.sh`, `systemd-run`, `journalctl`, `diff`, `tac`.
- **Integration role:** Ensures invocation metadata indexing survives common filters/naming styles.
- **Risks:** Sensitive to log-level behavior; script forces PID1 log level to `info`.
- **Study notes:** Strong cross-product checks: short/glob/full unit selectors plus numeric and ID invocation selectors.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.journal-append.sh`
- **Purpose:** Stress test appending to journals after intentional single-bit corruptions at many offsets.
- **Important symbols/config:** manual test binary `test-journal-append`; sequential/random corruption modes.
- **Dependencies:** test binary in `/usr/lib/systemd/tests/unit-tests/manual/`, `systemd-detect-virt`, `nproc`.
- **Integration role:** Exercises journald append-path resilience under damaged files.
- **Risks:** Very slow in non-accelerated envs; branches reduce workload on plain QEMU.
- **Study notes:** Offset-sweep strategy grows by block size tiers.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.journal-corrupt.sh`
- **Purpose:** Repeated rotation/sync sanity check to ensure no “corrupted” journal warnings under user/system journal activity.
- **Important symbols/config:** lingered `testuser`, alternating rotation patterns, header path checks.
- **Dependencies:** `loginctl`, `systemd-run --user -M`, `journalctl`.
- **Integration role:** Regression guard for rotation correctness with active user journals.
- **Risks:** Depends on user manager availability and linger behavior.
- **Study notes:** Two passes: with and without active user instance.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.journal-gatewayd.sh`
- **Purpose:** Comprehensive API and transport test for `systemd-journal-gatewayd` over HTTP/HTTPS, formats, ranges, follow, error paths.
- **Important symbols/config:** random test tag/message, cursor/time range headers, socket-activated and manual TLS modes.
- **Dependencies:** `curl`, `jq`, `awk`, `openssl`, `systemd-journal-remote`, `systemctl`.
- **Integration role:** End-to-end validation of gateway read APIs and interoperability with remote importer.
- **Risks:** Large surface and timing/network sensitivity; potential huge debug log dump on failure.
- **Study notes:** Includes hostile-input checks (`/upload`) and missing-resource handling.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.journal-remote.sh`
- **Purpose:** End-to-end transfer tests for journal upload/remote with TLS, mTLS PKI, invalid cert rejection, compression, and custom headers.
- **Important symbols/config:** generated cert/key material in `/run/systemd/*`; runtime drop-ins for `journal-remote.conf` and `journal-upload.conf`.
- **Dependencies:** `openssl`, `systemd-journal-remote`, `systemd-journal-upload`, `journalctl`, `systemd-analyze cat-config`.
- **Integration role:** Validates remote ingestion security and transport configuration matrix.
- **Risks:** Certificate/permission complexity; timing waits for remote service activation and ingestion.
- **Study notes:** Good reference for minimal TLS and full CA-based setup patterns.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.journal.sh`
- **Purpose:** Large journald/journalctl feature and regression suite: rotation/flush/varlink, output/matching semantics, follow behavior, stream reliability across restart/crash, cursor correctness, no-RTC fixtures.
- **Important symbols/config:** helper `write_and_match`, many transient IDs/units/files, varlink calls to `io.systemd.Journal.*`.
- **Dependencies:** `journalctl`, `systemd-cat`, `systemd-run`, `varlinkctl`, `jq`, `unzstd`.
- **Integration role:** Core coverage for user-visible journalctl behavior and manager-journald interaction.
- **Risks:** Very broad; includes historically flaky restart/follow cases; environment/tooling dependent branches.
- **Study notes:** Script is a living regression index (issues linked inline).

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.journalctl-varlink.sh`
- **Purpose:** Tests `io.systemd.JournalAccess.GetEntries` varlink API: basics, limits, filters, validation errors.
- **Important symbols/config:** retry wrapper `varlinkctl_get_entries` for `NoEntries` flakiness; priority/unit/limit query cases.
- **Dependencies:** `varlinkctl`, `jq`, `systemd-run`, `journalctl`.
- **Integration role:** API-level parity/sanity check against journal querying semantics.
- **Risks:** Timing races on fresh entries mitigated by retries and `journalctl --sync`.
- **Study notes:** Explicit negative tests for invalid parameter bounds.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.reload.sh`
- **Purpose:** Validates journald behavior across `reload` with storage mode transitions (`persistent`/`volatile`), flush/relinquish semantics, and size/file-limit enforcement.
- **Important symbols/config:** drop-in `/run/systemd/journald.conf.d/reload.conf`; per-message service markers; helper `verify_journals`.
- **Dependencies:** `util.sh`, `systemd-run`, `journalctl`, `du`, `find`.
- **Integration role:** Ensures reload applies config without corrupting storage-placement guarantees.
- **Risks:** Size checks can vary by filesystem behavior/compression; multiple mode transitions increase state complexity.
- **Study notes:** Distinguishes expected location by querying both `/run/log/journal` and `/var/log/journal`.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.sh`
- **Purpose:** Wrapper that runs journal subtests through shared harness and marks success.
- **Important symbols/config:** `run_subtests` from `test-control.sh`; `/testok`.
- **Dependencies:** `test-control.sh`.
- **Integration role:** Entry point for TEST-04 suite orchestration.
- **Risks:** Inherits failures from any subtest; minimal logic itself.
- **Study notes:** Typical pattern for many numbered suite roots.

## `sources/base-system/systemd/test/units/TEST-04-JOURNAL.stopped-socket-activation.sh`
- **Purpose:** Verifies journald can be socket-activated after explicit stop.
- **Important symbols/config:** stop `systemd-journald.service`; trigger via `systemd-cat date`; wait on `SubState=running`.
- **Dependencies:** `systemctl`, `systemd-cat`, `timeout`.
- **Integration role:** Regression guard for journald socket activation path.
- **Risks:** Timing-sensitive wait loop.
- **Study notes:** Minimal but high-signal for activation chain.

## `sources/base-system/systemd/test/units/TEST-05-RLIMITS.effective-limit.sh`
- **Purpose:** Tests effective cgroup-derived limits (`EffectiveMemoryMax/High`, `EffectiveTasksMax`) across slice hierarchy and runtime property changes.
- **Important symbols/config:** custom slice tree (`test05alpha*`), transient `probe.service`, `assert_le` checks.
- **Dependencies:** `util.sh`, `systemctl`, `systemd-run`.
- **Integration role:** Validates limit inheritance/min-selection semantics.
- **Risks:** Constrained containers may clamp values; script uses inequality to tolerate this.
- **Study notes:** Good example of hierarchical override behavior.

## `sources/base-system/systemd/test/units/TEST-05-RLIMITS.rlimit.sh`
- **Purpose:** Verifies manager default RLIMIT propagation (`DefaultLimitNOFILE`) to units and transient processes.
- **Important symbols/config:** `/run/systemd/system.conf.d/rlimits.conf`; checks both manager properties and `ulimit` inside `systemd-run`.
- **Dependencies:** `systemctl`, `systemd-run`, shell `ulimit`.
- **Integration role:** Ensures config-to-runtime limit plumbing is correct.
- **Risks:** Persists config until test environment cleanup elsewhere.
- **Study notes:** Soft/hard split is tested explicitly.

## `sources/base-system/systemd/test/units/TEST-05-RLIMITS.sh`
- **Purpose:** Wrapper for RLIMIT subtests.
- **Important symbols/config:** `run_subtests`, `/testok`.
- **Dependencies:** `test-control.sh`.
- **Integration role:** Suite entry point.
- **Risks:** None beyond harness behavior.
- **Study notes:** Standard numbered-test wrapper pattern.

## `sources/base-system/systemd/test/units/TEST-06-SELINUX.sh`
- **Purpose:** SELinux integration checks: mode/context assertions, unit property behavior, and nspawn SELinux context options.
- **Important symbols/config:** distro gate (`centos|fedora|opensuse`), `getenforce=Permissive`, context regex checks, optional AVC scan.
- **Dependencies:** `sestatus`, `getenforce`, `journalctl`, `systemd-run`, `systemd-nspawn`.
- **Integration role:** Security-policy compatibility validation for systemd SELinux features.
- **Risks:** Highly policy/distro specific; skipped on unsupported systems.
- **Study notes:** Reuses existing file context as portable test context.

## `sources/base-system/systemd/test/units/TEST-07-PID1.DeferReactivation.sh`
- **Purpose:** Verifies timer defer-reactivation cadence (minimum interval between activations).
- **Important symbols/config:** skips under sanitizers; log file `/tmp/defer-reactivation.log`; minimum delta `9s`.
- **Dependencies:** `systemctl`, `timeout`, `date`.
- **Integration role:** Regression guard for timer rescheduling behavior.
- **Risks:** Timing flakiness under slow instrumentation; explicitly skipped then.
- **Study notes:** Uses practical tolerance instead of exact 10s equality.

## `sources/base-system/systemd/test/units/TEST-07-PID1.alias-corruption.sh`
- **Purpose:** Stress regression for alias/canonical state corruption across reload/reexec, including pending-job serialization/deserialization and orphan synthesis correctness.
- **Important symbols/config:** dynamic `legit.service` + many `sus-*.service`; orphan checks (`orphaned-r*`), PID tracking arrays, pending-job mode.
- **Dependencies:** `systemctl`, cgroup filesystem reads, journal queries.
- **Integration role:** Deep PID1 state-serialization integrity test.
- **Risks:** Complex, long, timing/order-sensitive; high flake potential if environment is unstable.
- **Study notes:** Also validates preservation of pending STOP jobs onto synthesized orphan units.

## `sources/base-system/systemd/test/units/TEST-07-PID1.alias-rename.sh`
- **Purpose:** Ensures running unit state survives rename where old name becomes alias.
- **Important symbols/config:** `rename.service` -> `the-unit-formerly-known-as-rename.service` symlink swap.
- **Dependencies:** `systemctl`.
- **Integration role:** Checks unit identity mapping during reload/reexec.
- **Risks:** Minimal; depends on stable reload semantics.
- **Study notes:** Verifies both canonical and alias names report same active PID/state.

## `sources/base-system/systemd/test/units/TEST-07-PID1.attach_processes.sh`
- **Purpose:** Regression for `AttachProcessesToUnit` access checks when unit lacks suitable ownership context.
- **Important symbols/config:** transient `attach_and_barf.service` with `Delegate=yes`; `busctl ... AttachProcessesToUnit`.
- **Dependencies:** `run0`, `busctl`, `systemctl`.
- **Integration role:** D-Bus API permission hardening test.
- **Risks:** Requires `testuser`; expects specific “Access denied” path.
- **Study notes:** Focuses on negative authorization behavior, not successful attach.

## `sources/base-system/systemd/test/units/TEST-07-PID1.concurrency.sh`
- **Purpose:** Tests `ConcurrencySoftMax/HardMax` enforcement across slices, job queuing, and nested-slice slot interactions.
- **Important symbols/config:** synthetic slices/services (`concurrency1*`, `sleepforever*@`), timeout-based queue detection.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemctl`.
- **Integration role:** Validates scheduler/admission control for concurrent unit starts.
- **Risks:** Timing-sensitive queue assertions.
- **Study notes:** Demonstrates that nested/sibling slice limits can require multiple freed slots.

## `sources/base-system/systemd/test/units/TEST-07-PID1.delegate-namespaces.sh`
- **Purpose:** Validates `DelegateNamespaces=` behavior for mount/net/pid/uts and user-manager implications.
- **Important symbols/config:** procfs helper mount workaround; multiple targeted testcases; combined-feature scenario with `RootDirectory` and hardening options.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemd-run`, `unsquashfs`, `ip`.
- **Integration role:** Security and namespace delegation contract testing.
- **Risks:** Kernel/container capability differences; helper mount required for some unprivileged paths.
- **Study notes:** Explicitly checks implied `PrivateUsersEx=self` behavior with delegation.

## `sources/base-system/systemd/test/units/TEST-07-PID1.exec-context.sh`
- **Purpose:** Very broad exec-context test suite for sandboxing/resource directives, serialization/deserialization, and many edge cases.
- **Important symbols/config:** probes `ProtectSystem/Home/Proc`, bind path escaping, IO/CPU/Device/socket restrictions, directories, limits, fs restrictions, env quoting, cleanup-on-failure paths.
- **Dependencies:** `util.sh`, `systemd-run`, `systemctl`, `losetup`, `ncat`, `ip`, `findmnt`, kernel feature availability.
- **Integration role:** Core conformance suite for transient unit execution context properties.
- **Risks:** Extremely environment-dependent; many gated branches (`ASAN`, container, kernel features, BPF framework).
- **Study notes:** Useful reference for expected semantics of many `-p` properties in one place.

## `sources/base-system/systemd/test/units/TEST-07-PID1.exec-deserialization.sh`
- **Purpose:** Tests how in-flight `ExecStart=` state is mapped when unit files change during execution and daemon reload.
- **Important symbols/config:** generated oneshot/simple units with altered `ExecStart` ordering/addition/removal.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemctl`, `journalctl`.
- **Integration role:** Protects manager deserialization logic against mis-resume or freeze regressions.
- **Risks:** Timing windows are intentional and sensitive.
- **Study notes:** Includes regression for issue #6533 (simple service must not advance to extra ExecStart).

## `sources/base-system/systemd/test/units/TEST-07-PID1.exec-timestamps.sh`
- **Purpose:** Checks monotonic ordering of notify-service lifecycle timestamps.
- **Important symbols/config:** compares `ExecMainStart`, `ExecMainHandoff`, `ActiveEnter`, `ExecMainExit`.
- **Dependencies:** `systemd-run`, `systemctl`.
- **Integration role:** Timestamp consistency invariant.
- **Risks:** Minimal.
- **Study notes:** Uses failing notify service to ensure full transition path is populated.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-14566.sh`
- **Purpose:** Regression for `KillMode=mixed` + `ExecStopPost` leaving leaked processes.
- **Important symbols/config:** skipped under sanitizers; leaked pid file `/leakedtestpid`; exit `42` on leak.
- **Dependencies:** `systemctl`, `ps`.
- **Integration role:** Process cleanup correctness on stop.
- **Risks:** timing (`sleep`) based.
- **Study notes:** Directly tied to issue #14566.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-16115.sh`
- **Purpose:** Verifies `ExecCondition=` failures/abnormal exits do not increment restart counter.
- **Important symbols/config:** three repro units; assert `NRestarts==0`.
- **Dependencies:** `systemctl`.
- **Integration role:** Restart policy correctness.
- **Risks:** Needs enough wait time for unintended restarts to manifest.
- **Study notes:** Simple and focused on regression #16115.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-1981.sh`
- **Purpose:** Regression for crash in timer state transitions while masking timer after reload.
- **Important symbols/config:** temporary `my.service`/`my.timer` and override drop-in; checks trigger env vars.
- **Dependencies:** `systemctl`, runtime unit creation.
- **Integration role:** Timer/mask reload stability.
- **Risks:** Cleanup required to avoid stale units.
- **Study notes:** Includes `ExecStartPre` checks of timer trigger metadata.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-2467.sh`
- **Purpose:** Ensures socket-triggered failing activation hits trigger rate limiting instead of hot-looping.
- **Important symbols/config:** `issue2467.socket`, `ncat`, expected `Result=trigger-limit-hit`.
- **Dependencies:** `systemctl`, `ncat`, `timeout`.
- **Integration role:** Anti-thrash behavior for socket activation.
- **Risks:** Timings depend on default trigger-limit interval.
- **Study notes:** Waits up to 10s for fail state transition.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-27953.sh`
- **Purpose:** Verifies service does not remain active after main PID exits (`ExitType=main` case).
- **Important symbols/config:** waits until inactive; checks `ExitType`.
- **Dependencies:** `systemctl`, `timeout`.
- **Integration role:** Correct active-state tracking.
- **Risks:** minimal.
- **Study notes:** Direct bug guard for #27953.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-30412.sh`
- **Purpose:** Regression ensuring socket FDs aren’t double-closed on service exec error.
- **Important symbols/config:** invalid executable `/tmp/badbin`; socket/service pair; expect `ExecMainStatus=203`.
- **Dependencies:** `systemctl`, `socat`.
- **Integration role:** FD lifecycle robustness in socket-activation failure path.
- **Risks:** relies on exact status code semantics.
- **Study notes:** Uses abstract UNIX socket listener.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-3166.sh`
- **Purpose:** Confirms restart-failing service eventually lands in `failed` with bounded restarts and `start-limit-hit`.
- **Important symbols/config:** polls `ActiveState`; checks `NRestarts <= 3`.
- **Dependencies:** `systemctl`.
- **Integration role:** Start-limit/failure-state correctness.
- **Risks:** state polling timing.
- **Study notes:** Regression for missed failed-state transition.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-3171.sh`
- **Purpose:** Tests preservation of `SocketGroup` across temporary unit file disappearance and reload.
- **Important symbols/config:** generated `issue-3171.socket` with `SocketGroup=adm`, `Accept=yes`; rename-away/restore cycle.
- **Dependencies:** `systemd-sysusers`, `systemctl`, `ncat`, `stat`.
- **Integration role:** Unit state persistence over reloads with transient file absence.
- **Risks:** requires group `adm`.
- **Study notes:** Also checks active socket behavior across transitions.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-31752.sh`
- **Purpose:** Verifies `NeedDaemonReload=` flips to `yes` when drop-ins are created and back to `no` when removed.
- **Important symbols/config:** transient unit + drop-in in `/run/systemd/system`.
- **Dependencies:** `util.sh` (`assert_eq`), `systemctl`.
- **Integration role:** Freshness detection for unit metadata.
- **Risks:** minimal.
- **Study notes:** Focused on drop-in lifecycle, not primary unit edits.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-33672.sh`
- **Purpose:** Regression for false daemon-reload warning on masked unit with drop-ins.
- **Important symbols/config:** mask/unmask sequence; `NeedDaemonReload` asserted `no`.
- **Dependencies:** `util.sh`, `systemctl`.
- **Integration role:** Status/UI correctness for masked units.
- **Risks:** minimal.
- **Study notes:** Tests both unmasked and masked states after reload.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-34104.sh`
- **Purpose:** Tests `GetUnitByPID` correctness and robustness across many PID queries.
- **Important symbols/config:** transient `test-sleep.service`; expected D-Bus object path; loop over PID range.
- **Dependencies:** `util.sh`, `systemd-run`, `busctl`, `systemctl`.
- **Integration role:** D-Bus manager PID lookup behavior.
- **Risks:** PID-range loop mostly probes stability/no-crash rather than deterministic output.
- **Study notes:** Regression for issue #34104.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-35882.sh`
- **Purpose:** Negative API test for invalid arguments to `AddDependencyUnitFiles`.
- **Important symbols/config:** one failing `busctl call` expected.
- **Dependencies:** `util.sh`, `busctl`.
- **Integration role:** D-Bus input validation coverage.
- **Risks:** minimal.
- **Study notes:** Pure parameter-validation regression.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-38320.sh`
- **Purpose:** Verifies `systemd-analyze fdstore` handling for socket unit across restart/reload.
- **Important symbols/config:** random unit name; checks command fails in expected scenarios.
- **Dependencies:** `util.sh`, `systemctl`, `systemd-analyze`.
- **Integration role:** fdstore diagnostic path correctness.
- **Risks:** minimal.
- **Study notes:** Ensures no accidental success when state isn’t suitable.

## `sources/base-system/systemd/test/units/TEST-07-PID1.issue-40916.sh`
- **Purpose:** Limits test for excessive `LogExtraFields=` entries in unit files and transient properties.
- **Important symbols/config:** 2000 static fields; expects field 1000 present, 1500 absent; dynamic run with 1..2000 failing.
- **Dependencies:** `util.sh`, `systemctl`, `systemd-run`.
- **Integration role:** Bounds enforcement for structured extra fields.
- **Risks:** relies on current cap behavior.
- **Study notes:** Covers both file-based and runtime-set properties.

## `sources/base-system/systemd/test/units/TEST-07-PID1.main-PID-change.sh`
- **Purpose:** Comprehensive main-PID ownership/validation test, including `systemd-notify MAINPID=`, privilege boundaries, PIDFile handling, scope units.
- **Important symbols/config:** internal/external PIDs, unprivileged `--uid` notify, multiple generated scripts/services.
- **Dependencies:** `util.sh`, `systemd-run`, `systemctl`, `systemd-notify`, `runas`.
- **Integration role:** Critical correctness for service tracking and security checks around main PID updates.
- **Risks:** many long-lived `sleep` processes; cleanup expectations important.
- **Study notes:** Includes negative symlinked PIDFile attack case with timeout-based failure expectation.

## `sources/base-system/systemd/test/units/TEST-07-PID1.mask.sh`
- **Purpose:** Verifies masked-unit stop semantics: `ExecStop=` (including drop-ins) must not execute when stopped via mask/stop on masked unit.
- **Important symbols/config:** marker files `/tmp/should-not-exist-by-*`; transitions across `mask`, `mask --now`, `unmask`.
- **Dependencies:** `systemctl`.
- **Integration role:** Ensures masking is enforced even with existing runtime state and drop-ins.
- **Risks:** file cleanup needed to avoid false positives.
- **Study notes:** Explicitly covers already-masked and active cases.

## `sources/base-system/systemd/test/units/TEST-07-PID1.mount-invalid-chars.sh`
- **Purpose:** Ensures invalid UTF-8/non-characters in mount metadata do not break D-Bus/systemctl behavior and are rejected as bad units where appropriate.
- **Important symbols/config:** bind-over `/proc/1/mountinfo` hack; invalid `\ufffe` strings in mountinfo/fstab/unit files.
- **Dependencies:** `systemctl`, `mount`, `stat`.
- **Integration role:** Encoding robustness for mount unit generation/parsing.
- **Risks:** invasive mountinfo manipulation; careful cleanup essential.
- **Study notes:** Distinguishes tolerant handling of kernel-reported data vs strict unit parsing.

## `sources/base-system/systemd/test/units/TEST-07-PID1.mqueue-ownership.sh`
- **Purpose:** Verifies `SocketUser/SocketGroup/SocketMode` are applied to POSIX message queue socket activation endpoints.
- **Important symbols/config:** `ListenMessageQueue`, `RemoveOnStop=true`, stat check on `/dev/mqueue`.
- **Dependencies:** `systemctl`, `stat`, `dev-mqueue.mount`.
- **Integration role:** Socket unit ownership attributes validation for mqueue.
- **Risks:** assumes selected user/group exist (`nobody`, `adm`).
- **Study notes:** Uses synthetic queue/service pair with oneshot dummy service.

## `sources/base-system/systemd/test/units/TEST-07-PID1.nft.sh`
- **Purpose:** Tests `NFTSet=` integration for service/scope/socket/slice with dynamic user UID/GID mappings.
- **Important symbols/config:** nft table/set creation (`cgroupsv2`, skuid, skgid); `NFTSet=` assignments.
- **Dependencies:** `nft`, `systemd-run`, `userdbctl`, `jq`, `systemctl`.
- **Integration role:** Validates firewall set population hooks from unit lifecycle.
- **Risks:** requires nftables availability and compatible kernel/userspace.
- **Study notes:** Covers both dynamic transient units and persistent unit files.

## `sources/base-system/systemd/test/units/TEST-07-PID1.poll-limit.sh`
- **Purpose:** Tests socket `PollLimit*` throttling under connection flood.
- **Important symbols/config:** `PollLimitIntervalSec=10s`, `PollLimitBurst=3`, `NAccepted` bound computed from elapsed time.
- **Dependencies:** `systemctl`, `logger`, `date`.
- **Integration role:** Guard against unbounded accept storms.
- **Risks:** approximate timing math can vary with scheduling jitter.
- **Study notes:** Uses upper-bound formula rather than fixed exact count.

## `sources/base-system/systemd/test/units/TEST-07-PID1.pr-31351.sh`
- **Purpose:** Ensures ignored `ExecStart=-/nonexistent` still yields active oneshot success with nonzero `ExecMainStatus`.
- **Important symbols/config:** `RemainAfterExit=yes`, negative-prefixed `ExecStart`.
- **Dependencies:** `util.sh`, `systemctl`.
- **Integration role:** Command-prefix semantics regression check.
- **Risks:** minimal.
- **Study notes:** Confirms service result and status code are intentionally decoupled here.

## `sources/base-system/systemd/test/units/TEST-07-PID1.prefix-shell.sh`
- **Purpose:** Tests shell-prefix execution (`|`, `@`) handling in ExecStartPre and service logging for login/normal shell modes.
- **Important symbols/config:** flag file `/tmp/TEST-07-PID1.prefix-shell.flag`; timestamp-based journal query window.
- **Dependencies:** `util.sh`, `systemd-run`, `journalctl`, `systemctl`.
- **Integration role:** Exec command parser/prefix semantics coverage.
- **Risks:** journal timing if service exits very quickly (mitigated by `--since`).
- **Study notes:** Verifies both functional output and expected log traces.

## `sources/base-system/systemd/test/units/TEST-07-PID1.private-bpf.sh`
- **Purpose:** Validates `PrivateBPF=` mount behavior and BPF delegate mount options; optional token acquisition tests.
- **Important symbols/config:** checks `/sys/fs/bpf` mount flags; `BPFDelegate*` property mappings; fallback if kernel lacks private bpffs support.
- **Dependencies:** `systemd-run`, optional manual `test-bpf-token`.
- **Integration role:** Security isolation and delegation semantics for BPF filesystem.
- **Risks:** kernel/build feature variance (`BPF_FRAMEWORK`, libbpf version).
- **Study notes:** Gracefully degrades by skipping deeper assertions when unsupported.

## `sources/base-system/systemd/test/units/TEST-07-PID1.private-network.sh`
- **Purpose:** Minimal regression that `PrivateNetwork=yes` transient unit starts successfully.
- **Important symbols/config:** single `systemd-run -p PrivateNetwork=yes --wait true`.
- **Dependencies:** `systemd-run`.
- **Integration role:** smoke test for namespace setup path.
- **Risks:** minimal.
- **Study notes:** Specifically references issue #29526.

## `sources/base-system/systemd/test/units/TEST-07-PID1.private-pids.sh`
- **Purpose:** Tests `PrivatePIDs=yes` behavior (namespace PID view, proc mount options, service main PID tracking), analyzer diagnostics, combined-feature compatibility, and unprivileged-user cases.
- **Important symbols/config:** helper proc mount workaround; testcases via `run_testcases`; checks for masked `/proc/scsi` failure path.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemd-run`, `systemd-analyze`, `unsquashfs`.
- **Integration role:** Namespace isolation and manager accounting correctness.
- **Risks:** kernel/userns policy dependent (AppArmor restrict flag, per-user manager support).
- **Study notes:** Demonstrates expected hard-fail when unprivileged remount of `/proc` is impossible.

## `sources/base-system/systemd/test/units/TEST-07-PID1.private-users.sh`
- **Purpose:** Verifies mapping semantics for `PrivateUsers` / `PrivateUsersEx` modes (`yes`, `self`, `identity`, `full`) including `setgroups`.
- **Important symbols/config:** checks `/proc/self/{uid_map,gid_map,setgroups}` expected strings.
- **Dependencies:** `systemd-run`.
- **Integration role:** User namespace mode contract coverage.
- **Risks:** depends on kernel userns support/config.
- **Study notes:** Quick canonical mapping assertions.

## `sources/base-system/systemd/test/units/TEST-07-PID1.protect-control-groups.sh`
- **Purpose:** Tests `ProtectControlGroupsEx` modes (`no/yes/private/strict`), cgroup namespace expectations, mount flags, `MemoryPressureWatch`, delegate subgroup behavior.
- **Important symbols/config:** compares root cgroup namespace, verifies cgroup path and `/sys/fs/cgroup` mount properties.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemd-run`, `findmnt`, `systemctl`.
- **Integration role:** Security and delegation semantics for cgroup visibility/mutability.
- **Risks:** PSI/cgroup delegation feature-dependent; some checks gated.
- **Study notes:** Includes subtle no-inner-processes checks with `DelegateSubgroup`.

## `sources/base-system/systemd/test/units/TEST-07-PID1.protect-hostname.sh`
- **Purpose:** Validates `ProtectHostname` and `ProtectHostnameEx` semantics for `yes/private`, optional custom hostname, specifiers, and invalid values.
- **Important symbols/config:** compares host hostname before/after tests; transient template services using `%i`.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemd-run`, `hostname`, `hostnamectl`, `systemctl`.
- **Integration role:** Namespace/protection correctness for hostname handling.
- **Risks:** relies on system hostnamed behavior and permissions.
- **Study notes:** Distinguishes D-Bus `hostnamectl` behavior from direct `sethostname(2)` inside unit namespace.

## `sources/base-system/systemd/test/units/TEST-07-PID1.quota.sh`
- **Purpose:** Tests project-quota application for `StateDirectoryQuota=` and enforcement on file creation.
- **Important symbols/config:** temporary service writing into quota directory; reads `lsattr -p` project ID and `repquota`.
- **Dependencies:** `tune2fs`, `mount`, `repquota`, `systemctl`, `fallocate`.
- **Integration role:** Validates directory quota wiring for dynamic/private runtime environments.
- **Risks:** Highly environment-specific disk assumptions (`498M` device detection); may no-op if quota unsupported.
- **Study notes:** Includes positive (limits set) and negative (oversized allocation fails) checks.

## `sources/base-system/systemd/test/units/TEST-07-PID1.reload-count.sh`
- **Purpose:** Validates `ReloadCount` metric across D-Bus, varlink, and `systemd-report`, including increment-on-reload and reset-on-reexec semantics.
- **Important symbols/config:** helper readers `read_count_*`; waits for new PID1 socket after reexec via `busctl --watch-bind=yes`.
- **Dependencies:** `busctl`, `varlinkctl`, `jq`, `systemd-report`, `systemctl`.
- **Integration role:** Cross-interface observability consistency test.
- **Risks:** metric source/socket must exist; script guards this explicitly.
- **Study notes:** Good example of multi-transport metric cross-checking.

## `sources/base-system/systemd/test/units/TEST-07-PID1.sh`
- **Purpose:** Wrapper entry for PID1 suite; asserts precondition mount for issue #2730 and runs all subtests.
- **Important symbols/config:** `mountpoint /issue2730`; `run_subtests`; exit request `systemctl --no-block exit 123`.
- **Dependencies:** `test-control.sh`, `systemctl`.
- **Integration role:** Top-level orchestrator for extensive PID1 functional regressions.
- **Risks:** Final manager exit is intentional and test-harness dependent.
- **Study notes:** `/testok` is touched before exit trigger.

## `sources/base-system/systemd/test/units/TEST-07-PID1.socket-defer.sh`
- **Purpose:** Exercises `DeferTrigger=` and `DeferTriggerMaxSec=` behavior for socket units under conflicting service jobs.
- **Important symbols/config:** dynamic unit set with conflict services, deferred substate checks, UNIX socket trigger via `socat`.
- **Dependencies:** `util.sh`, `systemctl`, `socat`, `timeout`.
- **Integration role:** Validates deferred trigger queueing/activation/failure semantics.
- **Risks:** Heavily timing/state-transition sensitive.
- **Study notes:** Tests persistence of deferred state across `daemon-reload`.

## `sources/base-system/systemd/test/units/TEST-07-PID1.socket-max-connection.sh`
- **Purpose:** Verifies `MaxConnectionsPerSource=` enforcement for `Accept=yes` socket units.
- **Important symbols/config:** per-source limit set to 2; tests same UID vs different UID connections.
- **Dependencies:** `util.sh`, `systemctl`, `socat`, `setpriv`.
- **Integration role:** Socket DoS/throttling correctness by source identity.
- **Risks:** Requires `setpriv` and UID switching support.
- **Study notes:** Uses output marker (`waldo`) to confirm accepted connections.

## `sources/base-system/systemd/test/units/TEST-07-PID1.socket-on-failure.sh`
- **Purpose:** Confirms `OnFailure=` triggers when socket unit fails to listen.
- **Important symbols/config:** immutable directory and pre-existing dir to force listen failure; `OnFailure` cleanup service.
- **Dependencies:** `util.sh`, `systemctl`, `chattr`.
- **Integration role:** Failure hook behavior for socket units.
- **Risks:** Filesystem support for immutable bit required.
- **Study notes:** Validates both failed state and downstream action side effects.

## `sources/base-system/systemd/test/units/TEST-07-PID1.socket-pass-fds.sh`
- **Purpose:** Smoke test for `PassFileDescriptorsToExec=` option via preconfigured socket units.
- **Important symbols/config:** starts/stops `pass-fds-to-exec-{no,yes}.socket`.
- **Dependencies:** `systemctl`.
- **Integration role:** Basic coverage of fd passing option path.
- **Risks:** Assumes corresponding unit files exist in test fixture set.
- **Study notes:** Minimal harness-level check, not deep behavioral diff.

## `sources/base-system/systemd/test/units/TEST-07-PID1.start-limit.sh`
- **Purpose:** Regression around start-limit accounting with long `ExecStopPost` in `systemd-resolved`.
- **Important symbols/config:** drop-in sets `StartLimit*` and `ExecStopPost=sleep 10`; repeated stop/start loop with `resolvectl` liveness check.
- **Dependencies:** `systemctl`, `resolvectl`, `journalctl`.
- **Integration role:** Ensures stop-post path doesn’t break start-limit behavior or service availability.
- **Risks:** Mutates core service config during test; cleanup trap crucial.
- **Study notes:** Tied to issue #39247.

## `sources/base-system/systemd/test/units/TEST-07-PID1.startv.sh`
- **Purpose:** Checks verbose output mode (`-v`) of `systemd-run` with normal and notify services.
- **Important symbols/config:** greps for expected emitted lines.
- **Dependencies:** `systemd-run`, `grep`, `systemd-notify`.
- **Integration role:** CLI UX/output regression check.
- **Risks:** minimal.
- **Study notes:** Distinguishes early and post-ready output in notify case.

## `sources/base-system/systemd/test/units/TEST-07-PID1.subgroup-kill.sh`
- **Purpose:** Validates `systemctl kill --kill-subgroup=` parsing and behavior in user-manager hierarchy.
- **Important symbols/config:** `loginctl enable-linger testuser`; several subgroup path forms, expected failures with `--kill-whom=cgroup-fail`.
- **Dependencies:** `test-control.sh`, `util.sh`, `run0`, `systemctl`, `loginctl`.
- **Integration role:** cgroup subgroup targeting correctness and safety.
- **Risks:** user manager/linger availability required.
- **Study notes:** Includes real termination wait for user unit deactivation.

## `sources/base-system/systemd/test/units/TEST-07-PID1.thp-disable.sh`
- **Purpose:** Tests `MemoryTHP=` policy application via manual helper binary.
- **Important symbols/config:** cases `no-disable`, `disable`, `madvise`; special handling for helper exit `77`.
- **Dependencies:** `systemd-run`, `/usr/lib/systemd/tests/unit-tests/manual/test-thp`.
- **Integration role:** Memory THP policy wiring verification.
- **Risks:** kernel-version dependent behavior.
- **Study notes:** Gracefully skips when feature unsupported.

## `sources/base-system/systemd/test/units/TEST-07-PID1.transient-unit-container.sh`
- **Purpose:** End-to-end test of launching inner systemd PID1 in transient unit with tmpfs root, bind mounts, and host file write through shared mount.
- **Important symbols/config:** dynamic container root/out dirs, helper proc mount workaround, generated internal service auto-exits inner PID1.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemd-run`, mount tools, `uuidgen`.
- **Integration role:** Validates transient “container-like” orchestration using systemd service properties.
- **Risks:** Complex mount lifecycle and cleanup ordering; relies on workaround for proc mount behavior.
- **Study notes:** Demonstrates combined use of delegation, namespaces, bind paths, and `RootDirectory`.

## `sources/base-system/systemd/test/units/TEST-07-PID1.transient.sh`
- **Purpose:** Regression that stopping a transient unit after daemon-reload does not emit unexpected notice-level log noise.
- **Important symbols/config:** timestamp window via `TS`, transient `hogehoge.service`.
- **Dependencies:** `systemd-run`, `systemctl`, `journalctl`.
- **Integration role:** Transient-unit lifecycle/logging correctness.
- **Risks:** log-window timing.
- **Study notes:** Uses notice-level filter to assert silence.

## `sources/base-system/systemd/test/units/TEST-07-PID1.type-exec-parallel.sh`
- **Purpose:** Parallel stress for `Type=exec` start-failure accounting when processes fail quickly.
- **Important symbols/config:** `seq 25 | xargs -P 0 systemd-run -p Type=exec false`.
- **Dependencies:** `xargs`, `systemd-run`.
- **Integration role:** Concurrency regression guard for startup result classification.
- **Risks:** High parallelism may expose environment load issues, but that is intentional.
- **Study notes:** Specifically targets race from PR #30799 context.

## `sources/base-system/systemd/test/units/TEST-07-PID1.user-namespace-path.sh`
- **Purpose:** Tests namespace reuse via `UserNamespacePath=` and `NetworkNamespacePath=` and delegation interplay.
- **Important symbols/config:** `oldservice/newservice` main PID extraction; `lsns` equality/inequality assertions.
- **Dependencies:** `util.sh`, `systemd-run`, `systemctl`, `lsns`.
- **Integration role:** Correct namespace sharing semantics for transient units.
- **Risks:** namespace feature support required.
- **Study notes:** Covers three cases: user-only reuse, user+net reuse, and delegated fresh net namespace.

## `sources/base-system/systemd/test/units/TEST-07-PID1.working-directory.sh`
- **Purpose:** Verifies `WorkingDirectory=~` resolution for different users and failure cases with `DynamicUser`.
- **Important symbols/config:** expected dirs for root/nobody/testuser; negative cases with `DynamicUser=yes`.
- **Dependencies:** `util.sh`, `systemd-run`.
- **Integration role:** Path expansion semantics and privilege constraints.
- **Risks:** assumes `testuser` home exists.
- **Study notes:** Confirms default fallback `/` for `nobody`.

## `sources/base-system/systemd/test/units/TEST-08-INITRD.sh`
- **Purpose:** Validates initrd-to-real-root continuity artifacts when systemd ran in initrd.
- **Important symbols/config:** skips in container; checks `InitRDTimestampMonotonic != 0`; verifies `/run/initrd-mount-target` and `/run/initramfs/shutdown`.
- **Dependencies:** `systemctl`, `mountpoint`.
- **Integration role:** Boot pipeline correctness across switch-root.
- **Risks:** distro/initramfs implementation dependent; may skip.
- **Study notes:** Pairs with another “half” of test that sets up initrd-side artifacts.

## `sources/base-system/systemd/test/units/TEST-09-REBOOT.journal.sh`
- **Purpose:** Multi-boot journal consistency checks: boot ordering/index resolution, timestamp correctness, and sequence-number monotonicity at final reboot count.
- **Important symbols/config:** helper functions for first/last entry IDs/timestamps; flush/sync/rotate preconditioning; optional `verify_seqnum`.
- **Dependencies:** `util.sh`, `journalctl`, `jq`.
- **Integration role:** Cross-reboot journal integrity validation.
- **Risks:** depends on multi-boot harness state vars (`REBOOT_COUNT`, `NUM_REBOOT`).
- **Study notes:** Explicit mitigation for rotation/truncation race issues before evaluation.

## `sources/base-system/systemd/test/units/TEST-09-REBOOT.sh`
- **Purpose:** Reboot-loop harness controlling multi-boot test count and running subtests each boot.
- **Important symbols/config:** `NUM_REBOOT=4`; `REBOOT_COUNT`; `systemctl_final reboot`; final `/testok`.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemd-cat`, `systemctl`.
- **Integration role:** Driver for reboot-dependent assertions (including journal suite).
- **Risks:** Harness correctness critical; uses infinite sleep awaiting reboot kill.
- **Study notes:** Guards both under-run and over-run reboot counts.

## `sources/base-system/systemd/test/units/TEST-10-MOUNT.sh`
- **Purpose:** Tests mount unit dependency derivation updates under changing mount sources/options and with/without explicit `.mount` file.
- **Important symbols/config:** loopback image setup, checks `After=` membership (`local-fs-pre`, `remote-fs-pre`, device targets), mount event/rate-limit timing comments.
- **Dependencies:** `test-control.sh`, `util.sh`, `sfdisk`, `losetup`, `udevadm`, `mkfs.ext4`, `systemctl`.
- **Integration role:** Validates dynamic mount event to unit dependency reconciliation.
- **Risks:** non-container only; heavy device setup and timing sensitivity.
- **Study notes:** Covers issue patterns #19983/#23552 and user-space options (`_netdev`) update races.

## `sources/base-system/systemd/test/units/TEST-13-NSPAWN.importctl.sh`
- **Purpose:** Broad `importctl` functionality test for confext class: import/export raw/tar/fs, pull, varlink API, cmdline-triggered pull, zstd format.
- **Important symbols/config:** tmpfs over `/var/lib/confexts`, temporary `/proc/cmdline` bind trick, random payload artifacts.
- **Dependencies:** `util.sh`, `importctl`, `varlinkctl`, `systemctl`, compression tools, mount/umount.
- **Integration role:** End-to-end validation of image transfer/import plumbing and interfaces (CLI + varlink + generator-style flow).
- **Risks:** Invasive `/proc/cmdline` bind and mount changes; cleanup is essential.
- **Study notes:** Includes basic generic `io.systemd.service.*` varlink method coverage on import service.

