# Research: sources/base-system/openssh-portable/sftp-server-main.c

Source group: `group-004266-d68a4227e3bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/session.c`
- **Purpose:** Core SSH server session lifecycle: post-auth setup, channel request handling (`shell/exec/subsystem/pty/x11/env/signal`), child process spawn, environment construction, PTY/X11/agent forwarding cleanup.
- **Important symbols/config:** `Session` pool globals (`sessions`, `sessions_nalloc`), `do_authenticated()`, `do_exec*()`, `do_child()`, `do_setup_env()`, `session_input_channel_req()`, `session_close_*()`, `auth_sock_name`, `auth_info_file`, `original_command`; config gates via `options.*` and `auth_opts.*` (forwarding, pty, user env, chroot, forced command, PAM, X11, etc.).
- **Dependencies:** `channels.*`, `packet/sshpkt`, `servconf`/`ServerOptions`, auth/auth-options, monitor wrappers (`mm_*`), PTY helpers, PAM/GSS/KRB conditionals, `sftp_server_main()` for internal-sftp.
- **Integration role:** Main bridge between authenticated SSH transport and per-session OS process execution; enforces policy before handing execution to shell/command/subsystem.
- **Risks:** Complex privilege transitions (`temporarily_use_uid`, chroot + uid/gid changes), many platform conditionals, environment injection surface (`AcceptEnv`, `PermitUserEnvironment`), cleanup ordering bugs can leak PTYs/sockets, forced-command/subsystem signal restrictions are security-critical.
- **Study notes:** Trace path `session_open -> session_input_channel_req -> do_exec -> do_child`; map each `options` flag to branch behavior; verify cleanup idempotency (`do_cleanup`, static guards, monitor vs child).

## `sources/base-system/openssh-portable/session.h`
- **Purpose:** Public session interface and `Session` struct definition for sshd-side modules.
- **Important symbols/config:** `struct Session` fields for tty/x11/env/subsystem/channel/pid/auth context; exported APIs like `session_open`, `session_close_by_pid`, `session_input_channel_req`, `do_authenticated`, `do_setusercontext`.
- **Dependencies:** Depends on `Authctxt`, `Channel`, `struct passwd`, `struct ssh` types from other headers.
- **Integration role:** Contract between server loop/channel layer and session engine.
- **Risks:** Struct is mutable/shared across lifecycle; incorrect field invariants (`ttyfd`, `chanid`, `used`) can cascade into cleanup bugs.
- **Study notes:** Keep invariants table for key fields before/after `session_unused`, `do_exec`, `session_close`.

## `sources/base-system/openssh-portable/sftp-client.c`
- **Purpose:** Client-side SFTP protocol engine: init/version+extensions negotiation, remote FS ops, pipelined upload/download/crossload, recursive directory sync helpers.
- **Important symbols/config:** `struct sftp_conn` (`fd_in/out`, buffers, request depth, extension bits, bw limits), `sftp_init()`, `send_msg/get_msg`, `sftp_download/upload/crossload`, `SFTP_EXT_*` flags, defaults `DEFAULT_COPY_BUFLEN=32768`, `DEFAULT_NUM_REQUESTS=64`.
- **Dependencies:** `sshbuf`, `atomicio`, `progressmeter`, `bandwidth_limit`, `sftp-common` attrib codec, POSIX fs/syscalls.
- **Integration role:** Backend used by `sftp(1)` and related client tooling; abstracts packet encoding/decoding and high-throughput transfer behavior.
- **Risks:** Many `fatal()` paths (library abort semantics), request reordering/short-read complexity, resume correctness depends on contiguous ACK tracking, recursive ops + symlink handling can surprise users, extension fallback behavior must stay consistent.
- **Study notes:** Focus on transfer state machines (queue of `struct request`), extension negotiation impacts (`limits`, `copy-data`, `expand-path`, `users-groups-by-id`), and interrupt handling.

## `sources/base-system/openssh-portable/sftp-client.h`
- **Purpose:** Public API for SFTP client engine and transfer/stat structures.
- **Important symbols/config:** `SFTP_DIRENT`, `sftp_statvfs`, `sftp_limits`, print flags (`SFTP_QUIET/PRINT/PROGRESS_ONLY`), full function surface for CRUD/transfers/dir recursion/crossload/user-group lookup.
- **Dependencies:** Uses `Attrib` from `sftp-common.h` and opaque `struct sftp_conn`.
- **Integration role:** Header consumed by CLI/frontend modules (e.g., `sftp`, potentially `scp`) to drive protocol operations.
- **Risks:** API returns int status + internal fatal behaviors can be non-obvious; caller ownership of returned allocations (`char*`, dirent arrays) is critical.
- **Study notes:** Document ownership/lifetime expectations per API call before modifying callers.

## `sources/base-system/openssh-portable/sftp-common.c`
- **Purpose:** Shared SFTP helpers for attribute conversion/encoding and status-to-text formatting; long `ls -l` style formatter.
- **Important symbols/config:** `attrib_clear`, `stat_to_attrib`, `attrib_to_stat`, `decode_attrib`, `encode_attrib`, `fx2txt`, `ls_file`.
- **Dependencies:** `sshbuf`, libc stat/time/user/group utilities, `strmode`, `fmt_scaled`.
- **Integration role:** Used by both client and server to keep wire-format compatibility and readable listings.
- **Risks:** Wire decode must reject malformed extension counts; time/UID/GID truncation assumptions; formatting depends on local libc behavior.
- **Study notes:** Treat as protocol core utility; any field-level changes affect both ends.

## `sources/base-system/openssh-portable/sftp-common.h`
- **Purpose:** Shared definitions for SFTP attribute wire model and max message size.
- **Important symbols/config:** `SFTP_MAX_MSG_LENGTH` (256 KiB), `struct Attrib`, helper prototypes.
- **Dependencies:** `struct stat`, `sshbuf`.
- **Integration role:** Central contract for client/server attribute encoding and packet sizing assumptions.
- **Risks:** Changing `SFTP_MAX_MSG_LENGTH` or `Attrib` semantics has wide compatibility/perf impact.
- **Study notes:** Track all consumers of `SFTP_MAX_MSG_LENGTH` and `Attrib.flags` before protocol changes.

## `sources/base-system/openssh-portable/sftp-glob.c`
- **Purpose:** Remote glob implementation by adapting libc `glob()` with custom directory/stat callbacks over SFTP.
- **Important symbols/config:** `sftp_glob()`, callback shims `fudge_opendir/readdir/closedir/stat/lstat`, `cur.conn` singleton.
- **Dependencies:** `glob(3)` with `GLOB_ALTDIRFUNC`, `sftp_readdir/stat/lstat`.
- **Integration role:** Enables wildcard expansion in client commands against remote filesystem.
- **Risks:** Static global `cur` is not thread-safe/reentrant; dirent emulation quirks (`BROKEN_ONE_BYTE_DIRENT_D_NAME`, glibc inode expectations).
- **Study notes:** Verify behavior with `GLOB_NOCHECK|GLOB_MARK` path marking and with platform-specific dirent layouts.

## `sources/base-system/openssh-portable/sftp-realpath.c`
- **Purpose:** Portable fallback/canonicalization routine used by server side for resolving `.`/`..`/symlinks.
- **Important symbols/config:** `sftp_realpath(const char*, char*)`, `SYMLOOP_MAX`, PATH_MAX-bounded buffers.
- **Dependencies:** `lstat`, `readlink`, `getcwd`, path/string helpers.
- **Integration role:** Used by SFTP server realpath/expand operations where POSIX `realpath()` behavior is unsuitable/insufficient for target semantics.
- **Risks:** Fixed-size buffers and manual token logic are delicate; symlink loop and ENAMETOOLONG handling must stay correct.
- **Study notes:** Good candidate for targeted tests on edge paths (relative, trailing slash, missing final component, symlink chains).

## `sources/base-system/openssh-portable/sftp-server-main.c`
- **Purpose:** Thin executable entrypoint for standalone `sftp-server`.
- **Important symbols/config:** `main()`, `sanitise_stdfd()`, `getpwuid(getuid())`, delegates to `sftp_server_main()`, `cleanup_exit()` wrapper.
- **Dependencies:** `sftp_server_main` from `sftp-server.c`, passwd DB, logging helpers.
- **Integration role:** Process bootstrap only; real protocol logic lives elsewhere.
- **Risks:** Minimal; failure to resolve current uid aborts startup.
- **Study notes:** Mostly wiring; focus deeper study on `sftp-server.c`.

## `sources/base-system/openssh-portable/sftp-server.8`
- **Purpose:** Manpage for `sftp-server` subsystem behavior and operational flags.
- **Important symbols/config:** Options `-d/-e/-f/-l/-P/-p/-Q/-R/-u`; documents request allow/deny lists, read-only mode, chroot/logging considerations.
- **Dependencies:** References `sshd_config` `Subsystem`, `ChrootDirectory`, syslog socket requirements.
- **Integration role:** Operator-facing contract for how runtime flags map to protocol permissions and logging.
- **Risks:** Drift risk if code adds/removes requests/options but docs lag.
- **Study notes:** Keep synchronized with handler tables and `-Q requests` output in `sftp-server.c`.

## `sources/base-system/openssh-portable/sftp-server.c`
- **Purpose:** Full SFTP server implementation: packet loop, handle table, request dispatch, filesystem ops, extension support, policy gates.
- **Important symbols/config:** `handlers[]`, `extended_handlers[]`, `request_permitted()`, `readonly`, allow/deny lists, `Handle` allocator (`handle_new/close`), `process_*` request handlers, `sftp_server_main()` event loop.
- **Dependencies:** `sshbuf`, poll/read/write queues, `sftp-common`, path helpers, privilege/platform hooks (`platform_disable_tracing`, `platform_pledge_sftp_server`), env var `SSH_CONNECTION`.
- **Integration role:** Backend service for `Subsystem sftp`; speaks SFTP over stdin/stdout under sshd.
- **Risks:** Security-critical parsing and fs mutation logic; race-prone rename fallback path; manual handle management; extension permission/advertisement consistency; backpressure correctness in queue/poll loop.
- **Study notes:** Analyze in three layers: framing/parser (`process`), authorization (`request_permitted` + readonly/allow/deny), operation handlers (especially write/rename/copy-data/lsetstat).

## `sources/base-system/openssh-portable/sftp-usergroup.c`
- **Purpose:** Client-side cache and bulk lookup integration for mapping remote UID/GID to names via extension `users-groups-by-id@openssh.com`.
- **Important symbols/config:** RB trees `user_idname/group_idname`, `get_remote_user_groups_from_glob/dirents`, `lookup_and_record`, `ruser_name/rgroup_name`.
- **Dependencies:** `sftp_get_users_groups_by_id`, `glob_t` metadata, RB tree macros (`sys/tree.h`).
- **Integration role:** Improves remote listing readability/perf by avoiding repeated per-id lookups.
- **Risks:** Unbounded cache growth (explicit TODO comment), O(N²) duplicate checks in collectors for large listings.
- **Study notes:** If optimizing large directory listings, start here (bounded cache + better dedupe structure).

## `sources/base-system/openssh-portable/sftp-usergroup.h`
- **Purpose:** Public interface for remote uid/gid cache population and lookup.
- **Important symbols/config:** `get_remote_user_groups_from_glob`, `get_remote_user_groups_from_dirents`, `ruser_name`, `rgroup_name`.
- **Dependencies:** `struct sftp_conn`, `glob_t`, `SFTP_DIRENT`.
- **Integration role:** Shared entry points used by client UI/listing code.
- **Risks:** Header-only risk is low; behavior tied to cache lifecycle in `.c`.
- **Study notes:** Verify callers handle `NULL` names gracefully.

## `sources/base-system/openssh-portable/sftp.1`
- **Purpose:** User manual for `sftp` CLI options and interactive command semantics.
- **Important symbols/config:** Transfer tuning (`-B`, `-R`, `-X nrequests/buffer`), resume (`-a`), fsync (`-f`), recursion (`-r`), command behavior and failure rules in batch mode.
- **Dependencies:** Documents behavior tied to `ssh(1)` transport/options and server extension availability (`fsync`, `statvfs`, `copy-data`, `lsetstat`).
- **Integration role:** Primary UX contract for client features implemented in `sftp-client.c` and command frontend.
- **Risks:** Version skew with implementation defaults (buffer/request counts, supported commands/extensions) can mislead operators.
- **Study notes:** Cross-check defaults and extension notes against current `sftp-client.c`/frontend parser whenever changing transfer behavior.

