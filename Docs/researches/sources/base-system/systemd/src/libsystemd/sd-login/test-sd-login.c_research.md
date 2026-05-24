# Research: sources/base-system/systemd/src/libsystemd/sd-login/test-sd-login.c

Source group: `group-008712-8a06b91d9e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/libsystemd/sd-login/sd-login.c`

**Purpose**
- Implements most public `sd-login` query APIs for process/session/seat/user/machine metadata and monitor notifications.
- Bridges callers to cgroup/logind runtime state primarily via `/run/systemd/{sessions,seats,users,machines}` and cgroup helpers.

**Important Symbols / Configuration**
- PID-based getters: `sd_pid_get_*` (`session`, `unit`, `user_unit`, `machine_name`, `slice`, `user_slice`, `owner_uid`, `cgroup`).
- pidfd-based race-hardened wrappers: `sd_pidfd_get_*` (resolve pid, query, then `pidfd_verify_pid()`).
- Peer/socket identity getters: `sd_peer_get_*` using `getpeerpidref()`/`getpeercred()`.
- File path helpers: `file_of_uid()`, `file_of_seat()`, `file_of_session()`.
- Session/user/seat/machine APIs: `sd_uid_get_*`, `sd_session_get_*`, `sd_seat_get_*`, `sd_get_*`, `sd_machine_get_*`.
- Monitor API: `sd_login_monitor_new/unref/flush/get_fd/get_events/get_timeout`; inotify watches `/run/systemd/*`.
- Error shaping is deliberate: several internal `-ENXIO`/`-ENOMEDIUM` are normalized to public-facing `-ENODATA` for some calls.
- Root cgroup normalization: internal empty path converted to `"/"` for public API.

**Dependencies**
- Internal systemd utility layers: `cgroup-util`, `env-file`, `parse-util`, `pidfd-util`, `pidref`, `socket-util`, `strv`, `dirent-util`, etc.
- Kernel/userland facilities: inotify, poll semantics, UNIX peer creds, `/run/systemd/*` runtime files.

**Integration Role**
- Core libsystemd façade consumed by apps/tools needing login/session context without speaking logind D-Bus directly.
- Converts low-level runtime representation into stable C API semantics and standardized errno behavior.

**Risks / Edge Cases**
- Heavy dependence on runtime state freshness in `/run/systemd`; absent logind/runtime dirs return `-ENOENT`/`-ENXIO` paths.
- Data consistency assumptions in flat files (e.g., `SESSIONS`/`UIDS` count mismatch returns `-EUCLEAN`).
- API behavior varies by field presence: some missing values are `-ENODATA`, others `-EIO`/`-ENXIO`.
- `sd_seat_can_multi_session()` is hardcoded `true` (deprecated semantics preserved, not dynamic capability detection).
- Monitor handle uses pointer/int cast trick (`MONITOR_TO_FD`), safe here but non-obvious ABI idiom.

**Study Notes**
- Track the errno contract comments at top; they explain intended public behavior.
- Compare `session_get_string()` pattern with specialized parsers (`parse_uid`, `parse_boolean`, `safe_atou64`) to understand field-type handling.
- pidfd wrappers are a key anti-TOCTOU pattern worth reusing elsewhere.

---

### `sources/base-system/systemd/src/libsystemd/sd-login/test-login.c`

**Purpose**
- Live-system integration test for `sd-login` APIs, including PID, pidfd, peer, user/session/seat enumeration, machine listing, and monitor wakeups.

**Important Symbols / Configuration**
- `TEST(login)`: broad functional sweep, tolerant of expected runtime-dependent errors (`-ENODATA`, `-ENXIO`, `-ENOMEDIUM`).
- `TEST(monitor)`: optional interactive monitor test gated by `-m`, polls monitor FD and flushes events.
- `intro()`: skips suite when cgroup v2 unavailable (`cg_is_available()`).
- Helper `format_uids()` formats UID arrays for logging.

**Dependencies**
- Depends on running host state (logind, cgroup v2 mount, existing sessions/seats/users/machines).
- Uses systemd test infra (`tests.h`, `DEFINE_TEST_MAIN_WITH_INTRO`) and many libsystemd utility helpers.

**Integration Role**
- Regression coverage for public API behavior and return code expectations in realistic environments.
- Includes targeted regression assertion for issue reference (`systemd/systemd#39949`) ensuring `unit` and `user_unit` are not spuriously identical.

**Risks / Edge Cases**
- Environment-sensitive outcomes can vary across CI/containers; test allows multiple acceptable errno values.
- Some checks are skipped or softened when logind/session context is unavailable.
- Monitor test requires manual trigger mode and external activity to wake repeatedly.

**Study Notes**
- This file is a practical map of “expected error tolerances” for consumers of `sd-login`.
- The assertions around count-returning APIs (`sd_get_*`, `sd_uid_get_*`, `sd_seat_get_sessions`) show intended return-value conventions.

---

### `sources/base-system/systemd/src/libsystemd/sd-login/test-sd-login.c`

**Purpose**
- Small command-style test utility to print selected `sd_pid_get_*` results for a PID, or all fields by default.

**Important Symbols / Configuration**
- CLI args: `test-sd-login [VERB|all [PID]]`.
- `print_info()` dispatches verbs: `session`, `unit`, `user_unit`, `machine_name`, `slice`, `user_slice`, `owner_uid`, `cgroup`.
- `RET_GATHER` accumulates overall result without stopping per-verb output.
- In automated suite mode (no args), errors are constrained to expected set (`0`, `-ENODATA`, `-ENOENT`).

**Dependencies**
- Public `sd-login` API plus logging/parse utilities (`parse_pid`, `STRERROR`, `main-func` scaffolding).

**Integration Role**
- Lightweight smoke/diagnostic tool for manual and automated validation of pid metadata getters.

**Risks / Edge Cases**
- Output and return codes are host-context dependent (session/cgroup availability).
- Unknown verb handling is strict `-EINVAL`.

**Study Notes**
- Useful minimal repro harness when debugging one specific getter; easier than the larger `test-login.c`.
- Demonstrates intended consumer pattern: query, log human-readable error/string, continue gathering results.

