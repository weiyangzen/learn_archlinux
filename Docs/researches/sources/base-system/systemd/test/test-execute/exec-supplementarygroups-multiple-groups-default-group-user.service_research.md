# Research: sources/base-system/systemd/test/test-execute/exec-supplementarygroups-multiple-groups-default-group-user.service

Source group: `group-009044-64654b6af5d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `exec-ambientcapabilities-dynuser.service`
- Purpose: validates `AmbientCapabilities=` when `DynamicUser=yes` + `PrivateUsers=yes`.
- Key config: expects `/proc/self/status` `CapAmb:` to equal `0000000000002081` (`CAP_CHOWN|CAP_SETUID|CAP_NET_RAW`).
- Dependencies/integration: needs `bash`, `/proc`, capability support; includes optional ASAN env and coverage write path.
- Risks/study: hex mask is architecture/kernel-capability-layout sensitive; tight string match can be brittle.

### `exec-ambientcapabilities-merge-nfsnobody.service`
- Purpose: tests merge semantics of repeated `AmbientCapabilities=` for `User=nfsnobody`.
- Key config: two lines (`CAP_CHOWN` + `CAP_NET_RAW`) must produce `CapAmb ...2001`.
- Dependencies/integration: NSS user resolution for `nfsnobody`.
- Risks/study: user may not exist on all distros; merge behavior is central assertion.

### `exec-ambientcapabilities-merge-nobody.service`
- Purpose: same merge test as above for `User=nobody`.
- Key config: repeated `AmbientCapabilities=` should resolve to `0x2001`.
- Dependencies/integration: requires `nobody` account.
- Risks/study: distro differences in `nobody` setup can affect runability.

### `exec-ambientcapabilities-merge.service`
- Purpose: merge test for repeated `AmbientCapabilities=` under `User=daemon`.
- Key config: expects `CapAmb: 0000000000002001`.
- Dependencies/integration: `daemon` account availability.
- Risks/study: catches parser/accumulation regressions for repeated directives.

### `exec-ambientcapabilities-nfsnobody.service`
- Purpose: single-line ambient capabilities test for `nfsnobody`.
- Key config: `AmbientCapabilities=CAP_CHOWN CAP_NET_RAW` => `CapAmb ...2001`.
- Dependencies/integration: capability plumbing + user lookup.
- Risks/study: complements merge tests to distinguish parser vs accumulation bugs.

### `exec-ambientcapabilities-nobody.service`
- Purpose: ambient capability assignment test for `User=nobody`.
- Key config: single directive form should produce `0x2001`.
- Dependencies/integration: `nobody` user.
- Risks/study: useful baseline against repeated-directive variants.

### `exec-ambientcapabilities.service`
- Purpose: ambient capability assignment test for `User=daemon`.
- Key config: expects exact ambient mask `0000000000002001`.
- Dependencies/integration: `daemon` user + `/proc/self/status`.
- Risks/study: exact string comparison may fail if formatting changes.

### `exec-basic.service`
- Purpose: broad smoke test for condition parsing and multi-command `ExecStart=` behavior.
- Key config: many `ConditionKernelVersion=`/`ConditionVersion=` syntaxes; `ExecStart=` command chaining with `!` and `!!`; cleanup in `ExecStartPost`.
- Dependencies/integration: kernel/systemd/glibc version condition evaluators, shell, `/tmp`, `PrivateTmp=true`.
- Risks/study: exercises parsing edge cases (spacing, wildcards); sensitive to semantic changes in `!`/`!!`.

### `exec-bindpaths.service`
- Purpose: verifies `BindPaths=` and `BindReadOnlyPaths=` behavior.
- Key config: writes through bind target, checks visibility via both bind mounts, verifies readonly bind prevents modification.
- Dependencies/integration: mount namespace and bind-mount support.
- Risks/study: mount features may vary in constrained/containerized environments.

### `exec-capabilityboundingset-invert.service`
- Purpose: tests inverted bounding set semantics (`~CAP_CHOWN`).
- Key config: expects `cap_chown` absent after drop; parses `capsh --print` output.
- Dependencies/integration: `capsh`, sed/grep filtering.
- Risks/study: output-format dependence on `capsh`; inversion semantics are security-critical.

### `exec-capabilityboundingset-merge.service`
- Purpose: tests merge of repeated `CapabilityBoundingSet=`.
- Key config: expected resulting set `cap_chown,cap_fowner,cap_kill`.
- Dependencies/integration: `capsh` for introspection.
- Risks/study: catches additive merge regressions.

### `exec-capabilityboundingset-reset.service`
- Purpose: tests reset via empty `CapabilityBoundingSet=`.
- Key config: after setting then clearing, expected `Bounding set =` (empty).
- Dependencies/integration: `capsh`.
- Risks/study: verifies empty-assignment reset behavior, easy place for parser regressions.

### `exec-capabilityboundingset-simple.service`
- Purpose: basic capability bounding set application test.
- Key config: expects exact set `cap_fowner,cap_kill`.
- Dependencies/integration: `capsh`.
- Risks/study: baseline for merge/reset/invert cases.

### `exec-condition-failed.service`
- Purpose: validates failing `ExecCondition=` (exit 255) fails unit.
- Key config: `ExecStart` should not run.
- Dependencies/integration: condition execution pipeline.
- Risks/study: confirms boundary condition: 255 treated as failure, not skip.

### `exec-condition-skip.service`
- Purpose: validates skip semantics for `ExecCondition` exits 1..254.
- Key config: second condition exits 254; later failing condition and `ExecStart` must be skipped.
- Dependencies/integration: ordered condition evaluation.
- Risks/study: ensures skip short-circuit behavior remains stable.

### `exec-cpuaffinity1.service`
- Purpose: tests simple `CPUAffinity=0`.
- Key config: inspects `Cpus_allowed` mask ending in `1`.
- Dependencies/integration: `/proc/self/status`.
- Risks/study: assumes CPU0 exists and mask formatting.

### `exec-cpuaffinity2.service`
- Purpose: tests reset semantics for `CPUAffinity=`.
- Key config: set wide mask, reset with empty assignment, then set `0`; expects final mask ending `1`.
- Dependencies/integration: affinity parser and reset handling.
- Risks/study: catches directive override/reset bugs.

### `exec-cpuaffinity3.service`
- Purpose: tests merge semantics for repeated `CPUAffinity=`.
- Key config: `0,1` + `1-2` expected effective mask ending `7` (CPUs 0-2).
- Dependencies/integration: affinity range parser.
- Risks/study: exact mask-check style may break on formatting changes.

### `exec-credentials-dir-specifier.service`
- Purpose: validates `%d` credential-directory specifier resolution across all exec phases.
- Key config: checks `%d/very_top_secret` equals `${CREDENTIALS_DIRECTORY}/very_top_secret` before/after `LoadCredential=`.
- Dependencies/integration: credential manager, env propagation, specifier expansion in `ExecStart*`/`ExecStop*`.
- Risks/study: strong coverage of phase consistency; useful for regression around late-bound vars.

### `exec-dynamicuser-fixeduser-adm.service`
- Purpose: tests `DynamicUser=yes` with static named `User=adm` where uid/gid differ.
- Key config: two identical `ExecStart=` lines verify username/groupname/groups.
- Dependencies/integration: presence of `adm`, dynamic-user code path.
- Risks/study: explicitly targets historical multi-`ExecStart` issue (#9702).

### `exec-dynamicuser-fixeduser-games.service`
- Purpose: same as above for `User=games`, including supplementary group variation.
- Key config: allows additional groups (`[[ id -nG =~ games ]]`), checks primary user/group.
- Dependencies/integration: distro-specific `games` account layout.
- Risks/study: portability-sensitive due to account differences.

### `exec-dynamicuser-fixeduser-one-supplementarygroup.service`
- Purpose: tests `DynamicUser=yes` with numeric `User=1` and `SupplementaryGroups=1`.
- Key config: asserts gid/u id are 1 and group list contains 1.
- Dependencies/integration: numeric identity handling.
- Risks/study: assumes uid/gid 1 is valid in test environment.

### `exec-dynamicuser-fixeduser.service`
- Purpose: tests `DynamicUser=yes` with fixed numeric `User=1` (no explicit supplementary groups).
- Key config: group list includes 1; uid/gid both 1.
- Dependencies/integration: dynamic user should preserve static identity.
- Risks/study: catches identity remapping regressions.

### `exec-dynamicuser-runtimedirectory1.service`
- Purpose: first-step test for `RuntimeDirectoryPreserve=yes` + `DynamicUser=yes`.
- Key config: directory exists, `RUNTIME_DIRECTORY` env matches `%t/...`, writes marker file.
- Dependencies/integration: runtime dir creation and env export.
- Risks/study: setup for persistence verification in subsequent unit.

### `exec-dynamicuser-runtimedirectory2.service`
- Purpose: second-run persistence validation for previous test.
- Key config: expects marker file from run1 to still exist under preserved runtime dir.
- Dependencies/integration: reuse same runtime directory name.
- Risks/study: order-dependent across test suite execution.

### `exec-dynamicuser-runtimedirectory3.service`
- Purpose: validates migration behavior when dropping `RuntimeDirectoryPreserve=yes`.
- Key config: still expects prior file presence and writable runtime dir.
- Dependencies/integration: migration/ownership handling for dynamic user paths.
- Risks/study: captures transition corner cases between preserve modes.

### `exec-dynamicuser-statedir-migrate-step1.service`
- Purpose: preparation step for `StateDirectory` migration test.
- Key config: with `DynamicUser=no`, ensures real dirs (not symlinks), writes files, checks `STATE_DIRECTORY` env list.
- Dependencies/integration: `%S` expansion, state dir creation.
- Risks/study: establishes baseline artifacts for step2.

### `exec-dynamicuser-statedir-migrate-step2.service`
- Purpose: migration verification from static to `DynamicUser=yes` for state dirs.
- Key config: expects visible paths as symlinks, backing dirs under `%S/private/...`, prior files preserved in both views.
- Dependencies/integration: state-dir relocation/symlink mechanism.
- Risks/study: highly filesystem-layout sensitive; strong regression detector for migration logic.

### `exec-dynamicuser-statedir.service`
- Purpose: comprehensive `DynamicUser=yes` + complex `StateDirectory=` semantics test.
- Key config: exercises nested dirs, alias syntax (`a:b`), escaped colon (`d\:ef`), symlink expectations, mirrored `%S/private` contents, `STATE_DIRECTORY` ordering.
- Dependencies/integration: parser normalization, symlink/private indirection, env variable composition.
- Risks/study: dense edge-case coverage; failures can be subtle (ordering, escaping, alias resolution).

### `exec-dynamicuser-supplementarygroups.service`
- Purpose: tests supplementary groups with `DynamicUser=yes`.
- Key config: group list must include `1` and `2`.
- Dependencies/integration: group assignment under dynamic identity.
- Risks/study: numeric groups may be absent on unusual systems.

### `exec-environment-empty.service`
- Purpose: verifies `Environment=` reset via empty assignment.
- Key config: sets vars then `Environment=`; process should see all unset.
- Dependencies/integration: env list merge/reset logic.
- Risks/study: catches precedence bugs in environment handling.

### `exec-environment-multiple.service`
- Purpose: tests repeated `Environment=` override behavior.
- Key config: later `VAR3=foobar` should replace earlier `VAR3`.
- Dependencies/integration: env assignment ordering.
- Risks/study: validates last-write-wins semantics.

### `exec-environment-no-substitute.service`
- Purpose: checks shell-prefix `:` disables environment variable substitution in command lines.
- Key config: first command sees configured env values; second command (`ExecStart=:`...) verifies substitution differences.
- Dependencies/integration: exec-prefix parsing and specifier/env interpolation rules.
- Risks/study: quoting-heavy; easy area for regressions.

### `exec-environment.service`
- Purpose: baseline `Environment=` parsing and escaping test.
- Key config: expects space-containing values and literal `$` preservation.
- Dependencies/integration: unit parser quoting/escaping.
- Risks/study: shell escaping is brittle and platform-shell dependent.

### `exec-environmentfile.service`
- Purpose: validates `EnvironmentFile=` parsing (quotes, escapes, multiline).
- Key config: asserts vars from `/tmp/test-exec_environmentfile.conf`, including newline/backslash cases.
- Dependencies/integration: environment file parser and test fixture file presence.
- Risks/study: external fixture content must match assertions exactly.

### `exec-execsearchpath-environment-path-set.service`
- Purpose: tests interaction of `ExecSearchPath=` with explicit `Environment=PATH=...`.
- Key config: PATH should remain `/usr` (user-set path wins).
- Dependencies/integration: PATH precedence logic.
- Risks/study: confirms `ExecSearchPath` does not override explicit PATH.

### `exec-execsearchpath-environment.service`
- Purpose: tests `ExecSearchPath=` when PATH not explicitly set.
- Key config: PATH expected `/tmp:/bin`.
- Dependencies/integration: PATH injection by manager.
- Risks/study: ensures default injection behavior remains consistent.

### `exec-execsearchpath-environmentfile-set.service`
- Purpose: `ExecSearchPath` with `EnvironmentFile` that sets PATH.
- Key config: PATH expected `/usr` from file, not from `ExecSearchPath`.
- Dependencies/integration: env-file load order vs search-path injection.
- Risks/study: precedence regression hotspot.

### `exec-execsearchpath-environmentfile.service`
- Purpose: `ExecSearchPath` with `EnvironmentFile` not setting PATH.
- Key config: PATH should come from `ExecSearchPath` (`/tmp:/bin`).
- Dependencies/integration: environment file fixture.
- Risks/study: distinguishes fallback behavior from explicit overrides.

### `exec-execsearchpath-passenvironment-set.service`
- Purpose: tests `PassEnvironment` + `ExecSearchPath` when caller provides PATH.
- Key config: passed PATH `/usr` must remain effective.
- Dependencies/integration: manager environment + pass list setup.
- Risks/study: relies on test harness exporting listed vars.

### `exec-execsearchpath-passenvironment.service`
- Purpose: tests `PassEnvironment` + `ExecSearchPath` when PATH not passed.
- Key config: PATH expected `/tmp:/bin`.
- Dependencies/integration: pass-through env vars and fallback PATH injection.
- Risks/study: environment cleanliness affects determinism.

### `exec-execsearchpath-unit-specifier.service`
- Purpose: validates specifier expansion inside `ExecSearchPath=`.
- Key config: `%V` must resolve to `/var/tmp`, reflected in PATH.
- Dependencies/integration: specifier engine + path assembly.
- Risks/study: checks combined feature path (specifier + PATH construction).

### `exec-execsearchpath.service`
- Purpose: end-to-end executable lookup using `ExecSearchPath`.
- Key config: `ExecStart=ls_temp` resolved via `/tmp/test-exec_execsearchpath`.
- Dependencies/integration: fixture executable must exist in search path.
- Risks/study: direct test of find-executable fallback path logic.

### `exec-group-nfsnobody.service`
- Purpose: verifies `Group=nfsnobody`.
- Key config: `id -n -g` equals `nfsnobody`.
- Dependencies/integration: group resolution via NSS.
- Risks/study: account presence varies by distro.

### `exec-group-nobody.service`
- Purpose: verifies `Group=nobody`.
- Key config: primary group name check.
- Dependencies/integration: `nobody` group availability.
- Risks/study: naming conventions differ across systems.

### `exec-group-nogroup.service`
- Purpose: verifies `Group=nogroup`.
- Key config: primary group expected `nogroup`.
- Dependencies/integration: Debian-style group naming.
- Risks/study: non-portable across distros lacking `nogroup`.

### `exec-group.service`
- Purpose: baseline `Group=daemon` behavior.
- Key config: group name equals `daemon`.
- Dependencies/integration: system account availability.
- Risks/study: simple identity plumbing check.

### `exec-ignoresigpipe-no.service`
- Purpose: checks `IgnoreSIGPIPE=no`.
- Key config: process sends `SIGPIPE` to process group (`kill -PIPE 0`), expecting default handling.
- Dependencies/integration: signal disposition setup by manager.
- Risks/study: interpreting pass/fail may depend on harness expectations.

### `exec-ignoresigpipe-yes.service`
- Purpose: checks `IgnoreSIGPIPE=yes`.
- Key config: same signal self-test under ignored SIGPIPE disposition.
- Dependencies/integration: signal mask/disposition at exec.
- Risks/study: behavior may be shell/process-group sensitive.

### `exec-inaccessiblepaths-mount-propagation.service`
- Purpose: ensures `InaccessiblePaths=` causes private mount propagation boundary.
- Key config: tmpfs mount visible in service namespace but not in parent PID or PID1 mountinfo.
- Dependencies/integration: mount namespaces, `mount`, `/proc/*/mountinfo`.
- Risks/study: requires privilege/capabilities for mounting; fragile in restricted containers.

### `exec-inaccessiblepaths-sys.service`
- Purpose: validates `InaccessiblePaths=/sys` accessibility semantics.
- Key config: `/sys` mode seen as `0` (inaccessible node).
- Dependencies/integration: namespace/path masking behavior.
- Risks/study: exact mode check may vary by kernel/implementation details.

### `exec-ioschedulingclass-best-effort.service`
- Purpose: verifies `IOSchedulingClass=best-effort`.
- Key config: `ionice` output class prefix must be `best-effort`.
- Dependencies/integration: `ionice`, kernel I/O scheduler support.
- Risks/study: scheduler/reporting differences on some systems.

### `exec-ioschedulingclass-idle.service`
- Purpose: verifies `IOSchedulingClass=idle`.
- Key config: `ionice` class equals `idle`.
- Dependencies/integration: `ionice`.
- Risks/study: same kernel/scheduler variability caveat.

### `exec-ioschedulingclass-none.service`
- Purpose: verifies `IOSchedulingClass=none` compatibility.
- Key config: accepts `none` or `best-effort` for old/new kernels.
- Dependencies/integration: kernel version-sensitive behavior.
- Risks/study: intentionally tolerant to reduce false failures.

### `exec-ioschedulingclass-realtime.service`
- Purpose: verifies `IOSchedulingClass=realtime`.
- Key config: `ionice` class equals `realtime`.
- Dependencies/integration: privilege/scheduler support for RT I/O class.
- Risks/study: may fail where RT I/O class unsupported.

### `exec-load-credential.service`
- Purpose: tests `LoadCredential=` materialization and availability across lifecycle hooks.
- Key config: `%d/test-execute.load-credential` content must be `foo` in `ExecStart*` and `ExecStop*`.
- Dependencies/integration: credential source setup in test harness.
- Risks/study: broad lifecycle coverage; missing fixture causes hard fail.

### `exec-mount-apivfs-no.service`
- Purpose: regression test around executable lookup with `MountAPIVFS=no` in isolated root.
- Key config: heavy sandbox options + `RootDirectory=/tmp/test-exec-mount-apivfs-no/root`.
- Dependencies/integration: chroot-like root directory prepared externally.
- Risks/study: no explicit `ExecStart` here; behavior likely asserted indirectly by harness.

### `exec-networknamespacepath-privatemounts-no.service`
- Purpose: tests `NetworkNamespacePath=` with `PrivateMounts=no`.
- Key config: netns interface visibility differs between `/proc/sys/net/...` and `/sys/class/net/...`; comments define expected asymmetry.
- Dependencies/integration: precreated netns at `/run/netns/test-execute-netns`, `ip` tool.
- Risks/study: tightly coupled to namespace setup and sysfs mount namespace behavior.

### `exec-networknamespacepath-privatemounts-yes.service`
- Purpose: same as above but with implied `PrivateMounts=yes`.
- Key config: expected sysfs visibility flips compared to `PrivateMounts=no`.
- Dependencies/integration: netns fixture + mount namespace behavior.
- Risks/study: good paired test for implication semantics.

### `exec-noexecpaths-simple.service`
- Purpose: validates `NoExecPaths=` enforcement and prefix override.
- Key config: `+`-prefixed command bypasses sandbox and can execute `/bin/cat`; non-prefixed form expected to fail.
- Dependencies/integration: command-prefix semantics.
- Risks/study: confirms privileged prefix bypass behavior explicitly.

### `exec-oomscoreadjust-negative.service`
- Purpose: tests negative `OOMScoreAdjust`.
- Key config: `/proc/self/oom_score_adj` must be `-100`.
- Dependencies/integration: procfs OOM tuning.
- Risks/study: straightforward kernel interface assertion.

### `exec-oomscoreadjust-positive.service`
- Purpose: tests positive `OOMScoreAdjust`.
- Key config: expects `oom_score_adj=100`.
- Dependencies/integration: same as above.
- Risks/study: baseline for sign/serialization correctness.

### `exec-passenvironment-absent.service`
- Purpose: verifies `PassEnvironment=` when vars are absent in manager env.
- Key config: all listed vars remain unset.
- Dependencies/integration: clean manager environment for those names.
- Risks/study: environment leakage from harness can invalidate test.

### `exec-passenvironment-empty.service`
- Purpose: tests clearing `PassEnvironment` list via empty assignment.
- Key config: variables listed then reset; process should see none.
- Dependencies/integration: pass-env list merge/reset logic.
- Risks/study: catches reset handling regressions.

### `exec-passenvironment-repeated.service`
- Purpose: tests repeated `PassEnvironment=` with duplicates.
- Key config: repeated `VAR1` plus additional vars should all be passed once effectively.
- Dependencies/integration: external env with expected values.
- Risks/study: dedup/order behavior; depends on harness-provided values.

### `exec-passenvironment.service`
- Purpose: baseline `PassEnvironment` propagation test.
- Key config: verifies five passed vars including newline/backslash content.
- Dependencies/integration: runner must export `VAR1..VAR5`.
- Risks/study: external env fixture required.

### `exec-personality-aarch64.service`
- Purpose: tests `Personality=aarch64`.
- Key config: checks `uname -m` result equals `aarch64`.
- Dependencies/integration: kernel personality emulation support.
- Risks/study: architecture-dependent; may only run on compatible hosts.

### `exec-personality-loongarch64.service`
- Purpose: tests `Personality=loongarch64`.
- Key config: asserts `uname -m` is `loongarch64`.
- Dependencies/integration: loongarch personality support.
- Risks/study: highly platform-specific.

### `exec-personality-ppc64.service`
- Purpose: tests `Personality=ppc64`.
- Key config: checks machine string `ppc64`.
- Dependencies/integration: architecture emulation capability.
- Risks/study: limited applicability outside compatible kernels.

### `exec-personality-ppc64le.service`
- Purpose: tests `Personality=ppc64le`.
- Key config: expects `uname -m=ppc64le`.
- Dependencies/integration: same class as above.
- Risks/study: platform-specific.

### `exec-personality-s390.service`
- Purpose: tests `Personality=s390`.
- Key config: `uname -m` exact match `s390`.
- Dependencies/integration: kernel personality support.
- Risks/study: platform-specific, strict match.

### `exec-personality-s390x.service`
- Purpose: tests `Personality=s390x`.
- Key config: exact `uname -m` check.
- Dependencies/integration: as above.
- Risks/study: platform-specific.

### `exec-personality-x86-64.service`
- Purpose: tests `Personality=x86-64`.
- Key config: expects `uname -m=x86_64`.
- Dependencies/integration: x86_64 environment/personality.
- Risks/study: useful baseline for common arch.

### `exec-personality-x86.service`
- Purpose: tests `Personality=x86`.
- Key config: accepts `i686` or `x86_64`.
- Dependencies/integration: compat mode behavior.
- Risks/study: tolerant check accounts for host differences.

### `exec-privatedevices-bind.service`
- Purpose: verifies `PrivateDevices=yes` with explicit `BindPaths=/dev/kmsg`.
- Key config: `/dev/kmsg` character device visible; `/dev/` not writable.
- Dependencies/integration: device namespace + bind mount behavior.
- Risks/study: asserts selective re-exposure of device node.

### `exec-privatedevices-disabled-by-prefix.service`
- Purpose: checks `+` prefix bypass for `PrivateDevices=yes`.
- Key config: normal command should not see `/dev/kmsg`; `+` command should.
- Dependencies/integration: prefix override semantics.
- Risks/study: security-sensitive bypass path validation.

### `exec-privatedevices-no-capability-mknod.service`
- Purpose: capability check with `PrivateDevices=no`.
- Key config: `cap_mknod` expected present in capability dump.
- Dependencies/integration: `capsh`.
- Risks/study: capability baseline for comparison against `PrivateDevices=yes`.

### `exec-privatedevices-no-capability-sys-rawio.service`
- Purpose: `CAP_SYS_RAWIO` presence check with `PrivateDevices=no`.
- Key config: expects capability present.
- Dependencies/integration: `capsh`.
- Risks/study: complements capability-dropping tests.

### `exec-privatedevices-no.service`
- Purpose: baseline no-isolation device visibility test.
- Key config: `/dev/kmsg` must exist as char device.
- Dependencies/integration: host `/dev` exposure.
- Risks/study: can fail in heavily restricted containers.

### `exec-privatedevices-yes-capability-mknod.service`
- Purpose: ensures `PrivateDevices=yes` drops `CAP_MKNOD`.
- Key config: capability must be absent.
- Dependencies/integration: `capsh`.
- Risks/study: security regression detector.

### `exec-privatedevices-yes-capability-sys-rawio.service`
- Purpose: ensures `PrivateDevices=yes` drops `CAP_SYS_RAWIO`.
- Key config: capability must be absent.
- Dependencies/integration: `capsh`.
- Risks/study: security-critical capability isolation test.

### `exec-privatedevices-yes-with-group.service`
- Purpose: validates ordering/interaction of `Group=` with `PrivateDevices=yes`.
- Key config: primary group should be `daemon`; `/dev/kmsg` hidden; `/dev/stderr` group not remapped to daemon.
- Dependencies/integration: identity setup after device namespace creation.
- Risks/study: catches ordering bugs between credential drop and namespace setup.

### `exec-privatedevices-yes.service`
- Purpose: baseline `PrivateDevices=yes` test.
- Key config: `/dev/kmsg` must not be visible.
- Dependencies/integration: device namespace.
- Risks/study: simple sanity anchor for more complex variants.

### `exec-privatenetwork-yes-privatemounts-no.service`
- Purpose: tests `PrivateNetwork=yes` with `PrivateMounts=no`.
- Key config: network interface isolated in netns (`ip`/`/proc/sys/net` missing), but sysfs still sees host interface.
- Dependencies/integration: network namespace + mount namespace interaction.
- Risks/study: verifies leakage path when mount namespacing disabled.

### `exec-privatenetwork-yes-privatemounts-yes.service`
- Purpose: same private network test with implied `PrivateMounts=yes`.
- Key config: host interface absent from sysfs as well.
- Dependencies/integration: implied sandbox setting behavior.
- Risks/study: paired with previous file to validate implication.

### `exec-privatetmp-disabled-by-prefix.service`
- Purpose: tests `PrivateTmp=yes` and prefix bypass.
- Key config: normal command cannot see host `/tmp` marker; `+` command can.
- Dependencies/integration: tmp namespace + exec prefix.
- Risks/study: demonstrates bypass semantics explicitly.

### `exec-privatetmp-disconnected-after-and-requires-for-var.service`
- Purpose: tests `PrivateTmp=disconnected` with explicit `After/Requires=var.mount`.
- Key config: can write `/tmp` and `/var/tmp`; `TMPDIR` remains unset.
- Dependencies/integration: dependency graph with `var.mount`.
- Risks/study: mount ordering + disconnected tmp behavior.

### `exec-privatetmp-disconnected-after-and-wants-for-var.service`
- Purpose: same as above but `Wants=` instead of `Requires=`.
- Key config: expected ability to touch both `/tmp` and `/var/tmp`.
- Dependencies/integration: weaker dependency relation.
- Risks/study: validates behavior under non-hard dependency.

### `exec-privatetmp-disconnected-defaultdependencies-no.service`
- Purpose: tests disconnected tmp with `DefaultDependencies=no`.
- Key config: `/tmp` writable, `/var/tmp` intentionally not writable, `TMPDIR=/tmp`.
- Dependencies/integration: startup without default mount deps.
- Risks/study: documents degraded behavior when var mount not guaranteed.

### `exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxing.service`
- Purpose: tests `PrivateTmp=disconnected` with `DefaultDependencies=no` but command prefix `+` bypass.
- Key config: `+touch` in `/tmp` and `TMPDIR` unset in bypassed command.
- Dependencies/integration: prefix disables sandboxing effects.
- Risks/study: confirms bypass suppresses temp namespace env behavior.

### `exec-privatetmp-disconnected-requires-mounts-for-var.service`
- Purpose: tests disconnected tmp with `RequiresMountsFor=/var/`.
- Key config: writable `/tmp` and `/var/tmp`, no `TMPDIR`.
- Dependencies/integration: implicit mount dependency injection.
- Risks/study: validates `RequiresMountsFor` as alternative to direct unit deps.

### `exec-privatetmp-disconnected-wants-mounts-for-var.service`
- Purpose: same as above using `WantsMountsFor=/var/`.
- Key config: expects both tmp locations writable; `TMPDIR` unset.
- Dependencies/integration: soft mount dependency behavior.
- Risks/study: checks weaker mount dependency path.

### `exec-privatetmp-disconnected.service`
- Purpose: baseline `PrivateTmp=disconnected`.
- Key config: `/tmp` isolated from host marker; both `/tmp` and `/var/tmp` writable; `TMPDIR` unset.
- Dependencies/integration: default dependency path.
- Risks/study: reference case for dependency variants.

### `exec-privatetmp-no.service`
- Purpose: verifies `PrivateTmp=no`.
- Key config: host marker file in `/tmp` should be visible.
- Dependencies/integration: shared tmp namespace.
- Risks/study: baseline control case.

### `exec-privatetmp-yes.service`
- Purpose: verifies `PrivateTmp=yes`.
- Key config: host `/tmp` marker should not be visible.
- Dependencies/integration: tmp namespace isolation.
- Risks/study: straightforward isolation check.

### `exec-protecthome-tmpfs-vs-protectsystem-strict.service`
- Purpose: regression test for interaction `ProtectHome=tmpfs` + `ProtectSystem=strict` (#11276).
- Key config: `/home` filesystem type must be `tmpfs`.
- Dependencies/integration: mount namespace layering.
- Risks/study: ordering conflicts between protection features.

### `exec-protectkernellogs-no-capabilities.service`
- Purpose: checks `ProtectKernelLogs=no` retains `CAP_SYSLOG`.
- Key config: `cap_syslog` must appear in capability set.
- Dependencies/integration: `capsh`.
- Risks/study: baseline for capability removal test.

### `exec-protectkernellogs-yes-capabilities.service`
- Purpose: checks `ProtectKernelLogs=yes` drops `CAP_SYSLOG`.
- Key config: `cap_syslog` must be absent.
- Dependencies/integration: `capsh`.
- Risks/study: security hardening assertion.

### `exec-protectkernelmodules-no-capabilities.service`
- Purpose: checks `ProtectKernelModules=no` keeps `CAP_SYS_MODULE`.
- Key config: capability must be present.
- Dependencies/integration: `capsh`.
- Risks/study: baseline for paired hardened variant.

### `exec-protectkernelmodules-yes-capabilities.service`
- Purpose: checks `ProtectKernelModules=yes` drops `CAP_SYS_MODULE`.
- Key config: capability absent.
- Dependencies/integration: `capsh`.
- Risks/study: key hardening behavior.

### `exec-protectkernelmodules-yes-mount-propagation.service`
- Purpose: ensures `ProtectKernelModules=yes` also disconnects mount propagation.
- Key config: tmpfs mount visible only inside service namespace.
- Dependencies/integration: mount namespace and permissions.
- Risks/study: same mount-privilege constraints as similar propagation tests.

### `exec-readonlypaths-mount-propagation.service`
- Purpose: checks `ReadOnlyPaths=` triggers private mount propagation.
- Key config: internal tmpfs mount not visible to parent/PID1.
- Dependencies/integration: mount namespaces.
- Risks/study: propagation isolation is subtle and security-relevant.

### `exec-readonlypaths-simple.service`
- Purpose: validates `ReadOnlyPaths=` plus prefix override.
- Key config: `+` command can write readonly path; normal command must fail (inverted with `!`).
- Dependencies/integration: read-only bind + exec prefix semantics.
- Risks/study: explicit bypass behavior confirmation.

### `exec-readonlypaths-with-bindpaths.service`
- Purpose: tests `ReadOnlyPaths=` with `BindPaths=` coexistence.
- Key config: `/etc` and `/usr` not writable, optional nonexistent path ignored, `/var` remains writable.
- Dependencies/integration: bind mount layering and optional-path handling (`-` prefix).
- Risks/study: checks path-policy precedence.

### `exec-readonlypaths.service`
- Purpose: broader read-only path enforcement test.
- Key config: `/usr /etc /sys /dev` readonly; cgroup path readonly; optional missing path tolerated; `/var` writable.
- Dependencies/integration: with `PrivateDevices=yes`.
- Risks/study: combines multiple virtual fs behaviors; potential kernel/container variance.

### `exec-readwritepaths-mount-propagation.service`
- Purpose: checks `ReadWritePaths=` also enforces private mount propagation boundary.
- Key config: mount visibility limited to service namespace.
- Dependencies/integration: mount namespace.
- Risks/study: verifies sandboxing side effect beyond rw exception list.

### `exec-restrictnamespaces-merge-all.service`
- Purpose: tests merging `RestrictNamespaces=` directives (all + specific).
- Key config: allows all listed namespace types then adds `net`; `unshare -m -u -i -n -p -f` should succeed.
- Dependencies/integration: `unshare` tool and kernel namespace features.
- Risks/study: validates union/merge semantics for allowlist mode.

### `exec-restrictnamespaces-merge-and.service`
- Purpose: tests mixed positive/negative merge (`AND`-like result).
- Key config: `RestrictNamespaces=mnt pid` plus `~mnt usr`; `unshare -p -f` allowed, `unshare -m -u -i -n` denied.
- Dependencies/integration: parser for denylist (`~`) and token normalization.
- Risks/study: important for conflict-resolution semantics.

### `exec-restrictnamespaces-merge-or.service`
- Purpose: tests additive merge (`OR`-like) of repeated allowlists.
- Key config: combined allow should permit `-m -u -p`, deny unrelated `-i -n`.
- Dependencies/integration: unshare and namespace availability.
- Risks/study: catches incorrect overwrite vs merge behavior.

### `exec-restrictnamespaces-mnt-deny-list.service`
- Purpose: checks denylist form `RestrictNamespaces=~mnt`.
- Key config: `unshare -m` used as behavior probe.
- Dependencies/integration: denylist enforcement.
- Risks/study: interpretation of expected pass/fail depends on harness convention.

### `exec-restrictnamespaces-mnt.service`
- Purpose: checks allowlist form `RestrictNamespaces=mnt`.
- Key config: `unshare -m` probe command.
- Dependencies/integration: namespace restriction enforcement path.
- Risks/study: pairs with denylist case to assert polarity.

### `exec-restrictnamespaces-no.service`
- Purpose: verifies `RestrictNamespaces=no` (disable restriction).
- Key config: broad `unshare` invocation should work.
- Dependencies/integration: full namespace support in kernel.
- Risks/study: host/container may block unshare regardless of systemd setting.

### `exec-restrictnamespaces-yes.service`
- Purpose: verifies `RestrictNamespaces=yes` (max restriction).
- Key config: uses `unshare -m` as negative probe.
- Dependencies/integration: global restriction semantics.
- Risks/study: expected outcome inferred by harness; command alone not self-describing.

### `exec-runtimedirectory-mode.service`
- Purpose: tests `RuntimeDirectoryMode=0750`.
- Key config: checks directory mode and `RUNTIME_DIRECTORY` env export.
- Dependencies/integration: runtime dir creation under `%t`.
- Risks/study: mode assertion catches umask/permission regressions.

### `exec-runtimedirectory-owner-nfsnobody.service`
- Purpose: tests runtime dir group ownership honors explicit `Group=`.
- Key config: `User=root`, `Group=nfsnobody`; dir group should be `nfsnobody`.
- Dependencies/integration: group resolution and chown/chgrp logic.
- Risks/study: verifies not falling back to user default group.

### `exec-runtimedirectory-owner-nobody.service`
- Purpose: same owner-group test for `Group=nobody`.
- Key config: runtime dir group must be `nobody`.
- Dependencies/integration: account/group availability.
- Risks/study: distro naming differences possible.

### `exec-runtimedirectory-owner-nogroup.service`
- Purpose: same owner-group test for `Group=nogroup`.
- Key config: runtime dir group must be `nogroup`.
- Dependencies/integration: Debian-style group presence.
- Risks/study: portability-sensitive.

### `exec-runtimedirectory-owner.service`
- Purpose: baseline runtime dir owner-group test (`Group=daemon`).
- Key config: runtime dir group should be daemon.
- Dependencies/integration: group assignment stage in setup.
- Risks/study: ensures explicit group applied during dir creation.

### `exec-runtimedirectory.service`
- Purpose: tests `RuntimeDirectory=` creation, normalization, and env composition.
- Key config: second path uses `./...///./.../.` normalization; `RUNTIME_DIRECTORY` contains colon-separated normalized paths.
- Dependencies/integration: path canonicalization logic.
- Risks/study: catches parser normalization regressions.

### `exec-set-credential.service`
- Purpose: tests `SetCredential=` inline credential injection and lifecycle scope.
- Key config: credential file contains `hoge` in start hooks; `CREDENTIALS_DIRECTORY` should be absent in stop hooks.
- Dependencies/integration: credential tmpfs/lifecycle handling.
- Risks/study: verifies scope boundaries of credential env visibility.

### `exec-specifier-interpolation.service`
- Purpose: regression test for literal percent/specifier interpolation edge case (issue #2637).
- Key config: `[[ %%U == ?U ]]` checks escaped `%` behavior.
- Dependencies/integration: specifier escape parser.
- Risks/study: tiny but important parser corner case.

### `exec-specifier-system.service`
- Purpose: validates system-manager path specifiers.
- Key config: `%t/%S/%C/%L/%E` expected `/run`, `/var/lib`, `/var/cache`, `/var/log`, `/etc`.
- Dependencies/integration: system vs user manager defaults.
- Risks/study: path defaults may differ in nonstandard builds.

### `exec-specifier-user.service`
- Purpose: validates user-manager path specifiers.
- Key config: `%t` equals `$XDG_RUNTIME_DIR`; `%S/%C/%L/%E` relative to `%h`.
- Dependencies/integration: user session env and home directory.
- Risks/study: assumes conventional XDG layout.

### `exec-specifier.service`
- Purpose: comprehensive unit/specifier expansion test for non-template unit.
- Key config: checks unit/name/path/id specifiers, temp dirs, credential dir pattern, uid/gid/user/group, home, binary dir `%s`, boot ID `%b`, hostname `%H`, kernel `%v`.
- Dependencies/integration: procfs (`boot_id`), uname, identity APIs, specifier engine.
- Risks/study: broad regression net; some values environment-dependent (e.g., `%h=/root` assumption).

### `exec-specifier@.service`
- Purpose: template-unit specifier expansion test.
- Key config: validates `%i/%I/%f` transformation for instance `foo-bar` -> `foo/bar` forms, plus same identity/system specifiers.
- Dependencies/integration: template instance parsing.
- Risks/study: key for escaping/slash translation semantics in instantiated units.

### `exec-standardinput-data.service`
- Purpose: tests `StandardInput=data` with mixed `StandardInputText=` and base64 `StandardInputData=`.
- Key config: reconstructs expected multiline payload and compares with stdin stream via `cmp`.
- Dependencies/integration: base64 decoder, line continuation handling, specifier expansion in input text.
- Risks/study: heavy parsing/escaping coverage; likely to catch subtle newline/continuation bugs.

### `exec-standardinput-file-cat.service`
- Purpose: tests `StandardInput=file:` with `cat` and default `StandardOutput`.
- Key config: ensures stdin duplication does not break stdout path (issue #14560).
- Dependencies/integration: file fd wiring logic.
- Risks/study: regression-focused around fd duplication semantics.

### `exec-standardinput-file.service`
- Purpose: basic `StandardInput=file:` functional test.
- Key config: runs `cmp` with stdin bound to same file to ensure readable input fd.
- Dependencies/integration: file descriptor setup.
- Risks/study: simple sanity for file-backed stdin.

### `exec-standardoutput-append.service`
- Purpose: tests `StandardOutput=append:`.
- Key config: preseed output file, feed stdin `hello`, then compare to expected concatenated file.
- Dependencies/integration: output file open mode semantics.
- Risks/study: checks append vs overwrite behavior precisely.

### `exec-standardoutput-file.service`
- Purpose: tests `StandardOutput=file:` overwrite behavior.
- Key config: preseed file with noise; after `cat`, expected file should match fixed content.
- Dependencies/integration: file open mode for `file:`.
- Risks/study: distinguishes `file:` from `append:`/`truncate:`.

### `exec-standardoutput-truncate.service`
- Purpose: tests `StandardOutput=truncate:`.
- Key config: preexisting file should be truncated then contain only new input (`hi`).
- Dependencies/integration: truncate mode fd setup.
- Risks/study: validates clear-before-write semantics.

### `exec-supplementarygroups-multiple-groups-default-group-user.service`
- Purpose: tests `SupplementaryGroups=` without explicit `User`/`Group`.
- Key config: supplemental groups must include default `%G`, `1`, `2`; primary uid/gid remain defaults `%U/%G`.
- Dependencies/integration: specifier expansion and group augmentation.
- Risks/study: depends on numeric groups existing.

### `exec-supplementarygroups-multiple-groups-withgid.service`
- Purpose: tests supplementary groups with explicit `Group=1`.
- Key config: group list contains `1` and `2`; primary gid is `1`, uid default `%U`.
- Dependencies/integration: primary group override + supplementary merge.
- Risks/study: checks interaction between primary and supplemental lists.

### `exec-supplementarygroups-multiple-groups-withuid.service`
- Purpose: tests supplementary groups with `User=1`.
- Key config: group list should include `1` and `2`.
- Dependencies/integration: uid switch + supplementary assignment.
- Risks/study: assumes uid/group IDs present and resolvable.

### `exec-supplementarygroups-single-group-user.service`
- Purpose: tests single supplementary group when both `User=1` and `Group=1`.
- Key config: group list includes `1`; primary uid/gid both `1`.
- Dependencies/integration: no-dup handling between primary and supplementary group.
- Risks/study: validates stable identity outcome in degenerate case.

### `exec-supplementarygroups-single-group.service`
- Purpose: tests single supplementary group with `Group=1` and default user.
- Key config: group list includes `1`; primary gid `1`, uid remains `0`.
- Dependencies/integration: root user with non-root primary group scenario.
- Risks/study: confirms independent control of uid/gid.

### `exec-supplementarygroups.service`
- Purpose: baseline supplementary group assignment test.
- Key config: groups contain default `%G` and added group `1`.
- Dependencies/integration: default identity + supplementary addition.
- Risks/study: base case for other supplementary-group variants.

### `exec-systemcallerrornumber-name.service`
- Purpose: tests `SystemCallErrorNumber` by name.
- Key config: blocks `uname` syscall (`SystemCallFilter=~uname`) and expects errno `EACCES` (exit code from Python).
- Dependencies/integration: seccomp support + Python runtime.
- Risks/study: maps errno name to numeric; subject to seccomp availability.

### `exec-systemcallerrornumber-number.service`
- Purpose: tests `SystemCallErrorNumber` by numeric value.
- Key config: blocked `uname` should yield errno `255`.
- Dependencies/integration: seccomp + Python.
- Risks/study: numeric errno portability concerns.

### `exec-systemcallfilter-failing.service`
- Purpose: negative test for contradictory/repeated `SystemCallFilter=` setup.
- Key config: mix of allow/deny for `ioperm`; command should not execute successfully.
- Dependencies/integration: seccomp filter composition.
- Risks/study: ensures parser/filter builder handles conflicting rules safely.

### `exec-systemcallfilter-failing2.service`
- Purpose: negative parser/validation test with invalid token `DONOTEXIST`.
- Key config: denylist includes core syscalls and unknown name.
- Dependencies/integration: syscall name resolver and seccomp compile path.
- Risks/study: expected failure mode should be deterministic and safe.

### `exec-systemcallfilter-failing3.service`
- Purpose: same as failing2 with explicit `SystemCallArchitectures=native`.
- Key config: adds arch constraint in filter build.
- Dependencies/integration: arch-specific seccomp profile generation.
- Risks/study: catches arch-conditional validation bugs.

### `exec-systemcallfilter-nonewprivileges-bounding1.service`
- Purpose: tests capability bounding set behavior with `SystemCallFilter` under non-root user.
- Key config: expected bounding set exactly `cap_net_bind_service`.
- Dependencies/integration: seccomp/no_new_privs/capability interplay.
- Risks/study: security-sensitive interaction surface.

### `exec-systemcallfilter-nonewprivileges-bounding2.service`
- Purpose: similar bounding-set test with multiple caps.
- Key config: expected set `cap_setpcap,cap_net_bind_service,cap_sys_admin`.
- Dependencies/integration: capability serialization order in `capsh` output.
- Risks/study: strict string order matching can be fragile.

### `exec-systemcallfilter-nonewprivileges-protectclock.service`
- Purpose: ensures `NoNewPrivs` is not forced for `ProtectClock=yes` with non-root user.
- Key config: `/proc/self/status` `NoNewPrivs: 0`.
- Dependencies/integration: privilege model for sandbox features.
- Risks/study: policy-sensitive; good guard against over-hardening regressions.

### `exec-systemcallfilter-nonewprivileges.service`
- Purpose: ensures `NoNewPrivs` is not forced merely by `SystemCallFilter` for non-root user.
- Key config: expects `NoNewPrivs: 0`.
- Dependencies/integration: seccomp application path.
- Risks/study: documents current policy choice.

### `exec-systemcallfilter-not-failing.service`
- Purpose: positive filter composition test expected to allow execution.
- Key config: mixed deny/allow lines ultimately permit `echo`.
- Dependencies/integration: seccomp rule merge semantics.
- Risks/study: verifies nontrivial rule composition does not overblock.

### `exec-systemcallfilter-not-failing2.service`
- Purpose: tests reset semantics `SystemCallFilter=` empty.
- Key config: echo should run with no seccomp restrictions.
- Dependencies/integration: directive reset handling.
- Risks/study: ensures empty assignment clears prior state.

### `exec-systemcallfilter-not-failing3.service`
- Purpose: same reset test with `SystemCallArchitectures=native`.
- Key config: empty filter with arch set should still permit execution.
- Dependencies/integration: independent handling of arch vs filter directives.
- Risks/study: avoids stale filter state when list cleared.

### `exec-systemcallfilter-override-error-action.service`
- Purpose: tests per-syscall action override (`~uname:kill`) over global `SystemCallErrorNumber=EILSEQ`.
- Key config: specific kill action should take precedence.
- Dependencies/integration: seccomp action precedence logic.
- Risks/study: critical for policy predictability.

### `exec-systemcallfilter-override-error-action2.service`
- Purpose: inverse precedence test: per-syscall errno override over global kill action.
- Key config: `~uname:EILSEQ` should override `SystemCallErrorNumber=kill`.
- Dependencies/integration: same precedence system.
- Risks/study: paired with previous for bidirectional coverage.

### `exec-systemcallfilter-system-user-nfsnobody.service`
- Purpose: positive syscall filter composition test in system mode with `User=nfsnobody`.
- Key config: same mixed filter set as non-failing baseline.
- Dependencies/integration: seccomp with dropped privileges.
- Risks/study: identity switch should not break filter behavior.

### `exec-systemcallfilter-system-user-nobody.service`
- Purpose: same as above for `User=nobody`.
- Key config: echo should succeed under composed filter.
- Dependencies/integration: NSS user resolution + seccomp.
- Risks/study: portability around account presence.

### `exec-systemcallfilter-system-user.service`
- Purpose: same as above for `User=daemon`.
- Key config: composed filter should still allow command.
- Dependencies/integration: identity + seccomp integration.
- Risks/study: checks consistency across service users.

### `exec-systemcallfilter-with-errno-in-allow-list.service`
- Purpose: regression for issue #18916 (errno action in allowlist context).
- Key config: `@system-service` plus `~uname:EILSEQ`, global errno `EACCES`; syscall-specific errno should apply.
- Dependencies/integration: filter-set layering with builtin syscall groups.
- Risks/study: subtle precedence/merge edge case.

### `exec-systemcallfilter-with-errno-multi.service`
- Purpose: regression for multi-errno updates on same syscall (issue #9939/#9942).
- Key config: `~uname:ENOENT uname:EILSEQ` with global `EACCES`.
- Dependencies/integration: parser/update semantics for repeated syscall entries.
- Risks/study: ensures last effective action/errno logic is correct.

### `exec-systemcallfilter-with-errno-name.service`
- Purpose: tests per-syscall errno by symbolic name.
- Key config: `~uname:EILSEQ` over global `EACCES`.
- Dependencies/integration: errno-name resolution.
- Risks/study: validates named errno parsing path.

### `exec-systemcallfilter-with-errno-number.service`
- Purpose: tests per-syscall errno by numeric literal.
- Key config: `~uname:255` over global `EACCES`.
- Dependencies/integration: numeric errno parsing.
- Risks/study: portability if errno 255 is nonstandard.

### `exec-systemcallfilter-writing-handoff-timestamp.service`
- Purpose: regression test for issue #33299.
- Key config: deny `@network-io` and `write`, set error action `ENOSYS`, run `true`.
- Dependencies/integration: seccomp rules affecting minimal command path.
- Risks/study: likely guards against internal metadata write/syscall interactions.

### `exec-temporaryfilesystem-options.service`
- Purpose: tests `TemporaryFileSystem=` mount-option handling.
- Key config: `/var` tmpfs with `ro,mode=0700,nostrictatime`; validates mount flags via `/proc/self/mountinfo` awk checks.
- Dependencies/integration: mount namespace + tmpfs option serialization.
- Risks/study: mountinfo field parsing can vary; strict regex assumptions.

### `exec-temporaryfilesystem-ro.service`
- Purpose: tests read-only tmpfs on `/var` with rw/ro bind subpaths.
- Key config: `/var` mostly empty and ro; cannot write `/var`; can write via rw bind and read via ro bind; ro bind blocks write.
- Dependencies/integration: tmpfs mount + bind/bind-ro layering.
- Risks/study: strong coverage of path-level mutability semantics.

### `exec-temporaryfilesystem-rw.service`
- Purpose: tests writable tmpfs on `/var` plus bind path interplay.
- Key config: `/var` writable and empty baseline; rw bind write reflected in ro bind read; ro bind write denied.
- Dependencies/integration: same as above without ro mount.
- Risks/study: paired with ro variant for differential behavior.

### `exec-temporaryfilesystem-usr.service`
- Purpose: tests ro tmpfs on `/usr` with selective read-only bind passthrough.
- Key config: `/usr` contains only bound essentials (`lib/lib64/bin/sbin`), writes under `/usr` denied.
- Dependencies/integration: `TemporaryFileSystem=/usr:ro`, `BindReadOnlyPaths`.
- Risks/study: distro layout differences (`/usr/lib64` optional) handled partially by `-` prefix.

### `exec-umask-0177.service`
- Purpose: verifies explicit `UMask=0177`.
- Key config: created file mode should be `600`.
- Dependencies/integration: file creation in private `/tmp`.
- Risks/study: straightforward permission baseline.

### `exec-umask-default.service`
- Purpose: verifies default umask behavior.
- Key config: file mode expected `644`.
- Dependencies/integration: inherited/default manager umask.
- Risks/study: catches accidental default-umask changes.

### `exec-umask-namespace.service`
- Purpose: regression/smoke test for `UMask` with namespacing features combined.
- Key config: non-root uid/gid, `TemporaryFileSystem=/tmp:ro`, bind mount into `/tmp/subdir/subsub`, `UMask=0007`.
- Dependencies/integration: path setup must already exist; command only lists directory.
- Risks/study: test is indirect; mostly checks no failure in complex setup path.

### `exec-unsetenvironment.service`
- Purpose: tests selective `UnsetEnvironment=` semantics (by key and key=value match).
- Key config: unsets `QUUX` exact match and `VAR4` by name; keeps `VAR3` since value mismatch; removes key containing `%` pattern (`X%b=%U`) when matched.
- Dependencies/integration: env matching rules + specifier expansion in unset entries.
- Risks/study: good edge-case coverage for conditional unsetting.

### `exec-user-nfsnobody.service`
- Purpose: verifies `User=nfsnobody`.
- Key config: `$USER` must be `nfsnobody`.
- Dependencies/integration: user account resolution.
- Risks/study: account portability issue.

### `exec-user-nobody.service`
- Purpose: verifies `User=nobody`.
- Key config: `$USER` equals `nobody`.
- Dependencies/integration: account availability.
- Risks/study: distro variability.

### `exec-user.service`
- Purpose: baseline `User=daemon` execution identity test.
- Key config: `$USER=daemon`.
- Dependencies/integration: account exists.
- Risks/study: simple identity switch sanity check.

### `exec-workingdirectory-trailing-dot.service`
- Purpose: tests `WorkingDirectory` path normalization with redundant slashes/dots/trailing dot.
- Key config: expected `PWD=/tmp/test-exec_workingdirectory`.
- Dependencies/integration: canonicalization logic in manager.
- Risks/study: catches path-normalization regressions.

### `exec-workingdirectory.service`
- Purpose: baseline `WorkingDirectory=` behavior.
- Key config: `PWD` must equal configured directory.
- Dependencies/integration: target directory fixture presence.
- Risks/study: foundational exec setup check.

