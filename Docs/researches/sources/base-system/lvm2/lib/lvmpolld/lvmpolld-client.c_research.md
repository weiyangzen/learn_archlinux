# Research: sources/base-system/lvm2/lib/lvmpolld/lvmpolld-client.c

Source group: `group-003816-2d62013ce0fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/lvmpolld/lvmpolld-client.c`

- **Purpose**
  - Client-side adapter between LVM commands and `lvmpolld` daemon: connect, submit poll-init requests, and query operation progress/completion.
  - Provides graceful fallback behavior when daemon is unavailable (warn and continue without lvmpolld).

- **Important symbols / configuration**
  - Global state: `_lvmpolld_use`, `_lvmpolld_connected`, `_lvmpolld_socket`, `_lvmpolld` (`daemon_handle`).
  - Connection path: `_lvmpolld_open()` and `_lvmpolld_connect_or_warn()`.
  - Public API implementations: `lvmpolld_use`, `lvmpolld_poll_init`, `lvmpolld_request_info`, `lvmpolld_disconnect`.
  - Request/response handling:
    - `_process_poll_init()` builds daemon requests for specific operation types.
    - `_request_progress_info()` parses `IN_PROGRESS`, `FINISHED`, `NOT_FOUND`, and error replies.
    - `_explain_error_codes()` maps LVM/lvmpolld return codes to user-facing logs.
  - Environment usage: `LVM_SYSTEM_DIR` passed through to daemon.
  - Interval formatting uses `INTERV_SIZE` (10 chars), with truncation warning.

- **Dependencies**
  - `libdaemon` client/request/reply APIs (`daemon_open/send/request_extend/reply_*`).
  - Protocol constants from `lvmpolld-protocol.h` (`LVMPD_REQ_*`, `LVMPD_RESP_*`, params).
  - LVM metadata flags (`PVMOVE`, `CONVERTING`, `MERGING`, `SNAPSHOT`, `THIN_VOLUME`) from metadata headers.
  - Command context (`cmd->cmd_line`, `handles_missing_pvs`) and daemon param structs from `polldaemon.h`.

- **Integration role**
  - Sits on the command-side polling path: translates LV operation metadata into daemon protocol messages.
  - Selects daemon request type by LV type bits, then reports completion/failed status back to higher-level polling/wait logic.

- **Risks / edge cases**
  - Process-global mutable state is not thread-safe.
  - Connection retry behavior depends on `_lvmpolld.error`; once set, reconnect attempts may be suppressed for process lifetime.
  - `LVMPD_RESP_NOT_FOUND` is treated as non-error with `finished=1`; callers must interpret this correctly.
  - Fixed-size interval string can truncate very large values (warned but still sent).
  - `cmdline` is sent as a daemon parameter (marked debug FIXME), which may expose command details in daemon logs.

- **Study notes**
  - Cross-check daemon-side handling of `NOT_FOUND`, `ABORT`, `SYSDIR`, `DEVICESFILE` for exact semantics.
  - Review where `lvmpolld_set_active/socket` are called to understand runtime enablement policy.
  - Inspect protocol versioning and compatibility guarantees in `lvmpolld-protocol.h`.

---

## `sources/base-system/lvm2/lib/lvmpolld/lvmpolld-client.h`

- **Purpose**
  - Public interface for lvmpolld client operations used by command/polling code.
  - Encapsulates feature gating via `LVMPOLLD_SUPPORT`.

- **Important symbols / configuration**
  - `LVMPOLLD_SOCKET` default path: `DEFAULT_RUN_DIR "/lvmpolld.socket"`.
  - Declared APIs: `lvmpolld_disconnect`, `lvmpolld_poll_init`, `lvmpolld_request_info`, `lvmpolld_use`, `lvmpolld_set_active`, `lvmpolld_set_socket`.
  - When `LVMPOLLD_SUPPORT` is disabled, macro stubs compile out all behavior and force false/0 returns.

- **Dependencies**
  - `libdaemon/client/daemon-client.h` when support is enabled.
  - Forward declarations for `cmd_context`, `poll_operation_id`, `daemon_parms`.

- **Integration role**
  - Stable call surface for higher-level LVM code, independent of whether lvmpolld was built in.
  - Enables compile-time no-op fallback without `#ifdef` spread at call sites.

- **Risks / edge cases**
  - Macro stubs silently disable functionality; callers must not assume daemon polling happened.
  - Build/config mismatch can hide expected lvmpolld behavior until runtime testing.

- **Study notes**
  - Verify build system conditions that define `LVMPOLLD_SUPPORT`.
  - Track callers of `lvmpolld_use()` to confirm fallback polling path is always available.

---

## `sources/base-system/lvm2/lib/lvmpolld/polldaemon.h`

- **Purpose**
  - Shared polling abstraction/types for LV operation progress handling, used by both polling framework and lvmpolld client integration.

- **Important symbols / configuration**
  - `progress_t` enum: `PROGRESS_CHECK_FAILED`, `PROGRESS_UNFINISHED`, `PROGRESS_FINISHED_SEGMENT`, `PROGRESS_FINISHED_ALL`.
  - `struct poll_functions`: pluggable operation-specific callbacks (`poll_progress`, `update_metadata`, `finish_copy`, etc.).
  - `struct poll_operation_id`: identity tuple (`vg_name`, `lv_name`, `display_name`, `uuid`).
  - `struct daemon_parms`: runtime knobs and context (`interval`, `aborting`, `background`, `progress_display`, `lv_type`, `poll_fns`, `devicesfile[128]`).
  - API declarations: `poll_daemon`, `poll_mirror_progress`, `wait_for_single_lv`.

- **Dependencies**
  - Includes `metadata-exported.h` for LV/VG types and LV type bit flags.
  - Relies on command/metadata types (`cmd_context`, `logical_volume`, `volume_group`, `dm_list`).

- **Integration role**
  - Defines the contract between generic poll loop logic and operation-specific behaviors.
  - Provides the parameter schema consumed by `lvmpolld-client.c` request builders.

- **Risks / edge cases**
  - Function pointer contract requires complete/consistent implementations; null or partial tables can break polling behavior.
  - `devicesfile` fixed length (128) may constrain path handling.
  - `lv_type` bitmask drives behavior selection; incorrect flags can route to wrong poll operation.

- **Study notes**
  - Inspect concrete `poll_functions` providers (mirror/merge/pvmove paths) to map behavior per LV type.
  - Review `wait_for_single_lv` and `poll_daemon` implementations for timeout, retry, and metadata update ordering.

