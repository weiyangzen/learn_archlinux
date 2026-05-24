# Research: sources/base-system/systemd/test/units/TEST-19-CGROUP.abort-on-cgroup-creation-failure.sh

Source group: `group-009170-3f119ed4a85b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/units/TEST-17-UDEV.verify.sh`
- **Purpose & integration role:** End-to-end regression suite for `udevadm verify`; validates CLI behavior, file/discovery modes, parser diagnostics, style diagnostics, and summary output semantics for udev rules.
- **Key symbols/config & dependencies:** Uses generated fixture files (`sample-*.rules/.exp/.err/.exo/.out`), helper assertions (`assert_0/_1`, `assert_eq` from `util.sh`), `--root`, `--no-summary`, `--no-style`, and many explicit expected error strings.
- **Risks & study notes:** Highly string-sensitive (exact stderr/stdout wording and path formatting); environment-dependent checks for users/groups (`getent`, `userdbctl`, `/etc/login.defs`) can vary across distros.

### `sources/base-system/systemd/test/units/TEST-17-UDEV.watch.sh`
- **Purpose & integration role:** Tests udev inotify watch persistence/consistency across `systemd-udevd` restarts and rule changes (`watch`/`nowatch` options), including fdstore handoff validation.
- **Key symbols/config & dependencies:** `check_validity`, `check`, journald grep patterns, runtime drop-ins for debug logging, runtime rules in `/run/udev/rules.d`, `bootctl -RR`, `udevadm trigger/settle`.
- **Risks & study notes:** Depends on journald invocation semantics and log timing; comment notes instability with `journalctl --invocation` under debug manager logs.

### `sources/base-system/systemd/test/units/TEST-18-FAILUREACTION.sh`
- **Purpose & integration role:** Validates `FailureAction=`/`SuccessAction=` behavior and multi-phase reboot flow marker files (`/firstphase`, `/testok`).
- **Key symbols/config & dependencies:** `systemd-run --wait` with `poweroff`, `reboot`, `exit`, and `FailureActionExitStatus=123`; uses persistent filesystem markers between boots.
- **Risks & study notes:** Requires harness that survives reboot and re-enters test; `sleep infinity` indicates orchestration expects external termination.

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.ExitType-cgroup.sh`
- **Purpose & integration role:** Verifies `ExitType=cgroup` semantics for clean/unclean exits across complex process trees, including parentless cases.
- **Key symbols/config & dependencies:** Creates helper scripts under `/tmp`, uses `Type=notify`, `ExecCondition=`, `systemctl stop`, `systemctl kill --signal 9`; gated by unified cgroup hierarchy via `get_cgroup_hierarchy`.
- **Risks & study notes:** Race-sensitive (uses delayed stop/kill); behavior depends on cgroup v2 and service main-PID lifecycle.

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.IPAddressAllow-Deny.sh`
- **Purpose & integration role:** Validates cgroup-based network egress filtering (`IPAddressAllow=`/`IPAddressDeny=`) for IPv4/IPv6 loopback and veth traffic.
- **Key symbols/config & dependencies:** Creates netns + veth pair, helper wrappers `ping_ok/_fail`, `systemd-run --wait --pipe -p ...`; skips on non-unified hierarchy and containers.
- **Risks & study notes:** Requires network namespace privileges and ping availability; cleanup robustness is important when partial setup fails.

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.abort-on-cgroup-creation-failure.sh`
- **Purpose & integration role:** Ensures service payload is not started when cgroup creation/resource setup fails (`MemoryMax=1` slice).
- **Key symbols/config & dependencies:** Writes runtime unit/slice files, `systemctl daemon-reload`, expects `systemctl start` failure.
- **Risks & study notes:** Explicitly skips openSUSE due to known kernel/OOM/`clone3` pathological behavior; distro/kernel-specific edge case coverage.

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.cleanup-slice.sh`
- **Purpose & integration role:** Tests cleanup of slice/service cgroups when `KillMode=none` leaves process alive, then process exits later.
- **Key symbols/config & dependencies:** Runtime unit files, `systemd-cgls`, polling loops with `timeout`, manual `kill -TERM` of `MainPID`.
- **Risks & study notes:** Timing-sensitive teardown; ensures delayed cgroup removal logic works for both service leaf and slice parent.

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.delegate.sh`
- **Purpose & integration role:** Comprehensive delegation tests: controllers, delegated attributes, unprivileged scope/user delegation, subgroup ownership.
- **Key symbols/config & dependencies:** `run_testcases` framework, `Delegate=`, `DelegateSubgroup=`, `DynamicUser`, `run0`, `useradd/userdel`, direct checks in `/sys/fs/cgroup`.
- **Risks & study notes:** Kernel-feature and permission dependent (`/sys/kernel/cgroup/delegate`, specific attrs); multiple ownership scenarios can be brittle across environments.

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.keyed-properties.sh`
- **Purpose & integration role:** Regression for ordered keyed device properties (IO limits), both D-Bus mutation path and unit-file parse path.
- **Key symbols/config & dependencies:** `systemctl set-property IOReadBandwidthMax=...` repeated entries; `systemctl show -P IOReadBandwidthMax` compared via `diff`.
- **Risks & study notes:** Depends on stable serialization order and byte conversion (`1M -> 1000000`).

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.sh`
- **Purpose & integration role:** Top-level wrapper that dispatches TEST-19 subtests and marks success.
- **Key symbols/config & dependencies:** `test-control.sh` `run_subtests`, creates `/testok`.
- **Risks & study notes:** Reliability depends on subtest naming/discovery conventions from harness.

### `sources/base-system/systemd/test/units/TEST-19-CGROUP.tasks-max-scale.sh`
- **Purpose & integration role:** Regression for `TasksMaxScale` serialization precision bug (40% incorrectly persisted as 4.0%).
- **Key symbols/config & dependencies:** Runtime slice unit, drop-in path `/run/systemd/system.control/.../50-TasksMaxScale.conf`, `systemctl set-property --runtime`, reload round-trip compare.
- **Risks & study notes:** Focuses on persistence and reload invariance, not runtime scheduler behavior.

### `sources/base-system/systemd/test/units/TEST-21-DFUZZER.sh`
- **Purpose & integration role:** D-Bus fuzzing campaign across systemd-related buses with suppression filters to avoid destructive/system-breaking methods.
- **Key symbols/config & dependencies:** Requires `dfuzzer`; optional sanitizer gating; edits `/etc/dfuzzer.conf`; fuzzes system/session/login/service buses; dynamic inclusion of `oom`, `timesync`, `network`.
- **Risks & study notes:** Heavy/slow and stateful; alters service log levels and mounts `/var/lib/machines` tmpfs; high flakiness potential from service availability and capability constraints.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.01.sh`
- **Purpose & integration role:** Basic tmpfiles create/remove semantics and error code checks (`EX_DATAERR`, missing config handling).
- **Key symbols/config & dependencies:** Types `e`, `r`, inline config with `--inline`, checks return codes 65 and 1.
- **Risks & study notes:** Validates user-visible CLI exit behavior as much as filesystem state.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.02.sh`
- **Purpose & integration role:** Coverage for directory-oriented tmpfiles types `d`, `D`, `e`, `C`, `C+`, including copy/merge and specifier expansion `%U`, `%h`.
- **Key symbols/config & dependencies:** Extensive `stat` checks for owner/mode, dry-run vs create/remove, `--root` path-expansion behavior.
- **Risks & study notes:** Assumes specific ownership principals (e.g., `daemon`) exist; expansion semantics and non-recursive re-expansion are key regression points.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.03.sh`
- **Purpose & integration role:** File-writing tmpfiles types `f`, `F`, `w`, `w+` with symlink handling, RO mount handling, and unsafe-path protection.
- **Key symbols/config & dependencies:** Bind-mount RO tests, FIFO/non-regular-file behavior, content overwrite/append checks, `daemon` ownership scenario.
- **Risks & study notes:** Mount operations and symlink safety checks are security-sensitive and environment-dependent.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.04.sh`
- **Purpose & integration role:** Tests FIFO creation type `p` and overwrite behavior with `+`.
- **Key symbols/config & dependencies:** `p` vs `p+` on existing regular file, `stat` mode/ownership checks.
- **Risks & study notes:** Contains commented “Must be fixed” unsafe-path test gap; indicates incomplete coverage area.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.05.sh`
- **Purpose & integration role:** Ownership adjustment semantics for `z` (non-recursive) and `Z` (recursive).
- **Key symbols/config & dependencies:** `stat -c %U:%G` assertions across files/subdirs.
- **Risks & study notes:** Relies on predictable user/group names and permission model in test environment.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.06.sh`
- **Purpose & integration role:** Regression for combined create/remove ordering with `R` plus protected subtree expectations.
- **Key symbols/config & dependencies:** Repeated `test_snippet` with `--create`, `--remove`, and both; verifies survival/removal of specific files.
- **Risks & study notes:** Exercises precedence/order logic in one config pass; subtle behavior if parser/evaluator order changes.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.07.sh`
- **Purpose & integration role:** Regression for prefix-path removal ordering (`r` lines in both orders).
- **Key symbols/config & dependencies:** Two configurations removing directory and contained file in reversed sequence.
- **Risks & study notes:** Targets deterministic removal regardless of declaration order.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.08.sh`
- **Purpose & integration role:** Security regression for unsafe transitions when root directory is under user-owned prefix; validates `--root` exception behavior.
- **Key symbols/config & dependencies:** User-owned `/tmp/user`, root-owned subdir, `systemd-tmpfiles --create --root=...`.
- **Risks & study notes:** Critical path traversal safety test; ensures allowed behavior only when unprivileged path is wholly in prefix.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.09.sh`
- **Purpose & integration role:** Ensures suid/sgid and chown/chmod updates interact correctly over repeated `f` entries.
- **Key symbols/config & dependencies:** Locale forced to `C` for stable `stat` output; staged permission/owner transitions.
- **Risks & study notes:** Good reference for mode-bit preservation vs replacement semantics during metadata updates.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.10.sh`
- **Purpose & integration role:** Validates tmpfiles content parser quoting/escaping/whitespace rules.
- **Key symbols/config & dependencies:** `\x20`, leading/trailing spaces, quoted strings, `cmp` exact byte comparisons.
- **Risks & study notes:** Parser-regression sensitive; useful for verifying no unintentional trimming/unescaping changes.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.11.sh`
- **Purpose & integration role:** Exclusion semantics for cleanup/remove (`x`, `X`) with globbing and interactions with `d`, `r`, `R`, `D`.
- **Key symbols/config & dependencies:** Dry-run then real runs, complex matrix of exclusion + delete directives.
- **Risks & study notes:** Rule precedence is subtle; this file is a compact behavior spec for exclusion handling.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.12.sh`
- **Purpose & integration role:** Comprehensive age-based cleanup tests (`a/m/c/b` + combinations) for files and directories.
- **Key symbols/config & dependencies:** Timestamp manipulation via `touch`, optional btime support probe, invalid argument parsing checks.
- **Risks & study notes:** Time-sensitive/flaky on slow or odd filesystems; btime coverage intentionally conditional.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.13.sh`
- **Purpose & integration role:** Config precedence tests across `/usr/lib/tmpfiles.d` and `/etc/tmpfiles.d`, plus filename order and `w+` accumulation.
- **Key symbols/config & dependencies:** `L+` symlink replacement precedence; multiple files `w-{a,b,c}.conf`.
- **Risks & study notes:** Distinguishes “same basename override” vs “lexicographic ordering across files”.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.14.sh`
- **Purpose & integration role:** Tests `:` modifier for conditional mode/uid/gid application (only on create, not existing inode updates).
- **Key symbols/config & dependencies:** Repeated create on same path with and without `:` modifiers.
- **Risks & study notes:** Captures non-overwrite semantics that can surprise if misread as normal assignment.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.15.sh`
- **Purpose & integration role:** Specifier expansion behavior in `L` symlink lines, especially `%h` and non-recursive re-expansion under `--root`.
- **Key symbols/config & dependencies:** `HOME` overrides, dry-run/create pairs, explicit `readlink` assertions.
- **Risks & study notes:** Similar to `.02` but focused on link target/path expansion correctness.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.16.sh`
- **Purpose & integration role:** ACL entry behavior for conditional execute bit `X` in `a`/`a+` tmpfiles entries.
- **Key symbols/config & dependencies:** `getfacl`, `setfacl`, helper asserts from `util.sh`.
- **Risks & study notes:** ACL tool availability and output format differences can affect portability.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.17.sh`
- **Purpose & integration role:** Confirms C-style escapes in filenames and file content are interpreted correctly.
- **Key symbols/config & dependencies:** Escaped destination path and content, process substitution diff against `printf`.
- **Risks & study notes:** Minimal but parser-critical; newline-in-path edge behavior is intentionally covered.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.18.sh`
- **Purpose & integration role:** Tests `--purge` semantics, including dry-run and combination with `--create`.
- **Key symbols/config & dependencies:** Uses `$`-marked tmpfiles entries (`d$`, `f$`) and regular entry to verify selective purge behavior.
- **Risks & study notes:** Ensures purge targets only tagged entries and remains composable with create passes.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.19.sh`
- **Purpose & integration role:** Dry-run-only coverage for character/block device node creation types `c`/`b` (`+` variants too).
- **Key symbols/config & dependencies:** Avoids actual node creation due to likely `nodev` mount on `/tmp`.
- **Risks & study notes:** Validates parser/planning path but not actual `mknod` execution effects.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.20.sh`
- **Purpose & integration role:** Specifier expansion from `os-release` fields (`%o/%B/%W/%w/%M/%A`) under `--root`.
- **Key symbols/config & dependencies:** Custom `$root/etc/os-release` fixture and append writes to compare full reconstructed content.
- **Risks & study notes:** Strong regression test for image/root-local os-release parsing.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.21.sh`
- **Purpose & integration role:** Tests optional symlink creation `L?` (create only if target exists).
- **Key symbols/config & dependencies:** Rooted tmp tree with present/missing targets; checks symlink presence/absence.
- **Risks & study notes:** Small but important conditional behavior for safer declarative links.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.22.sh`
- **Purpose & integration role:** File capability operations via tmpfiles types `k/K` and additive `+` semantics.
- **Key symbols/config & dependencies:** `getcap`/`getcap -n`, `assert_in/not_in`, rootid support validation.
- **Risks & study notes:** Requires filesystem/support for capabilities; output formatting may differ slightly by libcap version.

### `sources/base-system/systemd/test/units/TEST-22-TMPFILES.sh`
- **Purpose & integration role:** Top-level tmpfiles suite runner; masks container-problematic selinux tmpfiles config before subtests.
- **Key symbols/config & dependencies:** `test-control.sh` `run_subtests`, container detection, `/run/tmpfiles.d/selinux-policy.conf -> /dev/null`.
- **Risks & study notes:** Container-specific workaround avoids false negatives unrelated to tmpfiles core behavior.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.ExecReload.sh`
- **Purpose & integration role:** Validates `ExecReload=` failure semantics: reload may fail without killing service; `-` prefix suppresses failure impact.
- **Key symbols/config & dependencies:** Temporary service file in `/etc/systemd/system`, repeated daemon-reload/start/reload/status/stop flows.
- **Risks & study notes:** Depends on precise service state transitions and reload error propagation rules.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.ExecStopPost.sh`
- **Purpose & integration role:** Ensures `ExecStopPost=` always executes across service `Type=` variants and success/failure modes.
- **Key symbols/config & dependencies:** Extensive `systemd-run` matrix (`simple/exec/forking/oneshot/dbus/notify/idle`), marker files in `/run`, helper temp scripts.
- **Risks & study notes:** Broad integration coverage; potential timing issues around forking/notify/dbus activation paths.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.ExtraFileDescriptors.sh`
- **Purpose & integration role:** Verifies transient unit `ExtraFileDescriptors` passing, name mapping, and persistence across `daemon-reexec`.
- **Key symbols/config & dependencies:** Direct D-Bus `StartTransientUnit` call with typed signature, child verifier script, restart after reexec.
- **Risks & study notes:** Sensitive to D-Bus tuple encoding and FD lifecycle; good reference for ABI-level property wiring.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.JoinsNamespaceOf.sh`
- **Purpose & integration role:** Scenario tests for `JoinsNamespaceOf=` with `PrivateTmp=yes` across simple, inverse, and transitive dependency patterns.
- **Key symbols/config & dependencies:** Starts/stops predefined fixture units `...joins-namespace-of-*`.
- **Risks & study notes:** Relies on external unit fixtures for assertions (this script is orchestration-only).

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.RuntimeDirectory.sh`
- **Purpose & integration role:** Tests runtime directory lifecycle with oneshot `RemainAfterExit`, and `RuntimeDirectoryPreserve=yes` under mount unit restart.
- **Key symbols/config & dependencies:** `systemd-run` and `systemd-mount`, files under `/run/hoge` and mounted tmpfs path.
- **Risks & study notes:** Mixes service and mount semantics; validates selective persistence behavior.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.StandardOutput.sh`
- **Purpose & integration role:** Verifies `StandardOutput=`/`StandardError=` file backends: `file:`, `append:`, `truncate:`.
- **Key symbols/config & dependencies:** Sequential `systemd-run` invocations and exact `cmp` of `/tmp/stdout`/`/tmp/stderr`.
- **Risks & study notes:** Straightforward behavior spec for output redirection modes.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.Upholds.sh`
- **Purpose & integration role:** Complex dependency behavior tests for `OnSuccess=`, `OnFailure=`, `Upholds=`, `StopPropagatedFrom`, and `BindsTo=`.
- **Key symbols/config & dependencies:** Signal traps (`SIGUSR1`, `SIGUSR2`, `SIGRTMIN+1`) as asynchronous success criteria; multiple fixture services.
- **Risks & study notes:** Event-driven and timing-sensitive; requires fixture units to emit expected signals via `ExecStopPost`.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.clean-unit.sh`
- **Purpose & integration role:** Exhaustive `systemctl clean` behavior across service/mount/socket units, with and without `DynamicUser`.
- **Key symbols/config & dependencies:** Tests `--what=` combinations (`configuration/state/cache/logs/runtime/all`) and private-dir symlink model.
- **Risks & study notes:** Very stateful; cleanup trap essential to avoid cross-test contamination of system directories.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.exec-command-ex.sh`
- **Purpose & integration role:** Verifies `Exec*` to `Exec*Ex` conversion and backward-compat handling for no-env-expand `:` prefix.
- **Key symbols/config & dependencies:** Associative array mapping properties, `systemd-run -p ...`, `systemctl show` string matching for flags.
- **Risks & study notes:** Regression target for D-Bus/property translation layer and serialization format.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.oneshot-restart.sh`
- **Purpose & integration role:** Tests restart behavior for oneshot services (`Restart=on-failure`, rate limiting, `RestartForceExitStatus`, `OnSuccess=` interplay).
- **Key symbols/config & dependencies:** Checks `NRestarts`, uses temp file counters, runtime unit files and FIFO synchronization.
- **Risks & study notes:** Timing windows around restart loops and start limits; uses polling with bounded waits.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.openfile.sh`
- **Purpose & integration role:** Validates `OpenFile=` handling for regular files, escaped colons, sockets, and graceful missing-file mode.
- **Key symbols/config & dependencies:** Child verifier script, `DynamicUser=yes`, `OpenFile=...:...:read-only[,graceful]`, server socket fixture.
- **Risks & study notes:** Verifies escaping (`\x3A`) and error code contract (`202` when missing without graceful).

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.percentj-wantedby.sh`
- **Purpose & integration role:** Smoke test ensuring `%j`-related wants wiring works in dependency expansion.
- **Key symbols/config & dependencies:** `systemd-run` with explicit `Wants=`/`After=` to fixture unit; checks marker file.
- **Risks & study notes:** Minimal orchestration; primary logic likely in companion fixture unit.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.runtime-bind-paths.sh`
- **Purpose & integration role:** Tests live `systemctl bind` mount injection into running namespaced units, including inaccessible-path protection and `CanLiveMount` reporting.
- **Key symbols/config & dependencies:** Uses namespaced/non-namespaced fixture services, repeated bind operations, D-Bus property reads via `busctl`.
- **Risks & study notes:** Kernel/version-dependent mount behavior (`mount-beneath` fallback noted); asynchronous unit termination checks.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.sh`
- **Purpose & integration role:** Top-level TEST-23 suite runner with signal-aware subtest execution.
- **Key symbols/config & dependencies:** `run_subtests_with_signals SIGUSR1 SIGUSR2 SIGRTMIN+1`, writes `/testok`.
- **Risks & study notes:** Required because some subtests rely on parent process signal traps.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.start-stop-no-reload.sh`
- **Purpose & integration role:** Regression suite for starting/stopping newly written unit files without explicit reload, cache timestamp handling, and conflict/load-state correctness.
- **Key symbols/config & dependencies:** Dynamic unit writes under `/run/systemd/system`, intentional `sleep 3.1` for mtime granularity, checks `LoadState`, `bad-setting`, conflict propagation.
- **Risks & study notes:** Filesystem timestamp granularity is a known hazard; script directly documents historical bug paths.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.statedir.sh`
- **Purpose & integration role:** User manager behavior for `StateDirectory=` and `ConfigurationDirectory=` including migration-to-symlink scenario and read-only mapped aliases.
- **Key symbols/config & dependencies:** `systemd-run --user`, `user@0.service`, checks under `$HOME/.local/state` and `$HOME/.config`.
- **Risks & study notes:** Depends on user-manager availability and root user session setup (`XDG_RUNTIME_DIR=/run/user/0`).

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.success-failure.sh`
- **Purpose & integration role:** Tests combined `OnSuccess=` and `OnFailure=` behavior across fail-then-recover lifecycle.
- **Key symbols/config & dependencies:** Watches marker files for first/second run, active-state polling for helper units.
- **Risks & study notes:** Requires fixture unit choreography; asynchronous helper activation can be timing-sensitive.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.type-exec.sh`
- **Purpose & integration role:** Compares `Type=simple` vs `Type=exec` failure timing/semantics; includes D-Bus transient `ExecStart` validation regression (`#20933`).
- **Key symbols/config & dependencies:** Broken executable, nonexistent user, signal property checks, explicit `busctl` signatures.
- **Risks & study notes:** Excellent reference for when failures are attributed to manager vs child exec phase.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.utmp.sh`
- **Purpose & integration role:** Validates `UtmpIdentifier`/`UtmpMode=user` with explicit and implicit user selection.
- **Key symbols/config & dependencies:** Temporary user creation, `systemd-run -qP ... whoami`, `util.sh` asserts.
- **Risks & study notes:** Requires writable user database and predictable `whoami` behavior in transient unit context.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.verify-unit-files.sh`
- **Purpose & integration role:** Runs `systemd-analyze verify` over installed unit-file list, with skip rules for masked/missing/special units.
- **Key symbols/config & dependencies:** Generated list `/usr/lib/systemd/tests/testdata/installed-unit-files.txt`, `systemctl is-enabled`, recursive verify flags.
- **Risks & study notes:** Packaging-dependent (NO_BUILD/distro differences); intentionally tolerant of absent units.

### `sources/base-system/systemd/test/units/TEST-23-UNIT-FILE.whoami.sh`
- **Purpose & integration role:** Tests `systemctl whoami` PID-to-unit resolution behavior.
- **Key symbols/config & dependencies:** Checks current process and PID 1 mappings, compares multiline expected output.
- **Risks & study notes:** Simple sanity test for unit attribution plumbing.

### `sources/base-system/systemd/test/units/TEST-24-CRYPTSETUP.sh`
- **Purpose & integration role:** Large integration suite for `crypttab`/`systemd-cryptsetup-generator` paths: keyfiles, empty passphrase behavior, detached headers, key offsets/sizes/slots, nofail, PKCS#11 auto.
- **Key symbols/config & dependencies:** Creates LUKS images via `cryptsetup`, `systemd-cryptenroll`, loop devices/partitions/filesystems, temp mounts for header/key lookup, helper `cryptsetup_start_and_check`.
- **Risks & study notes:** Very environment-heavy and privilege-dependent; includes kernel cmdline bind-mount workaround and conditional PKCS#11 test branch.

### `sources/base-system/systemd/test/units/TEST-25-IMPORT.sh`
- **Purpose & integration role:** Validates `machinectl` import/export/clone/rename/remove for raw images and directory trees/tar streams.
- **Key symbols/config & dependencies:** Uses random raw data, `/var/lib/machines`, gzip/tar pipeline tests including stdin/stdout `-` handling.
- **Risks & study notes:** Disk-space and I/O intensive; mutates machine image store substantially.

### `sources/base-system/systemd/test/units/TEST-26-SYSTEMCTL.sh`
- **Purpose & integration role:** Broad `systemctl` command-surface regression suite (edit/cat/list/is/start-stop enable/preset/mask/revert, properties, clean, markers, env, globals, dry-run reboot-like verbs, varlink path).
- **Key symbols/config & dependencies:** Dynamic service/template creation, preset file injection, many helper checks (`assert_rc`, `assert_eq`), timer timestamp format checks, varlink calls.
- **Risks & study notes:** Extremely stateful and long-running; mixes runtime and persistent config paths; frequent historical-issue regression anchors in comments.

### `sources/base-system/systemd/test/units/TEST-29-PORTABLE.directory.sh`
- **Purpose & integration role:** Portable services with directory roots/extensions: attach/reattach/detach, mixed copy mode, `--force`, cleanup, logging metadata drop-ins, extension policy handling.
- **Key symbols/config & dependencies:** `portablectl`, unsquashfs/mount/overlay setup, checks under `/run/systemd/system.attached`, bus tree verification.
- **Risks & study notes:** Heavy reliance on image fixtures and mount operations; sanitizer profile adjustments (`--profile=trusted`) alter behavior.

### `sources/base-system/systemd/test/units/TEST-29-PORTABLE.image.sh`
- **Purpose & integration role:** Portable services for image-backed roots/extensions with rich reattach/version/vpick/force/no-reload scenarios.
- **Key symbols/config & dependencies:** `portablectl` attach lifecycle, extension image policy checks, sidecar metadata usage, shared-base-image detach safety tests.
- **Risks & study notes:** Many permutations and runtime state assertions; assumes prepared raw/verity artifacts and compatible kernel/systemd features.

### `sources/base-system/systemd/test/units/TEST-29-PORTABLE.sh`
- **Purpose & integration role:** Top-level portable suite setup and smoke checks before subtests.
- **Key symbols/config & dependencies:** Installs extension images (`util.sh` helper), portabled debug override, manager env timeouts, `systemd-dissect` capability checks, then `run_subtests`.
- **Risks & study notes:** Performs `daemon-reexec`; global environment/profile adjustments affect all portable subtests.

### `sources/base-system/systemd/test/units/TEST-29-PORTABLE.user.sh`
- **Purpose & integration role:** User-manager equivalent of portable service tests, including attach lifecycle, force, versioned extensions, vpick, confext, shared-base semantics.
- **Key symbols/config & dependencies:** Requires mountfsd/nsresourced stack, BPF/LSM/kernel/polkit/version gating, `loginctl enable-linger`, helper wrappers running as `testuser`.
- **Risks & study notes:** Highest prerequisite complexity in this group; many early-skip conditions are intentional to avoid false failures.

### `sources/base-system/systemd/test/units/TEST-30-ONCLOCKCHANGE.sh`
- **Purpose & integration role:** Verifies timer triggers for `--on-timezone-change` and `--on-clock-change`, including alternate localtime/adjtime path support.
- **Key symbols/config & dependencies:** Disables timesyncd, uses `timedatectl`, sets future times, manager/service env overrides (`SYSTEMD_ETC_LOCALTIME`, `SYSTEMD_ETC_ADJTIME`).
- **Risks & study notes:** Alters system time/timezone (highly invasive); must run in isolated environment.

### `sources/base-system/systemd/test/units/TEST-31-DEVICE-ENUMERATION.sh`
- **Purpose & integration role:** Boot-journal guard against `.device` state regression (`plugged -> dead`) excluding expected loop/diskseq patterns.
- **Key symbols/config & dependencies:** `journalctl -b -t systemd --grep ...` negative assertion; writes `/testok` on pass.
- **Risks & study notes:** Pure log-based test; sensitive to log format changes.

### `sources/base-system/systemd/test/units/TEST-32-OOMPOLICY.sh`
- **Purpose & integration role:** Validates `OOMPolicy=stop` reaction and resulting unit `Result=oom-kill`.
- **Key symbols/config & dependencies:** Requires `memory.oom.group` availability; starts high OOMScoreAdjust service, triggers kernel OOM via SysRq.
- **Risks & study notes:** Destructive/system-level OOM trigger; should only run in disposable test VM.

### `sources/base-system/systemd/test/units/TEST-34-DYNAMICUSERMIGRATE.sh`
- **Purpose & integration role:** Large migration tests for directory semantics when toggling `DynamicUser` on/off across `State/Runtime/Cache/LogsDirectory`, plus writable-surface and idmapped-mount checks.
- **Key symbols/config & dependencies:** `test_directory`, runtime unit generation, alias forms (`foo:bar`, readonly aliases), optional idmapped tests gated by kernel >= 5.12.
- **Risks & study notes:** Complex filesystem-state transitions and symlink/private-dir expectations; strong regression value for DynamicUser migrations.

### `sources/base-system/systemd/test/units/TEST-35-LOGIN.sh`
- **Purpose & integration role:** Extensive `logind` integration tests: properties, sleep ops, lid suspend behavior, session lifecycle, ACL tagging, idle lock/stop behavior, PAM/session classes, varlink, restart resilience.
- **Key symbols/config & dependencies:** Uses dynamic test user, getty autologin on tty2, custom PAM service files, `evemu` fake lid device, `scsi_debug` with udev tags, `run0`, many cleanup traps.
- **Risks & study notes:** Very environment-sensitive (TTYs, kernel modules, hardware features, virtualization mode); robust teardown logic is critical to avoid lingering sessions/processes.

