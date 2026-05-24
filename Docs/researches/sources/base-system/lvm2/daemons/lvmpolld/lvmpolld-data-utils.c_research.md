# Research: sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-data-utils.c

Source group: `group-003791-dc76aba9f1ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/daemons/lvmpolld/.gitignore`
- **Purpose:** Ignores the built daemon binary `lvmpolld` in this subdirectory.
- **Important symbols/configuration:** Single entry `lvmpolld`.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts out of version control for this daemon.
- **Risks:** If binary name changes and ignore list is not updated, artifacts may be accidentally committed.
- **Study notes:** Minimal file; confirms expected local build output name.

## `sources/base-system/lvm2/daemons/lvmpolld/Makefile.in`
- **Purpose:** Build/install rules for `lvmpolld`.
- **Important symbols/configuration:**  
  `SOURCES` (`lvmpolld-core.c`, `lvmpolld-data-utils.c`, `lvmpolld-cmd-utils.c`), `TARGETS=lvmpolld`, `install_lvmpolld`, `CFLAGS/LDFLAGS/LIBS` augmentation.
- **Dependencies:** `make.tmpl`, `libdaemon/server/libdaemonserver.a`, `$(INTERNAL_LIBS)`, `$(DAEMON_LIBS)`, pthread libs.
- **Integration role:** Wires this daemon into the larger LVM2 build/install flow via `install_lvm2`.
- **Risks:** Link/runtime breakage if daemon/server or pthread link flags drift; hardcoded target name assumed elsewhere.
- **Study notes:** Good entry point for understanding compilation units and external linkage requirements.

## `sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-cmd-utils.c`
- **Purpose:** Constructs `execve` argument/env arrays for running `lvpoll` subprocesses.
- **Important symbols/configuration:**  
  `LVPOLL_CMD`, `MIN_ARGV_SIZE`, `_polling_ops[]`, `cmdargv_ctr`, `cmdenvp_ctr`, `copy_env`.
- **Dependencies:** `struct lvmpolld_lv` fields (`type`, `sinterval`, `lvname`, `devicesfile`, `lvm_system_dir_env`), protocol request names, global `environ`.
- **Integration role:** Used by core request handling to materialize the command invocation for each polling job.
- **Risks:**  
  ID/env construction is manual; array growth logic relies on incremental realloc; `copy_env` excludes by prefix only; comment notes varargs exclusion is FIXME.
- **Study notes:** Check lifecycle ownership of returned arrays (`free(cmdargv)` only frees pointer array, not strings, which is intentional since most strings are shared/owned elsewhere).

## `sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-cmd-utils.h`
- **Purpose:** Public interface for command/env construction and poll-type-to-string mapping.
- **Important symbols/configuration:** `cmdargv_ctr`, `cmdenvp_ctr`, `polling_op`.
- **Dependencies:** Includes `lvmpolld-data-utils.h` for `struct lvmpolld_lv` and `enum poll_type`.
- **Integration role:** Bridge between daemon core logic and command-construction helpers.
- **Risks:** Header/API changes must stay synchronized with core call sites.
- **Study notes:** Small API surface; easy place to track command invocation contract changes.

## `sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-common.h`
- **Purpose:** Common first-include header for lvmpolld sources.
- **Important symbols/configuration:** Enforces inclusion order; pulls in tool/platform headers and protocol.
- **Dependencies:** `tools/tool.h`, `lvmpolld-cmd-utils.h`, `lvmpolld-protocol.h`, libc headers.
- **Integration role:** Centralizes shared compile-time context and declarations.
- **Risks:** Hidden coupling through umbrella include; changes here fan out to all daemon compilation units.
- **Study notes:** Start here to see what every source file implicitly depends on.

## `sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-core.c`
- **Purpose:** Main daemon/client implementation: request handling, thread/process management, logging, lifecycle.
- **Important symbols/configuration:**  
  `lvmpolld_state`, `_init/_fini`, `_handler`, `poll_init`, `progress_info`, `fork_and_poll`, `poll_for_output`, CLI options (`--dump`, `--socket`, `--timeout`, `--binary`, etc.), `LVMPOLLD_SOCKET`.
- **Dependencies:** `libdaemon` server/client/log APIs, pthreads, `waitpid/poll/fork/execve`, data/cmd utils, protocol constants.
- **Integration role:** Core orchestrator between external clients and background `lvpoll` subprocess monitoring per LV.
- **Risks:**  
  Concurrency correctness (store locks + per-LV locks + cancellation), cleanup complexity on errors/cancel, timeout heuristics (`MAX_TIMEOUT` fixed), child process handling edge cases.
- **Study notes:** Trace path: request -> `poll_init` -> `construct_pdlv` -> `spawn_detached_thread` -> `fork_and_poll` -> `progress_info` result retrieval.

## `sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-data-utils.c`
- **Purpose:** Data-model creation/destruction, store operations, dump formatting, thread-private pipe/context handling.
- **Important symbols/configuration:**  
  `construct_id`, `pdlv_create/pdlv_destroy`, `pdst_init/destroy`, `pdst_kill_pdlv`, `pdst_locked_send_cancel`, `lvmpolld_thread_data_constructor/destroy`, `MIN_POLLING_TIMEOUT` enforcement.
- **Dependencies:** `dm_hash` APIs, pthread mutexes, signal/pipe/fcntl, shared structs from `lvmpolld-data-utils.h`.
- **Integration role:** Provides synchronization-safe storage and lifecycle primitives used by core daemon control flow.
- **Risks:**  
  Locking assumptions are critical (many “locked_” APIs require caller discipline); cancellation/destructor path touches shared state and signals child processes; potential underflow risk if active count bookkeeping is mismatched.
- **Study notes:** Focus on ownership boundaries (`pdlv` fields, cmd arrays/env arrays) and lock contracts around `pdst_locked_*`.

## `sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-data-utils.h`
- **Purpose:** Defines lvmpolld internal data structures and synchronization/helper APIs.
- **Important symbols/configuration:**  
  `enum poll_type`, `struct lvmpolld_lv`, `struct lvmpolld_store`, `struct lvmpolld_thread_data`, inline lock/access helpers, `MIN_POLLING_TIMEOUT`.
- **Dependencies:** `libdevmapper` hash APIs, pthreads, stdio types.
- **Integration role:** Shared internal contract across core and utility modules.
- **Risks:** Bitfield/shared-state fields require strict lock usage; comments indicate mixed lock/no-lock access zones that are easy to violate.
- **Study notes:** Read comments around “lock required” vs “no lock required” sections to understand thread-safety model.

## `sources/base-system/lvm2/daemons/lvmpolld/lvmpolld-protocol.h`
- **Purpose:** Protocol constants for lvmpolld requests, parameters, responses, and return reasons/codes.
- **Important symbols/configuration:**  
  `LVMPOLLD_PROTOCOL`, `LVMPOLLD_PROTOCOL_VERSION`, `LVMPD_REQ_*`, `LVMPD_PARM_*`, `LVMPD_RESP_*`, `LVMPD_RET_DUP_FAILED`, `LVMPD_RET_EXC_FAILED`.
- **Dependencies:** `polling_ops.h` string constants for operation names.
- **Integration role:** Shared wire-level vocabulary between daemon server and clients.
- **Risks:** Any mismatch with client-side usage breaks inter-process compatibility; protocol version is fixed at `1`.
- **Study notes:** Use as canonical map of request/response keys used in `daemon_request_*` / `daemon_reply_*`.

## `sources/base-system/lvm2/daemons/lvmpolld/polling_ops.h`
- **Purpose:** Canonical string literals for polling operation names.
- **Important symbols/configuration:** `PVMOVE_POLL`, `CONVERT_POLL`, `MERGE_POLL`, `MERGE_THIN_POLL`.
- **Dependencies:** None beyond inclusion by protocol and related code.
- **Integration role:** Keeps operation names centralized and reused in protocol + command mapping.
- **Risks:** Renaming these strings affects request routing and operation dispatch.
- **Study notes:** Small but protocol-critical; ties enum/dispatch/string space together.

