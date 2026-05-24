# Research: sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload_child.sh

Source group: `group-008949-287e650a9905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [delegated-cgroup-filtering.service](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated-cgroup-filtering.service)
- **Purpose:** Defines a oneshot test service that runs a payload for delegated-cgroup log filtering behavior.
- **Important symbols/configuration:** `Type=oneshot`, `ExecStart=.../delegated_cgroup_filtering_payload.sh`, `Delegate=yes`, `SyslogLevel=notice`, `LogLevelMax=info`.
- **Dependencies:** Requires the payload script at the fixed testdata path and a systemd/cgroup environment that honors delegation.
- **Integration role:** Service-level wrapper enabling child-cgroup creation/migration inside the unit’s cgroup tree, then producing logs under controlled log-level settings.
- **Risks:** Hard-coded assumptions around service name and cgroup layout; if delegation is unavailable, downstream child cgroup operations will fail.
- **Study notes:** `Delegate=yes` is the key flag to connect this unit with the child script’s `cgroup.procs` write path.

### [delegated_cgroup_filtering_payload.sh](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload.sh)
- **Purpose:** Parent-side payload creating a sub-cgroup, invoking child logic, and emitting parent log lines.
- **Important symbols/configuration:** Creates `.../delegated-cgroup-filtering.service/the_child`; prints `parent_process: ...`; ends with `journalctl --sync`.
- **Dependencies:** Writable cgroup fs path under the unit cgroup, child script availability, `journalctl`.
- **Integration role:** Produces logs from the parent process and orchestrates child migration so journald filtering can distinguish/relate cgroup-originated records.
- **Risks:** Absolute cgroup path is brittle; failure modes if cgroup v2 hierarchy/path differs or permissions are tighter than expected.
- **Study notes:** The inline comment explains a timing guard: explicit `journalctl --sync` prevents races where very short-lived services lose source attribution.

### [delegated_cgroup_filtering_payload_child.sh](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload_child.sh)
- **Purpose:** Child-side payload that moves itself to a delegated child cgroup and emits child log lines.
- **Important symbols/configuration:** `echo $$ > .../the_child/cgroup.procs`; prints `child_process: ...`; calls `journalctl --sync`.
- **Dependencies:** Requires parent-created `the_child` cgroup and permission to write `cgroup.procs`.
- **Integration role:** Generates logs after explicit cgroup migration, enabling tests of journald filtering/attribution with delegated cgroup boundaries.
- **Risks:** If `the_child` doesn’t exist or write fails, migration and intended attribution semantics break.
- **Study notes:** `$$` PID write is the core mechanism tying this script to cgroup-based filtering expectations.

### [forever-print-hola.service](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/forever-print-hola.service)
- **Purpose:** Long-running log generator that prints `Hola` continuously.
- **Important symbols/configuration:** `Type=exec`; `ExecStart=bash -x -c 'while :; do printf "Hola\n" || touch /tmp/i-lose-my-logs; sleep 1; done'`.
- **Dependencies:** `bash`, writable `/tmp`, functioning stdout logging pipeline.
- **Integration role:** Provides a steady stream source for journal behavior under sustained output.
- **Risks:** Infinite loop needs explicit teardown by harness; fallback `touch /tmp/i-lose-my-logs` indicates potential log sink/backpressure failures.
- **Study notes:** `bash -x` adds shell trace noise, likely intentional to increase observable output patterns.

### [logs-filtering-syslog.py](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering-syslog.py)
- **Purpose:** Emits one syslog message from Python, then synchronizes journal.
- **Important symbols/configuration:** `syslog.openlog(ident='logs-filtering', logoption=syslog.LOG_PID)`; `syslog.syslog(syslog.LOG_NOTICE, 'Logging from the service, and ~more~ foo bar')`; `subprocess.check_output(['journalctl', '--sync'], ...)`.
- **Dependencies:** Python3 `syslog` module, `journalctl`.
- **Integration role:** Exercises syslog ingestion path (not plain stdout echo path) for filtering/search assertions.
- **Risks:** `check_output` raises on sync failure; environment-specific syslog transport issues would surface as hard failures.
- **Study notes:** Message payload mirrors other units’ text, enabling cross-path comparisons of filtering behavior.

### [logs-filtering-syslog.service](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering-syslog.service)
- **Purpose:** Runs the Python syslog payload as a oneshot unit.
- **Important symbols/configuration:** `Type=oneshot`, `ExecStart=.../logs-filtering-syslog.py`, `SyslogLevel=notice`, `LogLevelMax=info`.
- **Dependencies:** Python payload path and interpreter availability.
- **Integration role:** Service wrapper for syslog-path log filtering checks with explicit level-related knobs.
- **Risks:** Fixed testdata path dependency; mismatch between unit/service logging knobs and expected assertions could cause subtle test fragility.
- **Study notes:** Pairs naturally with `logs-filtering.service` to compare syslog vs stdout-origin log handling.

### [logs-filtering.service](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering.service)
- **Purpose:** Emits a single stdout message and syncs journal in a oneshot unit.
- **Important symbols/configuration:** `ExecStart=bash -c 'echo "... ~more~ foo bar"; journalctl --sync'`; `SyslogLevel=notice`; `LogLevelMax=info`.
- **Dependencies:** `bash`, `journalctl`.
- **Integration role:** Baseline stdout logging case for filtering behavior and content matching.
- **Risks:** Very timing-sensitive by design; without sync, short-lived service logs may be missed or unattributed.
- **Study notes:** Shares message text with syslog variant, isolating transport/path differences.

### [silent-success.service](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/silent-success.service)
- **Purpose:** Successful service that emits no explicit payload log line.
- **Important symbols/configuration:** `Type=oneshot`, `LogLevelMax=notice`, `ExecStart=journalctl --sync`.
- **Dependencies:** `journalctl`.
- **Integration role:** Negative/control case for “successful but silent” behavior in journal queries.
- **Risks:** Any unexpected framework/system log noise could complicate assertions expecting minimal output.
- **Study notes:** Useful contrast against `verbose-success.service` for presence/absence checks.

### [verbose-success.service](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/verbose-success.service)
- **Purpose:** Successful service that emits a simple `success` log line before sync.
- **Important symbols/configuration:** `Type=oneshot`, `ExecStart=bash -c 'echo success; journalctl --sync'`, `LogLevelMax=info`.
- **Dependencies:** `bash`, `journalctl`.
- **Integration role:** Positive/control case validating expected visible output from a successful oneshot service.
- **Risks:** Same short-lived-service race avoided via sync; if sync fails, test can become flaky.
- **Study notes:** Together with `silent-success.service`, forms a minimal A/B pair for output-sensitive journal assertions.

