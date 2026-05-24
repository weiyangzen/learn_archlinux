# Research: sources/base-system/curl/tests/requirements.txt

Source group: `group-001374-e0cab6c63c1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/processhelp.pm`

- **Purpose**: Process lifecycle helper for the curl test harness: read PID files, detect liveness, terminate processes, and clean up protocol sockfilter helpers.
- **Important symbols/config**: `pidfromfile`, `pidexists`, `pidwait`, `processexists`, `killpid`, `killsockfilters`, `killallsockfilters`; Windows/Cygwin PID translation via `winpid_to_pid`; env toggles `CURL_TEST_NO_TASKKILL` and `CURL_TEST_NO_TASKKILL_TREE`.
- **Dependencies**: `Time::HiRes`, `pathhelp::os_is_win`, `serverhelp` PID filename helpers, `globalconfig::$dev_null`; optional `Win32::Process` + `Win32::Process::List`.
- **Integration role**: Shared utility used by server/test orchestration to safely tear down spawned daemons and remove stale pidfiles/locks.
- **Risks**: Mixed PID semantics on Cygwin/MSYS (`4194304` offset) are fragile; shelling out to `tasklist/taskkill/powershell` adds platform/toolchain dependency; duplicate `pidterm`/`pidkill` Windows branches are easy to drift.
- **Study notes**: Return conventions matter (`pidexists` may return negative for “exists differently”); `killpid` de-duplicates input PIDs and performs TERM→wait→KILL escalation.

## `sources/base-system/curl/tests/requirements.txt`

- **Purpose**: Python dependency pin for tests needing external tooling.
- **Important symbols/config**: `impacket==0.13.0` pinned exactly.
- **Dependencies**: Python package ecosystem (`pip`/venv workflows implied).
- **Integration role**: Ensures reproducible behavior for tests that rely on Impacket-based protocol/security functionality.
- **Risks**: Strict pin can age/security-drift; if upstream tests assume newer APIs, this pin can block.
- **Study notes**: Track where Impacket is imported in test scripts before changing this version.

## `sources/base-system/curl/tests/rtspserver.pl`

- **Purpose**: Thin launcher/wrapper for RTSP test server binary (`rtspd`), translating harness flags and defaults.
- **Important symbols/config**: CLI args `--pidfile --portfile --logfile --logdir --srcdir --ipv4/6 --port --id --verbose`; defaults `port=8990`, `proto='rtsp'`; final `exec("...rtspd ...")`.
- **Dependencies**: `serverhelp::{server_pidfilename,server_logfilename,server_exe}`.
- **Integration role**: Provides consistent harness-style startup naming/logging for RTSP server instances.
- **Risks**: Manual argv parsing is permissive and only warns on unknown flags; `$portfile` is interpolated even if undefined.
- **Study notes**: This script does not implement server logic; debugging RTSP behavior should focus on `rtspd` plus generated paths/flags.

## `sources/base-system/curl/tests/runner.pm`

- **Purpose**: Core per-test execution engine with optional multiprocess isolation and IPC between controller and runner.
- **Important symbols/config**: `runner_init`, async call pair `runnerac_*`/`runnerar`, IPC machinery `controlleripccall` + `ipcrecv` (`Storable::freeze/thaw`), test pipeline steps `runner_test_preprocess` and `runner_test_run`, heavy helpers (`singletest_*`, `prepro`, `torture`).
- **Dependencies**: `servers`, `getpart`, `globalconfig`, `testutil`, `valgrind`, `memanalyzer`, `pathhelp`, `POSIX`, `Time::HiRes`, `Storable`, `B`.
- **Integration role**: Executes one test’s lifecycle: server prep, test file preprocessing, environment setup, command execution, cleanup/lock waiting, postcheck; abstracts same API for single-process and multiprocess modes.
- **Risks**: IPC uses length-prefixed writes with size guard (`<1000`) and can fail hard on larger payloads; dynamic `eval`-based transforms and shell command composition increase failure/injection surface; state depends on global mutable config/env.
- **Study notes**: Understand the 2-phase split (`preprocess` vs `run`) and return code semantics (`-2` permanent infra issue, `-1` skippable/expected failure paths, `0` success).

## `sources/base-system/curl/tests/runtests.pl`

- **Purpose**: Top-level test harness orchestrator: parses CLI, discovers/selects tests, manages runners, performs verification, aggregates results, and reports to CI backends.
- **Important symbols/config**: massive option parser (`-j`, `-t`, `--retry`, `-R`, `-E`, etc.); runner state machine (`singletest` with `ST_*` states); verification pipeline (`singletest_check`); feature detection (`checksystemfeatures`); CI hooks (`azure_*`, `appveyor_*`).
- **Dependencies**: `runner.pm`, `servers`, `getpart`, `testutil`, `valgrind`, `memanalyzer`, `serverhelp`, `pathhelp`, plus CI modules.
- **Integration role**: Central controller coordinating all test execution, parallel scheduling, result validation (stdout/stderr/protocol/data/upload/dns/exitcode/mem/valgrind), skip/ignore policy, and final exit status.
- **Risks**: High complexity and global mutable state make behavior coupling subtle; many shell-outs and `eval` transforms (`strip` rules) can be brittle; parallel mode has race-sensitive logging/runner-death handling.
- **Study notes**: For debugging, follow flow in order: selection (`singletest_shouldrun`) → async execution (`runnerac_*`) → verification (`singletest_check`) → summary/exit logic.

## `sources/base-system/curl/tests/secureserver.pl`

- **Purpose**: TLS wrapper server for harness protocols (`https/ftps/pop3s/imaps/smtps`) using stunnel in front of plain test servers.
- **Important symbols/config**: detects stunnel version/features (`-version`/`-V`), builds different launch paths for `<4.0` vs `>=4.0`; generates stunnel config (`cert`, `CAfile`, `verifyChain`, `fips`, `accept/connect`, socket options); `--mtls` toggles client cert verification.
- **Dependencies**: `serverhelp` filename helpers, `pathhelp` path conversion, `Cwd`, `File::Basename`, external `stunnel`/`tstunnel`.
- **Integration role**: Provides secure transport layer for existing non-TLS harness servers, with pid/log/config file management.
- **Risks**: Heavy platform/version branching; Windows `tstunnel` path handling and fake pidfile behavior can diverge from Unix expectations; generated config cleanup depends on signal/exit paths.
- **Study notes**: Start by checking computed `cmd`, generated config file, and stunnel version parsing when secure tests fail.

## `sources/base-system/curl/tests/serverhelp.pm`

- **Purpose**: Shared naming/path utility module for test servers and related artifacts.
- **Important symbols/config**: server identity helpers `serverfactors`, `servername_str/id/canon`; file path builders (`server_pidfilename`, `server_logfilename`, `server_inputfilename`, etc.); sockfilter-specific filename helpers; executable builders `server_exe` and `server_exe_args`.
- **Dependencies**: `globalconfig`, `pathhelp::exe_ext`, `testutil::exerunner`, `Time::HiRes`.
- **Integration role**: Canonical source of server IDs and file naming conventions used across launcher scripts, runner, and process cleanup code.
- **Risks**: Strict regex/protocol validation can `die` on unexpected identifiers; naming transformations (`-` and `/` replacement) are contract-critical and easy to break if changed.
- **Study notes**: Treat `servername_canon` format as stable ABI for harness file layout; many modules assume these exact filename suffixes.

