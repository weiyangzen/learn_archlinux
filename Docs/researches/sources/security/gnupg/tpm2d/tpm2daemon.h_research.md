# Research: sources/security/gnupg/tpm2d/tpm2daemon.h

Source group: `group-026514-648b3c6306b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tpm2d/Makefile.am`
- **Purpose**: Automake build definition for the `tpm2daemon` libexec binary.
- **Important symbols/config**:
  - `libexec_PROGRAMS = tpm2daemon`
  - `AM_CFLAGS` pulls in `LIBGCRYPT`, `KSBA`, `LIBASSUAN`, `NPTH`, `LIBTSS` flags.
  - `tpm2daemon_SOURCES` includes command handling, daemon main loop, TPM backend abstraction, and both TSS compatibility headers.
  - `tpm2daemon_LDADD` links common pthread helper and crypto/IPC/TSS stacks.
- **Dependencies**: GnuPG common libs plus TPM TSS, libassuan, libgcrypt, libksba, npth.
- **Integration role**: Declares tpm2d as a first-class GnuPG helper daemon in the build graph.
- **Risks**: Build/runtime portability depends on correct TSS flavor headers/libs and consistent `LIBTSS_*` configure detection.
- **Study notes**: Runtime backend selection is compile-time (`HAVE_INTEL_TSS` in headers), but both compatibility headers are shipped in source list.

## `sources/security/gnupg/tpm2d/command.c`
- **Purpose**: Assuan command server for TPM operations (`IMPORT`, `PKSIGN`, `PKDECRYPT`, `KILLTPM2D`).
- **Important symbols/config**:
  - Session-local struct `server_local_s` tracks assuan ctx, event signal, stop flag.
  - Size guards: `MAXLEN_PIN`, `MAXLEN_KEYDATA`, `MAXLEN_SETDATA`, `MAXLEN_CERTDATA`.
  - `pin_cb` issues `NEEDPIN` inquiry.
  - Command handlers:
    - `cmd_import` -> `tpm2_import_key`
    - `cmd_pksign` -> `tpm2_sign`
    - `cmd_pkdecrypt` -> `tpm2_rsa_decrypt` / `tpm2_ecc_decrypt`
  - `tpm2d_command_handler` runs accept/process loop and session lifecycle.
- **Dependencies**: libassuan IPC, GnuPG common helpers, TPM wrapper API (`tpm2.h`), libgcrypt S-expression handling.
- **Integration role**: Protocol bridge between gpg-agent side and TPM backend; this is the daemon’s exposed control plane.
- **Risks**:
  - PIN inquiry comment acknowledges non-secure-memory handling path.
  - Some inquiry payload size caps are fixed and may reject large future key/cert forms.
  - Global `session_list` manipulation is simple linked-list logic; correctness depends on threading model assumptions.
- **Study notes**: Good entry point for protocol understanding; command vocabulary and data flow are concentrated here.

## `sources/security/gnupg/tpm2d/ibm-tss.h`
- **Purpose**: Thin compatibility/shim layer mapping tpm2d expectations to IBM TSS API.
- **Important symbols/config**:
  - Includes IBM TSS headers via `TSSINCLUDE(...)`.
  - `tpm2_set_unique_tssdir` creates per-process `tss2.XXXXXX` runtime directory.
  - Wrappers for key TPM commands (`tpm2_CreatePrimary`, `tpm2_Load`, `tpm2_Import`, `tpm2_Sign`, etc.).
  - Handle helpers: `tpm2_handle_int/ext/mso`.
- **Dependencies**: IBM TPM2 TSS stack, libc env/filesystem functions, GnuPG logging/error codes.
- **Integration role**: Backend adapter used when `HAVE_INTEL_TSS` is not set.
- **Risks**:
  - `tpm2_dir` static global and mkdtemp directory lifecycle are not visibly cleaned here.
  - Some TSS property/setup failures are logged as non-fatal, which can hide degraded behavior.
- **Study notes**: Compare with `intel-tss.h` to see abstraction contract expected by `tpm2.c`.

## `sources/security/gnupg/tpm2d/intel-tss.h`
- **Purpose**: Compatibility layer for Intel/ESAPI-style TSS2, normalizing names/types/macros to tpm2d’s backend-neutral interface.
- **Important symbols/config**:
  - Large macro remap from `TPM2_*`/`ESYS_*` to generic `TPM_*` tokens.
  - Marshal/unmarshal adapter macros (`TSS_CONVERT_MARSHAL`, `TSS_CONVERT_UNMARSHAL`).
  - Hash mapping table `TSS_Hashes` (TPM alg -> libgcrypt hash + digest size).
  - Auth/session helpers: `intel_auth_helper`, `intel_sess_helper`.
  - Connection setup via `TSS_Create` with `TPM_INTERFACE_TYPE` / `SWTPM` environment handling.
- **Dependencies**: `tss2_esys`, `tss2_mu`, `tcti` loader, libgcrypt, GnuPG logging.
- **Integration role**: Primary API normalization layer enabling the same `tpm2.c` logic to run on ESAPI.
- **Risks**:
  - Environment-driven TCTI selection is intentionally minimal (“FIXME” noted), so deployments may need manual tuning.
  - Many wrappers allocate ESAPI outputs and free them; leaks/double-free risks are concentrated here if wrappers diverge.
  - Mixed naming and compatibility macros are dense; easy to introduce subtle type/handle mistakes.
- **Study notes**: This file is effectively the “portability firewall” for Intel stack differences.

## `sources/security/gnupg/tpm2d/tpm2.c`
- **Purpose**: Core TPM key material conversion/import/load/sign/decrypt logic used by command handlers.
- **Important symbols/config**:
  - Lifecycle: `tpm2_start`, `tpm2_end`, `tpm2_flush_handle`.
  - Parent-key setup: `tpm2_get_parent` creates an ECC restricted decrypt primary if needed.
  - Auth flow: `tpm2_pre_auth` / `tpm2_post_auth`, including passphrase truncation to nameAlg digest size (hardcoded SHA-256 assumptions in comments).
  - Shadow key format: `make_tpm2_shadow_info` and `parse_tpm2_shadow_info` store parent + marshaled pub/priv in canonical S-expression.
  - Key conversion: `sexp_to_tpm2_*` for RSA/ECC.
  - Crypto ops: `tpm2_import_key`, `tpm2_sign`, `tpm2_rsa_decrypt`, `tpm2_ecc_decrypt`.
- **Dependencies**: Backend-neutral TSS wrappers from `tpm2.h`, libgcrypt MPI/sexp/cipher/random APIs, GnuPG S-expression parser utilities.
- **Integration role**: Functional heart of tpm2d; isolates TPM protocol mechanics from Assuan command transport.
- **Risks**:
  - Passphrase truncation is silent except logs; user surprise/interoperability concerns.
  - Multiple fixed assumptions (digest-length -> hash mapping; uncompressed EC points; RSAES scheme).
  - Memory handling bug risk in `tpm2_sign`: checks `if (!r_sig)` instead of `if (!*r_sig)` after allocation attempt.
  - `symdef == TPM_ALG_NULL` path explicitly marked debug-only yet still present.
- **Study notes**: Most security-sensitive transformations are here; prioritize this file for audit and tests.

## `sources/security/gnupg/tpm2d/tpm2.h`
- **Purpose**: Public internal interface for TPM operations and backend selection.
- **Important symbols/config**:
  - Compile-time switch: `#ifdef HAVE_INTEL_TSS` selects Intel vs IBM shim header.
  - Declares all high-level TPM routines used by `command.c`.
- **Dependencies**: GnuPG util types (`ctrl_t`, errors, memory), backend shim headers.
- **Integration role**: Contract boundary between command protocol layer and TPM implementation.
- **Risks**: Compile-time backend choice means behavioral differences are hidden behind identical signatures; requires cross-backend testing.
- **Study notes**: Keep this header stable; it defines the abstraction surface.

## `sources/security/gnupg/tpm2d/tpm2daemon.c`
- **Purpose**: Main executable for daemon process: option parsing, logging, daemonization, socket setup, threading, connection accept loop, signal handling.
- **Important symbols/config**:
  - CLI options include server modes and `--tpm2-parent` (`opt.parent`).
  - Global runtime state: `shutdown_pending`, `pipe_server`, socket names, `listen_backlog`, `active_connections`.
  - Core functions:
    - `create_server_socket` (Unix socket bind/listen + nonce support)
    - `start_connection_thread` (per-client handler thread)
    - `handle_connections` (event loop with `npth_pselect`/signals)
    - `tpm2d_kick_the_loop` (interrupt select loop)
- **Dependencies**: npth threading/signal model, libassuan sockets, libgcrypt init/secure mem, GnuPG common infra.
- **Integration role**: Process/container around `tpm2d_command_handler`; operational entrypoint for TPM IPC.
- **Risks**:
  - Concurrency and shutdown sequencing rely on globals and signals; subtle race potential under heavy connection churn.
  - Socket cleanup/redirect logic is careful but failure paths are complex.
  - Daemon mode and pipe/multi-server paths have divergent control flow; test matrix can be large.
- **Study notes**: For behavior debugging, start with mode selection (`--server`, `--multi-server`, `--daemon`) and thread lifecycle logs.

## `sources/security/gnupg/tpm2d/tpm2daemon.h`
- **Purpose**: Shared daemon-wide definitions: global options struct, control/session structures, exported function prototypes.
- **Important symbols/config**:
  - Hardcoded `GPG_ERR_SOURCE_DEFAULT 16` workaround.
  - Global `opt` fields: `debug`, `verbose`, `quiet`, `parent`.
  - `server_control_s` holds per-connection fd startup, assuan ctx pointer, transient in-data buffers.
  - Declares key cross-file APIs (`tpm2d_command_handler`, `tpm2d_kick_the_loop`, `tpm2d_exit`).
- **Dependencies**: gpg-error, libgcrypt, GnuPG util/sysutils headers.
- **Integration role**: Central type/prototype glue between `tpm2daemon.c` and `command.c`.
- **Risks**:
  - Global mutable `opt` and shared control structs can couple modules tightly.
  - Hardcoded error-source constant is technical debt noted in comment.
- **Study notes**: Useful map of daemon-level state ownership and cross-module boundaries.

