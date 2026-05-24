# Research: sources/base-system/openssh-portable/serverloop.h

Source group: `group-004265-39c126d7bd2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/scp.c`
- **Purpose**: Implements `scp` client/server behavior, supporting both legacy SCP protocol (`MODE_SCP`) and SFTP-backed transfer mode (`MODE_SFTP`, default in `main`), including local↔remote and remote↔remote copy paths.
- **Important symbols/config**:
  - Transport/process control: `do_cmd`, `do_cmd2`, `do_local_cmd`, `killchild`, `cleanup_exit`, `do_cmd_pid/do_cmd_pid2`.
  - Mode/path routing: `toremote`, `tolocal`, `throughlocal`, `MODE_SCP`/`MODE_SFTP`, `-3`/`-R`.
  - SCP protocol engine: `source`, `sink`, `rsource`, `response`, `run_err`, `note_err`.
  - SFTP engine: `do_sftp_connect`, `source_sftp`, `sink_sftp`, `throughlocal_sftp`, `prepare_remote_path`.
  - Safety/UX knobs: `Tflag` (filename checks), `pflag`, `iamrecursive`, `limit_kbps` + `bwlimit`, progress meter (`scpio`), `-X buffer/nrequests`.
  - Pattern filtering: brace expansion helpers (`find_brace`, `brace_expand*`) used to constrain incoming sink filenames.
- **Dependencies**: heavy coupling to OpenSSH utility/runtime libs (`atomicio`, `progressmeter`, `misc`, `sftp-client`, `ssh` packet/process helpers), libc FS/process/signal/glob APIs.
- **Integration role**: User-facing file copy frontend; bridges CLI parsing, SSH subprocess orchestration, and either SCP wire protocol or SFTP client operations.
- **Risks**:
  - Protocol desync hazards in `sink`/`source` error paths; code explicitly distinguishes `run_err` vs `note_err` to mitigate this.
  - Remote path semantics differ between SCP/SFTP (notably globbing and `~user` expansion requirements).
  - Complex remote↔remote flows (`throughlocal` vs direct) can trigger reconnection overhead and tricky failure handling.
  - Security-sensitive filename validation depends on `Tflag`/pattern checks and strict parsing.
- **Study notes**: Trace `main -> toremote/tolocal -> {source,sink}` for SCP mode and `-> {source_sftp,sink_sftp}` for SFTP mode; then inspect `sftp-client.c` and `sftp-glob.c` for transfer semantics.

### `sources/base-system/openssh-portable/servconf.c`
- **Purpose**: Core `sshd_config` parser/normalizer/dumper for server options, including defaults, `Match` reprocessing, `Include` expansion, and final option materialization.
- **Important symbols/config**:
  - Lifecycle: `initialize_server_options`, `fill_default_server_options`, `assemble_algorithms`.
  - Parsing engine: `process_server_config_line_depth` (large opcode switch), `parse_token`, `keywords[]` table with allowed contexts.
  - Include/match flow: `parse_server_config_depth`, `parse_server_config`, `parse_server_match_config`, `match_cfg_line`, `parse_server_match_testspec`.
  - Listener resolution: queued `ListenAddress` via `queue_listen_addr` + delayed `process_queued_listen_addrs` and `add_one_listen_addr`.
  - Merge/copy: `copy_set_server_options`, `servconf_merge_subsystems`.
  - Observability: `dump_config` and helpers.
- **Dependencies**: `servconf.h` structures/macros; crypto/KEX/cipher/mac validators; addr/group/match helpers; sshbuf config storage; platform routing-domain support; glob.
- **Integration role**: Central policy compiler between static config text and runtime `ServerOptions`, including per-connection `Match` overlays pre-auth.
- **Risks**:
  - Parser complexity is high; many directives use first-set semantics while some append (comments flag this inconsistency).
  - `Include` + recursive depth requires strict bounds (`SERVCONF_MAX_DEPTH`); mis-handling could cause config ambiguity or DoS.
  - Conditional parsing relies on `activep`/flags state machine; subtle bugs can misapply global vs match-scoped directives.
  - Security-sensitive directives (forwarding/auth methods/command paths) are validated, but correctness depends on exhaustive handler logic.
- **Study notes**: Read in phases: (1) defaults, (2) keyword table, (3) switch handlers for auth/forwarding/include/match, (4) `copy_set_server_options` to see what can change at match time.

### `sources/base-system/openssh-portable/servconf.h`
- **Purpose**: Declares server configuration model (`ServerOptions`), match/include metadata, constants, and parser/dumper APIs used across `sshd`.
- **Important symbols/config**:
  - Policy enums/macros: `PERMIT_*`, `IGNORE_RHOSTS_*`, `PUBKEYAUTH_*`, per-source penalty overflow modes.
  - Data model: large `ServerOptions` struct (auth, forwarding, crypto lists, rate limits, per-source penalties, subsystem/env rules, paths).
  - Match input model: `struct connection_info`.
  - Include cache model: `struct include_item` + `include_list`.
  - Copy contract macro: `COPY_MATCH_STRING_OPTS()` defines which string/array fields propagate from Match config.
- **Dependencies**: relies on other headers for `ForwardOptions`, `SyslogFacility`, `LogLevel`, `sshbuf`, queue macros.
- **Integration role**: Shared ABI-like contract between parser (`servconf.c`) and server runtime/auth/session components that consume options.
- **Risks**:
  - Field growth and macro-based copy logic can drift; missing a new field in copy/default paths can create silent config bugs.
  - Mixed sentinel conventions (`-1`, `NULL`, special strings like `"none"`) require strict consistency.
- **Study notes**: When auditing config behavior, always cross-check `ServerOptions` fields against initialization, fill-default, parse handler, and copy/merge paths.

### `sources/base-system/openssh-portable/serverloop.c`
- **Purpose**: Implements SSH2 server interactive event loop: poll-driven packet/channel IO, session child lifecycle, keepalive/rekey timeout handling, and channel/global request dispatch.
- **Important symbols/config**:
  - Main loop: `server_loop2`, `wait_until_can_do_something`, `process_input`, `process_output`, `collect_children`.
  - Signals/state: `sigchld_handler`, `siginfo_handler`, `child_terminated`, `siginfo_received`.
  - Keepalive/timeouts: `client_alive_check`, `options.client_alive_interval/count_max`, `unused_connection_timeout`.
  - Request handlers: `server_input_channel_open`, `server_input_channel_req`, `server_input_global_request`.
  - Forwarding/tunnels: `server_request_direct_tcpip`, `server_request_direct_streamlocal`, `server_request_tun`.
  - Host key proof ext: `server_input_hostkeys_prove`.
  - Dispatch wiring: `server_init_dispatch`.
- **Dependencies**: packet/dispatch/channel/session subsystems; auth context (`the_authctxt`, `auth_opts`); KEX/hostkey signing callbacks; server `options`.
- **Integration role**: Runtime control plane after auth/session setup; enforces forwarding and session policies from `ServerOptions` during connection lifetime.
- **Risks**:
  - Race/ordering sensitivity around signals + `ppoll` + child reap.
  - Policy gates for forwarding depend on both global options and per-auth opts; mismerge elsewhere can expose forwarding unexpectedly.
  - Global request parsing has many branches; malformed packets or partial validation are security-critical.
- **Study notes**: Follow `server_init_dispatch` map first, then inspect each handler branch; correlate forwarding checks with `servconf` directives (`Allow*Forwarding`, `DisableForwarding`, `PermitOpen/Listen`).

### `sources/base-system/openssh-portable/serverloop.h`
- **Purpose**: Minimal public interface for server interactive loop.
- **Important symbols/config**: `server_loop2(struct ssh *, Authctxt *)`.
- **Dependencies**: forward declarations for `struct ssh` and `Authctxt` type usage.
- **Integration role**: Entry point used by server/session code to hand control to the SSH2 channel/event loop.
- **Risks**: Interface is tiny; most risk is hidden in `serverloop.c` implementation and external global state dependencies.
- **Study notes**: Treat as boundary header; real behavior is entirely in `serverloop.c` plus channel/session subsystems.

