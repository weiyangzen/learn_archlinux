# Research: sources/base-system/sudo/plugins/sudoers/testsudoers_pwutil.c

Source group: `group-008327-a88b589fc5f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/sudoreplay.c`
- **Purpose:** CLI tool to replay sudo I/O logs in real time (or scaled time), plus list/search recorded sessions.
- **Important symbols/config:** `replay_closure` (event-loop state), `search_node` expression tree (`user`, `tty`, `command`, `fromdate`, `todate`, etc.), global replay knobs (`speed_factor`, `follow_mode`, `session_dir`), `iolog_files[]` filter map, terminal resize helpers (`xterm_get_size`, `xterm_set_size`).
- **Dependencies:** heavy use of sudo core libs: `sudo_event`, `sudo_iolog`, `sudo_eventlog`, terminal helpers (`sudo_term_raw`, `sudo_get_ttysize`), regex/date parsing, and iolog record parsing APIs.
- **Integration role:** operational tool for incident review/audit playback; consumes sudoers I/O log directory layout and timing/log metadata produced elsewhere in sudo.
- **Risks/study notes:** complex async state machine (delay/output/keyboard/signal callbacks); raw-terminal restoration paths are critical; follow-mode completeness is inferred from `timing` file writability; expression parser is permissive-prefix matching and recursive; there is subtle output-buffer edge-case risk around partial `writev` bookkeeping.

### `sources/base-system/sudo/plugins/sudoers/testsudoers.c`
- **Purpose:** standalone sudoers policy parser/evaluator test harness (parse stdin policy, query allow/deny/list/validate outcomes).
- **Important symbols/config:** `test_ctx` (`sudoers_context`), mode switching (`MODE_RUN`, `MODE_LIST`, `MODE_VALIDATE`, `MODE_CHECK`), runas setters (`set_runaspw`, `set_runasgr`), callbacks (`cb_lookup`, `cb_runas_default`), parse/dump helpers (`dump_sudoers`).
- **Dependencies:** sudoers parser/runtime internals (`gram`, `toke`, `parsed_policy`, defaults, NSS query flow), optional custom passwd/group/shell backends via `testsudoers_pwutil`.
- **Integration role:** developer/test utility to exercise policy semantics and formatted output without full sudo execution path.
- **Risks/study notes:** many global/test stubs and callbacks override normal behavior; not thread-safe; option interactions are strict (`-l/-L/-v` mutual constraints); useful as a map of end-to-end sudoers lookup flow.

### `sources/base-system/sudo/plugins/sudoers/testsudoers_pwutil.c`
- **Purpose:** builds generic `pwutil_impl.c` with `testsudoers_` symbol prefix for test harness-specific pw/gr lookups.
- **Important symbols/config:** `#define PWUTIL_PREFIX testsudoers` before including shared implementation.
- **Dependencies:** `pwutil_impl.c`, `tsgetgrpw.h`, `testsudoers_pwutil.h`.
- **Integration role:** avoids symbol collisions and plugs test passwd/group providers into sudo pwutil caching logic.
- **Risks/study notes:** include-based code generation pattern can obscure ownership/debugging unless you also read `pwutil_impl.c`.

### `sources/base-system/sudo/plugins/sudoers/testsudoers_pwutil.h`
- **Purpose:** declarations for test pwutil cache-item constructors and shell validation hooks.
- **Important symbols/config:** `testsudoers_make_pwitem`, `testsudoers_make_gritem`, gid/group-list builders, `testsudoers_valid_shell`.
- **Dependencies:** `grp.h`, `pwd.h`, `bool`, `config.h`.
- **Integration role:** contract between testsudoers harness and prefixed pwutil implementation.
- **Risks/study notes:** depends on shared `struct cache_item` ecosystem from pwutil internals (not defined here).

### `sources/base-system/sudo/plugins/sudoers/timeout.c`
- **Purpose:** parses sudoers timeout strings like `1d2h3m4s` or raw seconds into `int` seconds.
- **Important symbols/config:** `parse_timeout()`, suffix set `"dhms"`, overflow/`errno` handling.
- **Dependencies:** libc parsing plus sudo debug macros.
- **Integration role:** used by sudoers parser/config processing for command timeout semantics.
- **Risks/study notes:** suffix order is effectively constrained (`d`→`h`→`m`→`s`); malformed or overflow values return `-1` with `errno` set.

### `sources/base-system/sudo/plugins/sudoers/timestamp.c`
- **Purpose:** credential timestamp and lecture-state backend (open/lock/check/update/invalidate timestamp records; lecture/admin-flag file handling).
- **Important symbols/config:** `ts_cookie`, per-user timestamp file with multi-record format, `TS_LOCKEXCL` short lock + per-record lock strategy, `timestamp_status/update/remove`, `already_lectured`/`set_lectured`, `cb_timestampowner`.
- **Dependencies:** sudoers context/defaults/perms/logging APIs, file/dir secure-open helpers, record layout from `timestamp.h`, monotonic/realtime clocks, optional platform ioctls (`TIOCCHKVERAUTH`, etc.).
- **Integration role:** core auth-cache mechanism behind “recently authenticated” behavior and lecture/admin UX side effects.
- **Risks/study notes:** correctness relies on lock ordering and robust short-read/partial-write handling; migration/compat logic for old or corrupt records is defensive but complex; signal-interruptible locking uses global `got_signal` (process-global behavior).

### `sources/base-system/sudo/plugins/sudoers/timestamp.h`
- **Purpose:** public interface + on-disk/in-file record definitions for sudoers timestamp subsystem.
- **Important symbols/config:** status codes (`TS_CURRENT`, `TS_OLD`, etc.), record version/types/flags (`TS_VERSION`, `TS_GLOBAL`, `TS_TTY`, `TS_PPID`, `TS_LOCKEXCL`, `TS_DISABLED`, `TS_ANYUID`), `timestamp_entry_v1` and current `timestamp_entry`.
- **Dependencies:** `timespec`, `uid_t`, `pid_t`, sudoers context/passwd forward declarations.
- **Integration role:** ABI contract between timestamp implementation and callers in auth flow.
- **Risks/study notes:** struct layout compatibility is critical for record parsing; versioning path (`v1` vs current) must remain coherent.

### `sources/base-system/sudo/plugins/sudoers/timestr.c`
- **Purpose:** formats `time_t` into human-readable log timestamp strings.
- **Important symbols/config:** `get_timestr(time_t, int log_year)`; static `buf[128]`; format with/without year.
- **Dependencies:** `localtime_r`, `strftime`.
- **Integration role:** presentation helper used by session/listing output paths.
- **Risks/study notes:** static buffer is not thread-safe/reentrant across concurrent calls; function defensively checks `strftime` termination behavior.

