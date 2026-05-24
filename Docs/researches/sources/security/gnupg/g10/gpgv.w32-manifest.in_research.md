# Research: sources/security/gnupg/g10/gpgv.w32-manifest.in

Source group: `group-026457-e8d4bb533dbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/gpg.c`
- **Purpose**: Primary `gpg` CLI entrypoint and command dispatcher for OpenPGP operations (encrypt/decrypt/sign/verify/key management/config introspection).
- **Important symbols/config**:
  - `enum cmd_and_opt_values` and `opts[]`: massive command/option registry.
  - `set_cmd`: resolves command combinations (e.g., sign+encrypt) and rejects conflicts.
  - `set_compliance_option`: maps compliance profiles (`gnupg`, `rfc4880`, `de-vs`, etc.) to option defaults.
  - `check_permissions`: safety checks on homedir/config/extension ownership and mode bits.
  - `parse_list_options`, `parse_trust_model`, `parse_tofu_policy`, `add_*` helpers.
  - `main`: multi-phase init, pre-parse, full parse, post-parse validation, keyring/trustdb setup, command execution.
  - `g10_exit`: canonical exit-code policy and status-failure signaling.
- **Dependencies**: Heavy integration across `keydb`, `trustdb`, `tofu`, `dirmngr`, `assuan`, packet/filter/iobuf layers, compliance/common subsystems, libgcrypt/libgpg-error.
- **Integration role**: Central orchestrator for nearly all `g10` runtime behavior; translates CLI+config into `opt` state and calls operation modules.
- **Risks**:
  - Very large parser/dispatcher surface increases regression risk when adding options.
  - Security-sensitive toggles (`--ignore-mdc-error`, `--override-session-key`, weak algo allowances) require strict caller discipline.
  - Mixed legacy aliases/deprecated options can cause subtle precedence interactions.
- **Study notes**:
  - Read in phases: init/security setup → option ingestion → option normalization/validation → command switch.
  - Track how `opt` fields are set, then consumed by downstream modules.
  - `write_status_failure(...)` calls are important for machine consumers.

## `sources/security/gnupg/g10/gpg.h`
- **Purpose**: Core `g10` top-level header; fixes error-source identity and defines shared control/session structures.
- **Important symbols/config**:
  - `GPG_ERR_SOURCE_DEFAULT` set to `GPG_ERR_SOURCE_GPG`.
  - Bounds constants: `MAX_EXTERN_MPI_BITS`, `MAX_EXTERN_KEYPARM_BITS`, fingerprint size constants.
  - `SERVER_CONTROL_MAGIC` and `struct server_control_s` (`ctrl_t` payload): session-local state for server, dirmngr, keyboxd, TOFU, cached keydb handle, recipient-modification flags.
- **Dependencies**: `gpg-error`, `gcrypt`, plus forward declarations for keydb/keyblock/tofu/dirmngr/keyboxd.
- **Integration role**: Defines cross-module session context passed through most high-level operations.
- **Risks**:
  - Bitfield/flag misuse in `server_control_s` can alter global behavior.
  - Fingerprint-length assumptions noted in comments may become brittle with newer formats.
- **Study notes**:
  - Understand `ctrl_t` lifecycle via `gpg_init_default_ctrl` / `gpg_deinit_default_ctrl` in `gpg.c`.
  - Map each `ctrl` field to its owning subsystem.

## `sources/security/gnupg/g10/gpg.w32-manifest.in`
- **Purpose**: Windows application manifest template for `gpg.exe`.
- **Important symbols/config**:
  - `assemblyIdentity` name `GnuPG.gpg`, version placeholder `@BUILD_VERSION@`.
  - Declares supported Windows versions (Vista through 10 IDs).
  - `requestedExecutionLevel level="asInvoker"` (no elevation request).
- **Dependencies**: Build-time substitution for version; embedded by Windows resource tooling.
- **Integration role**: Runtime OS compatibility/UAC metadata for Windows packaging.
- **Risks**:
  - Supported OS list is static and can lag newer Windows declarations.
- **Study notes**:
  - Compare with `gpgv.w32-manifest.in` for consistency across binaries.

## `sources/security/gnupg/g10/gpgsql.c`
- **Purpose**: Thin SQLite utility layer for formatted execution and typed vararg statement stepping.
- **Important symbols/config**:
  - `gpgsql_exec_printf`: `sqlite3_vmprintf` + `sqlite3_exec` wrapper.
  - `gpgsql_stepx`: prepares/reuses statements, binds typed args via `enum gpgsql_arg_type`, steps rows, optional callback, resets/finalizes, and returns sqlite-style errors.
- **Dependencies**: `sqlite3`, `gpg.h`, common util/logging.
- **Integration role**: Shared DB helper used by modules needing compact SQLite interactions (notably TOFU-related codepaths in `g10`).
- **Risks**:
  - Uses `SQLITE_STATIC` for bound string/blob pointers; caller-provided memory must remain valid through `sqlite3_step`.
  - Fatal logging on some internal errors (`log_fatal`) aborts process instead of recoverable propagation.
  - Varargs contract is strict; mismatched type markers can corrupt execution.
- **Study notes**:
  - When reusing prepared statements (`stmtp`), verify caller rebinding/reset assumptions.
  - Callback receives textified columns plus raw `sqlite3_stmt*` for typed extraction.

## `sources/security/gnupg/g10/gpgsql.h`
- **Purpose**: Public header for `gpgsql` SQLite helpers.
- **Important symbols/config**:
  - `enum gpgsql_arg_type` with sentinel `GPGSQL_ARG_END`.
  - Blob binding convention: pointer + `long long` length.
  - Callback typedef `gpgsql_stepx_callback`.
- **Dependencies**: `sqlite3.h`.
- **Integration role**: Enforces typed vararg API surface between DB callers and `gpgsql.c`.
- **Risks**:
  - API is easy to misuse without compile-time type safety (varargs).
- **Study notes**:
  - Treat `GPGSQL_ARG_END` as mandatory terminator in every `gpgsql_stepx` call.

## `sources/security/gnupg/g10/gpgv-w32info.rc`
- **Purpose**: Windows resource script for `gpgv.exe` metadata/icon/manifest embedding.
- **Important symbols/config**:
  - Includes shared metadata macros from `../common/w32info-rc.h`.
  - Defines icon, `VERSIONINFO`, and embeds `gpgv.w32-manifest`.
- **Dependencies**: Windows resource compiler, shared GnuPG Windows resource headers/assets.
- **Integration role**: Packaging identity and shell-visible version strings for `gpgv`.
- **Risks**:
  - Metadata drift if macro values or manifest references are inconsistent with build outputs.
- **Study notes**:
  - Verify `OriginalFilename`/manifest filename alignment during Windows release checks.

## `sources/security/gnupg/g10/gpgv.c`
- **Purpose**: Minimal signature-verification tool (`gpgv`) focused on trusted-key verification, with many non-verification features stubbed out.
- **Important symbols/config**:
  - Local `opts[]` and `debug_flags[]` for reduced CLI.
  - `main`: initializes with `TM_ALWAYS`, batch/no-tty, no secure mem, readonly keyring loading, then `verify_signatures`.
  - Large set of stubbed functions (trustdb/keyserver/encryption/photo/agent/etc.) to satisfy link dependencies while disabling irrelevant features.
  - `g10_exit`: reduced exit semantics (errorcount, assertion flags).
- **Dependencies**: Reuses core parsing, keydb, packet, verify pipeline from `g10`, but deliberately avoids full trust/keyserver/secret-key subsystems.
- **Integration role**: Standalone verifier binary sharing internals with `gpg` while constraining functionality.
- **Risks**:
  - Trust model is intentionally simplified; correctness depends on curated trusted keyring input.
  - Stub return values must remain compatible with callers as shared code evolves.
- **Study notes**:
  - Contrast with `gpg.c` to see exactly what functionality is removed versus inherited.
  - Audit stubs when upstream interfaces change to avoid silent behavioral shifts.

## `sources/security/gnupg/g10/gpgv.w32-manifest.in`
- **Purpose**: Windows manifest template for `gpgv.exe`.
- **Important symbols/config**: Same shape as `gpg.w32-manifest.in`, but identity `GnuPG.gpgv` and verify-tool description.
- **Dependencies**: Build-time `@BUILD_VERSION@` substitution and resource embedding.
- **Integration role**: OS/UAC metadata for Windows `gpgv`.
- **Risks**: Same OS-support staleness risk as `gpg` manifest.
- **Study notes**: Keep parity with `gpg` manifest policy unless intentionally diverging.

## `sources/security/gnupg/g10/helptext.c`
- **Purpose**: English online-help bridge for interactive `gpg` commands.
- **Important symbols/config**:
  - `get_help_from_file`: resolves help key as `"gpg.<keyword>"` via `gnupg_get_help_string`.
  - UTF-8 to native charset conversion if needed.
  - `display_online_help`: prints help or fallback messages through TTY layer.
- **Dependencies**: common util/TTY/i18n helpers.
- **Integration role**: User-facing help backend invoked by interactive command flows.
- **Risks**:
  - Missing help entries degrade gracefully but may reduce UX discoverability.
  - Charset conversion path can fail/lose fidelity on non-UTF-8 environments.
- **Study notes**:
  - Good small file for tracing help infrastructure hooks (`gnupg_get_help_string` + tty output behavior).

