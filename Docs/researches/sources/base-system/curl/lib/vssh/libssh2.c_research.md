# Research: sources/base-system/curl/lib/vssh/libssh2.c

Source group: `group-001351-e49aef9e1fe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/vssh/libssh.c`

- **Purpose**: libcurl SSH backend using **libssh** for `scp://` and `sftp://`; implements connect/auth/transfer/disconnect as a non-blocking state machine keyed by `sshstate`.
- **Important symbols/config**:  
  `myssh_statemachine`, `myssh_connect`, `myssh_do_it`, `myssh_pollset`; host verification via `myssh_is_known`; auth chain (`*_AUTH_*` states) supports public key, GSSAPI, keyboard-interactive, password; transfer states cover upload/download/readdir/quote; resume/append behavior in `myssh_in_UPLOAD_INIT`; `CURL_PATH_MAX`, `SSH_STRING_FREE_CHAR`, `SSH_S_IF*` compatibility macros.
- **Dependencies**: libssh session/SFTP/SCP APIs, curl core (`Curl_xfer_setup_*`, progress/timers, callbacks, connection metadata), parsing utilities (`Curl_getworkingpath`, `Curl_get_pathname`, `Curl_ssh_range` from `vssh.c`).
- **Integration role**: Exposes `Curl_protocol_scp` and `Curl_protocol_sftp` vtables; selected at build time under `USE_LIBSSH`; cooperates with multi interface through wait-direction mapping (`ssh_get_poll_flags` -> `REQ_IO_*`).
- **Risks**:  
  Resource-lifetime complexity across many states; mixed allocators (libssh returns memory freed with `free()` in specific spots); host-key policy depends on options/callback correctness; directory-creation mutates path temporarily; many error paths set `actualcode`/`nextstate` and are easy to regress.
- **Study notes**:  
  Trace the main flow as `SSH_INIT -> ... -> SSH_AUTH_DONE -> (SFTP_INIT/SCP_TRANS_INIT) -> ... -> CLOSE/SHUTDOWN`; compare quote-command handlers and readdir symlink handling with libssh2 backend for behavior parity.

## `sources/base-system/curl/lib/vssh/libssh2.c`

- **Purpose**: Alternative SSH backend using **libssh2** with equivalent SCP/SFTP features and state model, including proxy/TLS callback bridging.
- **Important symbols/config**:  
  `ssh_statemachine`, `ssh_connect`, `ssh_do`, `ssh_pollset`; host-key checks via `ssh_check_fingerprint`, `ssh_knownhost`, optional key-type forcing `ssh_force_knownhost_key_type`; auth pipeline includes publickey/password/agent/kbd-interactive; quote and transfer handlers (`sftp_quote`, `sftp_upload_init`, `sftp_download_stat`, readdir states); custom allocators for libssh2 (`my_libssh2_*`).
- **Dependencies**: libssh2 core, sftp, knownhost, agent APIs; curl transfer engine/progress/pollset; optional HTTPS proxy integration via `libssh2_session_callback_set*` and temporary recv/send swap.
- **Integration role**: Provides same protocol vtables (`Curl_protocol_scp`, `Curl_protocol_sftp`) under `USE_LIBSSH2`; handles attach-time rebind (`ssh_attach`) so reused connections point callback context to current easy handle.
- **Risks**:  
  Heavy `EAGAIN` choreography (must always refresh wait directions); known-host key-type forcing may fail on malformed entries/nonstandard host patterns; many fallback auth transitions can mask root auth cause; cleanup must tolerate partial teardown and nonblocking frees.
- **Study notes**:  
  Read alongside `libssh.c` to spot backend-specific behavior differences (agent support depth, proxy handling, cleanup model, error mapping granularity).

## `sources/base-system/curl/lib/vssh/ssh.h`

- **Purpose**: Shared SSH backend contract/header for both libssh/libssh2 implementations.
- **Important symbols/config**:  
  `sshstate` enum (authoritative state IDs/order), meta keys `CURL_META_SSH_EASY` / `CURL_META_SSH_CONN`, per-easy `struct SSHPROTO`, per-connection `struct ssh_conn`, backend-specific members behind `#ifdef USE_LIBSSH` or `USE_LIBSSH2`; state transition API `Curl_ssh_set_state` and macro `myssh_to`.
- **Dependencies**: pulls `urldata.h`, backend library headers conditionally, protocol exports `Curl_protocol_scp`/`Curl_protocol_sftp`.
- **Integration role**: Defines the shared ABI between generic vssh helpers and concrete backend state machines; compile-time gates enforce minimum lib versions.
- **Risks**:  
  Struct layout is highly conditional; any enum reorder breaks debug-name sync and switch logic; shared fields (`nextstate`, `quote_*`, `waitfor`) are central and fragile if semantics diverge between backends.
- **Study notes**:  
  Keep this file open while reading backend state switches; it is the map for legal transitions and data ownership boundaries.

## `sources/base-system/curl/lib/vssh/vssh.c`

- **Purpose**: Backend-agnostic SSH helpers: state-name tracing, path parsing/normalization, and range parsing for SFTP downloads.
- **Important symbols/config**:  
  `Curl_ssh_statename` (debug string table), `Curl_ssh_set_state` (single transition point), `Curl_getworkingpath` (`/~/` semantics differ for SCP vs SFTP), `Curl_get_pathname` (quote-aware argument parser for SFTP quote commands), `Curl_ssh_range` (validates `from-to`/suffix ranges).
- **Dependencies**: curl string/dynbuf/parsing helpers (`curlx_str_*`, `Curl_urldecode`), `failf`, protocol bits from `conn->scheme`.
- **Integration role**: Shared utility layer used by both backends to keep command parsing and range logic consistent.
- **Risks**:  
  Path handling has protocol-specific special cases that are easy to mis-handle; parser rejects malformed escapes/quotes and drives quote-command failures; large-path safeguards rely on arbitrary caps (`MAX_SSHPATH_LEN`, `MAX_PATHLENGTH`).
- **Study notes**:  
  Useful to understand user-visible behavior for `quote` commands and range requests before digging into backend-specific transfer code.

## `sources/base-system/curl/lib/vssh/vssh.h`

- **Purpose**: Public internal header for shared vssh helper function declarations.
- **Important symbols/config**:  
  Declares `Curl_getworkingpath`, `Curl_get_pathname`, `Curl_ssh_range`; only active under `USE_SSH`.
- **Dependencies**: `curl_setup.h`, `urldata.h`.
- **Integration role**: Lightweight interface consumed by both `libssh.c` and `libssh2.c` to avoid duplicated parsing/range code.
- **Risks**:  
  Minimal by itself; mismatch between declarations and shared implementation would impact both backends immediately.
- **Study notes**:  
  Treat as the stable helper API boundary for vssh-common logic.

