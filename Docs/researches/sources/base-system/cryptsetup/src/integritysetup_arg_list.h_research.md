# Research: sources/base-system/cryptsetup/src/integritysetup_arg_list.h

Source group: `group-001289-c9609e03cd53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/src/Makemodule.am`
- **Purpose:** Automake module that defines build targets for `cryptsetup`, `veritysetup`, and `integritysetup`, including optional static binaries.
- **Important symbols/config:** `if CRYPTSETUP|VERITYSETUP|INTEGRITYSETUP`, `STATIC_TOOLS`, per-target `*_SOURCES`, `*_LDADD`, `*_static_LDFLAGS = -all-static`.
- **Dependencies:** Shared `libcryptsetup.la` plus optional libs via autotools substitutions (`@POPT_LIBS@`, `@PWQUALITY_LIBS@`, `@UUID_LIBS@`, `@BLKID_LIBS@`, static crypto/devmapper libs).
- **Integration role:** Canonical Automake wiring for installing tools in `sbin_PROGRAMS`; mirrors Meson target composition.
- **Risks:** Divergence between Automake and Meson source/lib lists; static link breakage when `*_STATIC_LIBS` are missing.
- **Study notes:** Good map of which utility files are common vs tool-specific.

### `sources/base-system/cryptsetup/src/cryptsetup.c`
- **Purpose:** Main CLI program for `cryptsetup`; parses args, validates constraints, dispatches actions, and orchestrates libcryptsetup calls for LUKS/plain/loopaes/tcrypt/bitlk/fvault2.
- **Important symbols/config:** global arg state (`tool_core_args`, `device_type`, `set_pbkdf`, keyfile/keyring arrays), `action_types[]` dispatch table, `verify_*` guards, `basic_options_cb`, alias handling in `main`.
- **Dependencies:** `cryptsetup.h`, `cryptsetup_args.h`, `utils_luks.h`, libcryptsetup API (format/load/activate/keyslot/token/reencrypt/opal), popt, uuid, blkid helpers, progress/password/keyring utils.
- **Integration role:** Central integration layer between CLI syntax and lower-level helpers (`utils_*`) and libcryptsetup semantics; defines user-visible behavior and error messaging.
- **Risks:** Very large monolithic control flow; many option interaction paths; global mutable state can make behavior coupling subtle; security-sensitive paths (volume key dumps, token/PIN, OPAL erase, reencryption recovery) rely on strict validation and prompt logic.
- **Study notes:** Start from `main` -> alias normalization -> `tools_check_args` -> `verify_action` -> `run_action`; then drill into `action_open_luks`, `luksFormat`, token operations, and reencryption repair paths.

### `sources/base-system/cryptsetup/src/cryptsetup.h`
- **Purpose:** Shared tool-layer header exposing logging, prompts, argument model, signal/progress/key IO helpers, blkid probing, and utility APIs used across binaries.
- **Important symbols/config:** `struct tools_arg`, `crypt_arg_type_info`, `ARG` support functions, logging macros (`log_dbg/std/verbose/err`), `tools_progress_params`, probe filter enum.
- **Dependencies:** libc/popt/system headers, internal libs (`utils_crypt`, `utils_loop`, `utils_io`, `utils_blkid`), `libcryptsetup.h`.
- **Integration role:** Contract surface between CLI frontends (`cryptsetup.c`, `integritysetup.c`, etc.) and shared helper implementations.
- **Risks:** API breadth means changes here ripple widely; `struct tools_arg` shape is foundational for macro-driven arg code.
- **Study notes:** Read alongside `utils_arg_macros.h` and `utils_args.c` to understand full argument lifecycle.

### `sources/base-system/cryptsetup/src/cryptsetup_arg_list.h`
- **Purpose:** Single macro-driven source of `cryptsetup` CLI options (names, short flags, type, help, internal type, defaults, allowed actions).
- **Important symbols/config:** Repeated `ARG(...)` entries; action-scoped option arrays referenced via `*_ACTIONS` macros; alias options (`OPT_DUMP_MASTER_KEY`, `OPT_MASTER_KEY_FILE`).
- **Dependencies:** Consumed by enum/options generation in `cryptsetup_args.h` and popt table creation in `cryptsetup.c`.
- **Integration role:** Keeps parser, validation, help text, and option-ID mapping synchronized through X-macro reuse.
- **Risks:** Mis-specified action lists or types can create runtime option acceptance bugs; help/unit text drift impacts UX.
- **Study notes:** For any option behavior, trace: this file entry -> enum ID -> `basic_options_cb` special handling -> `verify_*` constraints.

### `sources/base-system/cryptsetup/src/cryptsetup_args.h`
- **Purpose:** `cryptsetup` action constants, per-option allowed-action macros, and generated option ID enum.
- **Important symbols/config:** action name defines (`OPEN_ACTION`, `FORMAT_ACTION`, etc.), `OPT_*_ACTIONS` matrices, enum generation via `#include "cryptsetup_arg_list.h"`.
- **Dependencies:** `utils_arg_names.h`, `utils_arg_macros.h`, arg list file.
- **Integration role:** Glue between declarative option definitions and runtime checks (`tools_check_args`, verify functions).
- **Risks:** Action matrix errors are easy to introduce and hard to spot without exhaustive CLI tests.
- **Study notes:** Treat this as policy layer (where option is legal) vs `cryptsetup.c` verify layer (cross-option semantic checks).

### `sources/base-system/cryptsetup/src/integritysetup.c`
- **Purpose:** Main CLI for `integritysetup`; supports format/open/close/status/dump/resize workflows for dm-integrity.
- **Important symbols/config:** `_read_keys`, `_wipe_data_device`, action handlers, `action_types[]`, popt callback/parser in `main`.
- **Dependencies:** `cryptsetup.h`, `integritysetup_args.h`, libcryptsetup integrity APIs, uuid, blkid/progress helpers.
- **Integration role:** Parallel frontend to `cryptsetup.c` but focused on integrity metadata, journal/bitmap/inline modes, and integrity-specific activation flags.
- **Risks:** Mode combinatorics (journal vs bitmap vs inline) are constrained by many checks; incorrect key-size/file pairing can break activation/format; resize+wiping paths are interruption-sensitive.
- **Study notes:** Key flow is `main` validations -> action handler; prioritize reading option exclusivity checks near end of `main`.

### `sources/base-system/cryptsetup/src/integritysetup_arg_list.h`
- **Purpose:** X-macro option catalog for `integritysetup`.
- **Important symbols/config:** integrity/journal/bitmap/resize options, defaults (`OPT_INTEGRITY` default `crc32c`, `OPT_SECTOR_SIZE` default 512), action constraints references.
- **Dependencies:** Used by `integritysetup_args.h` for enum/tool arg table and by `integritysetup.c` popt table generation.
- **Integration role:** Declarative source for parser/help/defaults for integrity CLI.
- **Risks:** Unit semantics differ (`bytes`, `SECTORS`, `ms`, `percent`); mismatch can cause silent misconfiguration.
- **Study notes:** Cross-check each key-related option pair with runtime pairing checks in `integritysetup.c`.

### `sources/base-system/cryptsetup/src/integritysetup_args.h`
- **Purpose:** Defines integrity action names, per-option allowed-action macros, option enum, and static `tool_core_args` storage.
- **Important symbols/config:** `DUMP_ACTION/FORMAT_ACTION/...`, `OPT_*_ACTIONS`, generated enum IDs, in-header `tool_core_args[]`.
- **Dependencies:** `utils_arg_names.h`, `utils_arg_macros.h`, `integritysetup_arg_list.h`.
- **Integration role:** Provides both option IDs and backing argument state for the integrity binary.
- **Risks:** `tool_core_args` defined in header is intentional for single-TU usage; reuse in multiple TUs would cause duplicate definitions.
- **Study notes:** Compare with `cryptsetup_args.h`: same pattern but integrity version embeds arg array directly.

### `sources/base-system/cryptsetup/src/meson.build`
- **Purpose:** Meson build definitions for tool executables and source/dependency composition.
- **Important symbols/config:** `get_option('cryptsetup'|'veritysetup'|'integritysetup')`, per-target file lists, dependency arrays, install to `sbindir`.
- **Dependencies:** meson options, `libcryptsetup`, `lib_tools_files`, dependency objects (`popt`, `pwquality`, `passwdqc`, `uuid`, `blkid`).
- **Integration role:** Modern build-system counterpart to `Makemodule.am`; controls target presence and link setup.
- **Risks:** Source/dependency drift against Automake file; option gating differences can produce packaging inconsistencies.
- **Study notes:** Useful to confirm which helper files are shared (`lib_tools_files`) and which are frontend-specific.

### `sources/base-system/cryptsetup/src/utils_arg_macros.h`
- **Purpose:** Accessor/mutator macros for `tool_core_args` with type assertions and alias initialization.
- **Important symbols/config:** `ARG_SET`, `ARG_STR/INT32/UINT32/INT64/UINT64`, `ARG_SET_*`, `ARG_INIT_ALIAS`.
- **Dependencies:** Requires `tool_core_args` shape from `cryptsetup.h`; uses `assert`.
- **Integration role:** Core convenience layer used heavily throughout action code and option parsing.
- **Risks:** Macro side effects and global-state dependence; assertion-based type safety disappears in `NDEBUG` builds.
- **Study notes:** Understanding these macros is required to read `cryptsetup.c` semantics quickly.

### `sources/base-system/cryptsetup/src/utils_arg_names.h`
- **Purpose:** Canonical string constants for long option names across tools.
- **Important symbols/config:** `#define OPT_* "..."` for all shared/front-end-specific flags.
- **Dependencies:** Included by args headers and X-macro lists.
- **Integration role:** Prevents literal-string duplication and keeps option naming consistent across binaries.
- **Risks:** Renaming here without matching arg-list updates breaks CLI compatibility.
- **Study notes:** Acts as vocabulary layer for both cryptsetup and integrity/verity style frontends.

### `sources/base-system/cryptsetup/src/utils_args.c`
- **Purpose:** Generic option parsing and validation helpers over `struct tools_arg`.
- **Important symbols/config:** `tools_parse_arg_value`, `tools_args_free`, `tools_check_args`, internal `action_allowed`.
- **Dependencies:** popt APIs, `tools_string_to_size`, `usage`, `MAX_ACTIONS`.
- **Integration role:** Shared runtime engine behind macro-declared options in both `cryptsetup` and `integritysetup`.
- **Risks:** Parsing correctness is security/UX critical; alias recursion relies on properly initialized alias pointers.
- **Study notes:** Good place to understand numeric parsing boundaries and size-suffix conversion behavior.

### `sources/base-system/cryptsetup/src/utils_blockdev.c`
- **Purpose:** Block-device helper utilities: dm holder lookup, signature probing/wiping, superblock detection, blkid capability.
- **Important symbols/config:** `tools_lookup_crypt_device`, `tools_detect_signatures`, `tools_wipe_all_signatures`, `tools_superblock_block_size`, dm UUID prefix handling.
- **Dependencies:** sysfs, blkid wrapper API (`blk_*`), uuid, filesystem syscalls.
- **Integration role:** Supplies safety checks and auto-detection used during format/open/repair flows.
- **Risks:** Sysfs/path race and device-state sensitivity; destructive signature wiping path must be guarded by caller confirmations.
- **Study notes:** Probe filters (`PRB_FILTER_*`) materially change behavior; trace caller-selected filter to interpret scan results.

### `sources/base-system/cryptsetup/src/utils_key_description.c`
- **Purpose:** Parses and validates volume-key/keyring description syntax for keyring-based operations.
- **Important symbols/config:** `tools_parse_vk_description`, `tools_parse_vk_and_keyring_description`, parser for `--link-vk-to-keyring` `keyring::key` form.
- **Dependencies:** libcryptsetup keyring APIs (`crypt_set_keyring_to_link`), string parsing and allocation helpers.
- **Integration role:** Enables CLI keyring integration for activation/resume/key linking workflows.
- **Risks:** Input grammar is strict and easy to misuse; multi-key constraints (same type/keyring) can reject borderline user input.
- **Study notes:** Error path explicitly maps `-EINVAL` to user-facing “Invalid --link-vk-to-keyring value.”

### `sources/base-system/cryptsetup/src/utils_keyslot_check.c`
- **Purpose:** Post-repair/keyslot randomness heuristic to detect likely keyslot corruption.
- **Important symbols/config:** `luks_check_keyslots`, chi-squared tests (`chisquared_bytes`, `chisquared_bits`), thresholds for 4096-byte and 128-byte windows.
- **Dependencies:** math, keyslot metadata from libcryptsetup (`crypt_keyslot_area`, `crypt_keyslot_get_key_size`), raw device reads.
- **Integration role:** Advisory diagnostic invoked from LUKS repair path to warn about low-entropy overwrite patterns.
- **Risks:** Heuristic can have false positives/negatives; only a hint, not proof of corruption.
- **Study notes:** Skips reencryption-in-progress devices; prints suspected offsets and hexdump command guidance.

### `sources/base-system/cryptsetup/src/utils_luks.c`
- **Purpose:** Shared LUKS-focused helpers for type mapping, activation flags, PBKDF setup, token unlock, keyslot context initialization, JSON token I/O.
- **Important symbols/config:** `luksType/isLUKS1/isLUKS2`, `set_activation_flags`, `set_pbkdf_params`, `luks_try_token_unlock`, `luks_init_keyslot_contexts_by_volume_keys`.
- **Dependencies:** `cryptsetup_args.h` option macros, libcryptsetup keyslot/token/pbkdf APIs, password/file helpers.
- **Integration role:** Core abstraction layer used extensively by `cryptsetup.c` to avoid duplicated LUKS plumbing.
- **Risks:** Combines policy and mechanics; option-derived flags affect many action paths; JSON read/write has size ceiling and signal-sensitive I/O.
- **Study notes:** For activation behavior, read `set_activation_flags` first, then see how actions compose additional flags.

### `sources/base-system/cryptsetup/src/utils_luks.h`
- **Purpose:** Public declarations for LUKS helper functions consumed by frontends.
- **Important symbols/config:** prototypes for format/reencrypt/keyslot/token helper functions and predicates.
- **Dependencies:** forward declarations of cryptsetup structs, stdint/stdbool.
- **Integration role:** Interface boundary between action code (`cryptsetup.c`) and helper implementation (`utils_luks.c` plus reencrypt units).
- **Risks:** Signature drift will break build quickly; semantic drift can be subtler across many call sites.
- **Study notes:** Use as quick index of reusable LUKS helper capabilities.

### `sources/base-system/cryptsetup/src/utils_password.c`
- **Purpose:** Passphrase/key retrieval layer with optional pwquality/passwdqc checks, TTY prompting, timeout handling, and keyfile/stdin support.
- **Important symbols/config:** `tools_get_key`, `crypt_get_key_tty`, `interactive_pass`, compile-time branches `ENABLE_PWQUALITY`/`ENABLE_PASSWDQC`.
- **Dependencies:** termios/select/read/write syscalls, libcryptsetup keyfile reader, optional password-quality libraries.
- **Integration role:** Shared secure input path across all tools and sensitive actions.
- **Risks:** Sensitive memory handling and terminal mode restoration are critical; behavior differs for TTY vs non-TTY/stdin/keyfile and can surprise scripts.
- **Study notes:** `tools_get_key` is the primary entry; verify how `verify` and `pwquality` flags are chosen by callers.

### `sources/base-system/cryptsetup/src/utils_progress.c`
- **Purpose:** Progress reporting for long operations (wipe/reencrypt-like tasks), with human and JSON output modes.
- **Important symbols/config:** `tools_progress`, `tools_time_progress`, `tools_time_progress_json`, ETA/speed calculations, frequency control.
- **Dependencies:** timeval, logging, signal checks, loop-backing helper.
- **Integration role:** Common callback passed into libcryptsetup wipe operations and similar long-running routines.
- **Risks:** ETA/speed are approximations; terminal line clearing behavior differs by mode and can affect scripting/log parsers if misused.
- **Study notes:** `tools_progress_params` fields (`json_output`, `frequency`, `batch_mode`) determine output contract.

