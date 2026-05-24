# Research: sources/base-system/cryptsetup/src/utils_reencrypt_luks1.c

Source group: `group-001290-e5af9164d1d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/src/utils_reencrypt.c`

**Purpose**
- Main LUKS reencryption orchestrator for `cryptsetup reencrypt` across LUKS2 (online/offline, encrypt/decrypt/reencrypt) and delegation to legacy LUKS1 path.
- Validates device state, selects mode, prepares parameters, unlocks keys/tokens, initializes reencryption, and resumes running jobs.

**Important symbols/configuration**
- `enum device_status_info`: state machine for LUKS1/LUKS2/not-LUKS/in-progress.
- `reencrypt()`: top-level dispatcher to `_encrypt`, `_decrypt`, `_reencrypt`.
- `load_luks`, `load_luks2_by_name`, `luks2_reencrypt_in_progress`: device probing and status detection.
- `encrypt_luks2_init`, `decrypt_luks2_init`, `decrypt_luks2_datashift_init`, `reencrypt_luks2_init`: mode-specific initialization paths.
- `reencrypt_luks2_resume`: runs `crypt_reencrypt_run` with progress callbacks.
- Key handling core: `reencrypt_multi_key_unlock`, `reencrypt_single_key_unlock`, plus large keyslot/token orchestration (`keyslot_contexts`, `reencrypt_add_*`, `reencrypt_unlock_*`, `reencrypt_add_new_keyslots`).
- Global/CLI coupling: `data_shift`, `device_type`, `set_pbkdf`, many `ARG_SET/ARG_STR/ARG_UINT*` option gates.

**Dependencies**
- Strongly depends on libcryptsetup APIs (`crypt_*`), option macros (`cryptsetup_args.h`), and utility helpers (`utils_luks.h`, token/password helpers, dialogs, blkid/superblock checks).
- Uses runtime signal state via global `quit`.

**Integration role**
- Central control plane for reencryption lifecycle; bridges CLI policy (safety prompts, option conflicts, force flags) with libcryptsetup execution.
- Coordinates keyslot migration and token reassignment when volume keys change.

**Risks**
- High branching complexity around token/keyslot selection and recovery paths; regression risk is high.
- Heavy mutable global/option state (`data_shift`, ARG macros, `quit`) increases hidden coupling.
- Error cleanup is intricate (temporary headers, created keyslots); partial-failure correctness is critical.
- Several FIXMEs indicate known limitations (offset/data-shift handling, metadata defaults, token retry semantics).

**Study notes**
- Trace by mode first: `reencrypt()` -> `_encrypt/_decrypt/_reencrypt` -> `*_init` -> `crypt_reencrypt_init_by_keyslot_context` -> `reencrypt_luks2_resume`.
- For key logic, map `keyslot_contexts` fields and lifecycle; this is the hardest correctness area.
- Pay attention to safety checks: offline-force hints, superblock block-size checks, detached-header constraints.

---

### `sources/base-system/cryptsetup/src/utils_reencrypt_luks1.c`

**Purpose**
- Legacy/offline reencryption engine for LUKS1 using temporary headers + two temporary dm mappings + sector copy loop.
- Supports reencrypt, encrypt, decrypt, including interrupted resume via an on-disk log.

**Important symbols/configuration**
- `struct reenc_ctx`: full operation state (devices, temp files, direction/mode, offsets, passphrases, resume position).
- `device_check`: validates/marks header magic (`MAGIC`/`NOMAGIC`) to detect in-progress/stained state.
- Logging/resume: `open_log`, `write_log`, `parse_log`.
- Header handling: `backup_luks_headers`, `backup_fake_header`, `restore_luks_header`.
- Data path: `activate_luks_headers`, `copy_data_forward`, `copy_data_backward`, `copy_data`.
- Entry points: `reencrypt_luks1` and `reencrypt_luks1_in_progress`.

**Dependencies**
- libcryptsetup LUKS1 APIs, ioctl size probing (`BLKGETSIZE64`), direct IO/fsync options, shared signal helpers (`quit`, `set_int_handler`, `check_signal`), CLI option macros.

**Integration role**
- Fallback/legacy path invoked from `utils_reencrypt.c` when device/version/mode requires LUKS1 behavior.
- Provides resumable offline mechanism independent of LUKS2 online reencryption framework.

**Risks**
- Copies live encrypted data block-by-block; interruption and log consistency are correctness-critical.
- Temporary file/header lifecycle is fragile; stale files can affect resume/recovery.
- Passphrase/keyslot handling across modes is subtle; misuse of `--key-file/--key-slot` can fail late.
- Comments note incomplete error-path robustness (`FIXME` around restoration flow).

**Study notes**
- Start with `reencrypt_luks1()` happy path, then inspect resume path (`rc->in_progress`).
- Verify when `stained` flips and when temp artifacts are deleted.
- Understand forward vs backward copy trigger (`--reduce-device-size`).

---

### `sources/base-system/cryptsetup/src/utils_tools.c`

**Purpose**
- Shared CLI utility layer: signal/interrupt handling, logging, confirmation dialogs, status/error translation, UUID-path normalization, keyfile IO, and size parsing.

**Important symbols/configuration**
- Interrupt globals: `volatile int quit`, `signals_blocked`; handlers `set_int_handler`, `set_int_block`, `check_signal`.
- Logging: `tool_log`, `quiet_log`; maps libcryptsetup log levels to stdout/stderr.
- Confirmation prompts: `yesDialog`, `noDialog` via `_dialog` requiring literal `YES`.
- Helpers: `uuid_or_device`, `translate_errno`, `tools_string_to_size`, `tools_read_vk`, `tools_write_mk`, `tools_check_newname`.

**Dependencies**
- POSIX signal/file APIs, libcryptsetup logging conventions, project-wide `tools_*` call sites.

**Integration role**
- Foundational behavior used by both `cryptsetup` and `veritysetup`; particularly important for safe interruption semantics and consistent user-visible errors.

**Risks**
- `uuid_or_device` uses static buffer (not thread-safe/reentrant).
- Signal handling resets `quit` during block/unblock transitions; misuse could hide interrupts.
- Dialog path is TTY-dependent; non-interactive behavior defaults need careful caller assumptions.

**Study notes**
- Map where `quit` is read in copy/reencrypt loops.
- Check all callers of `translate_errno` and `show_status` for consistent CLI exit semantics.
- Verify option combinations that rely on `tools_check_newname`/size parsing.

---

### `sources/base-system/cryptsetup/src/veritysetup.c`

**Purpose**
- CLI frontend for dm-verity operations: `format`, `open`, `verify`, `close`, `status`, `dump`.

**Important symbols/configuration**
- `_prepare_format`: builds `crypt_params_verity` from CLI options (hash/salt/block/FEC/offset settings).
- `action_format`: creates hash/FEC images, formats VERITY metadata, optional root-hash file output.
- `_activate`: shared open/verify path; loads/constructs verity config, parses root hash, optional signature, activates mapping.
- `action_status`: reports runtime verity state, flags, block sizes, root hash, FEC metrics.
- CLI framework: `action_types[]`, `help`, `basic_options_cb`, `main` option validation and alias handling (`create`->`open`, `remove`->`close`).

**Dependencies**
- libcryptsetup VERITY APIs (`crypt_format/load/activate_by_signed_key/get_verity_info/...`), popt argument parsing, shared tool helpers for logging/status/arg handling.

**Integration role**
- Standalone executable that translates user CLI options into libcryptsetup verity operations with policy checks and formatted status output.

**Risks**
- Root hash and signature file handling is security-sensitive; strict length/format checks are essential.
- Multiple mutually exclusive flags validated manually; future option additions risk missed conflict checks.
- Some error logs use dynamic strings from file data paths; ensure no misleading diagnostics (small typo risk in one read error message argument).

**Study notes**
- Follow `main` flow: parse args -> validate conflicts -> resolve action -> `run_action`.
- Compare `open` vs `verify`: same `_activate`, different `dm_device` and flags.
- Salt parsing behavior: explicit `-` means empty salt.

---

### `sources/base-system/cryptsetup/src/veritysetup_arg_list.h`

**Purpose**
- Declarative single source of truth for `veritysetup` option metadata (name, popt type, help, internal type/default, allowed actions).

**Important symbols/configuration**
- `ARG(...)` entries define all options and defaults (e.g., `OPT_HASH`, `OPT_DATA_BLOCK_SIZE`, `OPT_NO_SUPERBLOCK`, corruption-policy flags, FEC, root-hash file/signature).
- Action restriction macros referenced via last field (e.g., `OPT_ROOT_HASH_FILE_ACTIONS`, `OPT_DEFERRED_ACTIONS`).

**Dependencies**
- Consumed by macro expansion in `veritysetup_args.h` and popt table construction in `veritysetup.c`.
- Depends on constants like `DEFAULT_VERITY_*`.

**Integration role**
- Keeps parser, defaults, and action-scoping consistent by generating IDs and tool arg descriptors from one list.

**Risks**
- Incorrect action scope in one row can silently allow/forbid flags for commands.
- Type/default mismatches propagate widely due to macro generation.

**Study notes**
- Treat as schema, not logic.
- When adding options, update this file first, then verify action constraints in `main` conflict checks.

---

### `sources/base-system/cryptsetup/src/veritysetup_args.h`

**Purpose**
- Bridges argument schema to compiled structures/macros: action-name constants, allowed-action sets, generated option enum IDs, and `tool_core_args` array.

**Important symbols/configuration**
- Action constants: `FORMAT_ACTION`, `OPEN_ACTION`, etc.
- Action-set macros: `OPT_*_ACTIONS` consumed by arg list entries.
- Enum generation:
  - `OPT_UNUSED_ID = 0`
  - one ID per `ARG(...)` from `veritysetup_arg_list.h`.
- `tool_core_args[]` generation with type/default/action constraints.

**Dependencies**
- Includes `utils_arg_names.h`, `utils_arg_macros.h`, and `veritysetup_arg_list.h`.
- Used directly by `veritysetup.c` argument parsing and validation helpers.

**Integration role**
- Compile-time glue that enables uniform arg handling (`ARG_SET/ARG_STR/...`) across the verity tool.

**Risks**
- Macro-based generation can obscure compile-time errors until expansion context is inspected.
- Order changes in arg list alter numeric IDs; callers must rely on symbolic IDs only.

**Study notes**
- Read alongside `veritysetup_arg_list.h` and `basic_options_cb` to understand full option lifecycle.
- Useful entry point for auditing which options are globally valid vs action-limited.

