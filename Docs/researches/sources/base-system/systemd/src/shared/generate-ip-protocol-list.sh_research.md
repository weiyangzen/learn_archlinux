# Research: sources/base-system/systemd/src/shared/generate-ip-protocol-list.sh

Source group: `group-008814-1ef2c4a5f4d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/format-table.c`
- Purpose: Core typed table engine for systemd CLI output, handling cell storage, formatting, sorting, width allocation, ANSI/color/URL styling, and JSON export.
- Important symbols/configuration: `Table`, `TableData`, `TableCell` indirection; `TableDataType`-driven unions; per-cell layout knobs (`minimum_width`, `maximum_width`, `weight`, `align_percent`, `ellipsize_percent`, `cell_height_max`), display/sort/reverse maps, vertical mode, and ersatz empty rendering.
- Dependencies/integration: Heavily integrates with UTF-8 width logic, ANSI helpers, pager/terminal capabilities, path/version/net/address formatters, ID128/user/group/dev helpers, and `sd_json_variant` for machine-readable output.
- Risks: Complex width-compression/expansion passes and shared `TableData` refcount dedup logic are correctness-sensitive; varargs API (`table_add_many_internal`) is type/order fragile; mixed ANSI/width handling can regress alignment.
- Study notes: Follow lifecycle path `table_add_cell*` → `table_data_format*` → `table_print_full` / `table_to_json`; focus on dedup/mutation (`table_dedup_cell`, `table_update`) and sorting comparator chain (`table_data_compare`).

## `sources/base-system/systemd/src/shared/format-table.h`
- Purpose: Public API for building/formatting/printing/exporting typed tables.
- Important symbols/configuration: `TableDataType` enum includes both data types and inline mutation commands (`TABLE_SET_*`) for `table_add_many`; `TableErsatz` controls empty rendering policy.
- Dependencies/integration: Exposes JSON (`sd-json.h`) and pager-aware print helpers; used broadly by user-facing commands.
- Risks: Varargs macros (`table_new`, `table_add_many`, `table_set_display/sort`) require strict caller discipline; wrong type/value pairing can assert/fail at runtime.
- Study notes: Treat this as the contract for `format-table.c`; map each setter/print helper to internal behavior when debugging output.

## `sources/base-system/systemd/src/shared/fsck-util.h`
- Purpose: Defines fsck(8)-compatible bitmask exit codes.
- Important symbols/configuration: `FSCK_*` constants mirror upstream semantics (corrected, reboot required, uncorrected, operational/syntax/user/lib errors).
- Dependencies/integration: Shared by generator/mount logic that interprets fsck outcomes.
- Risks: Bitmask semantics can be misread as mutually exclusive codes.
- Study notes: Verify call sites combine/test bits rather than equality-checking single values.

## `sources/base-system/systemd/src/shared/fstab-util.c`
- Purpose: Utilities for fstab policy, parsing, option filtering, and device-node normalization.
- Important symbols/configuration: `fstab_enabled_full()` cache + kernel cmdline override; libmount-backed queries (`fstab_has_fstype`, mount-point checks); `fstab_filter_options()` multi-output parser; tag translation (`LABEL=`, `UUID=` → `/dev/disk/by-*`).
- Dependencies/integration: Relies on libmount (conditional), cmdline parsing, path/device helpers, and is consumed by generators/mount handling.
- Risks: Option parser has dual fast/allocating paths and escape handling complexity; global static cache (`cached`) is process-global state; behavior differs when `HAVE_LIBMOUNT` is off.
- Study notes: Start with `fstab_filter_options()` and `fstab_is_mount_point_full()` since many higher-level behaviors depend on them.

## `sources/base-system/systemd/src/shared/fstab-util.h`
- Purpose: Public interface for fstab checks, option extraction, and node/path helpers.
- Important symbols/configuration: Inline helpers (`fstab_enabled`, `fstab_test_option`, `fstab_test_yes_no_option`, mount-point wrappers).
- Dependencies/integration: Thin contract over `fstab-util.c`; used by generators and mount-related code.
- Risks: `fstab_test_yes_no_option()` depends on option ordering conventions (last match wins).
- Study notes: Use this header to discover canonical option-query APIs instead of ad-hoc parsing.

## `sources/base-system/systemd/src/shared/generate-dns_type-gperf.py`
- Purpose: Build-time generator for gperf name→ID maps from DNS type token lists.
- Important symbols/configuration: CLI args `name`, `prefix`, `input`; emits gperf struct and entries with `_`→`-` normalization.
- Dependencies/integration: Part of code generation pipeline for resolver/type lookup tables.
- Risks: Assumes input line format and no extra validation; malformed lines pass through.
- Study notes: Check paired list-extraction scripts when updating DNS enum sources.

## `sources/base-system/systemd/src/shared/generate-dns_type-list.sed`
- Purpose: Extract DNS type enum names from preprocessor output/text.
- Important symbols/configuration: Regex `s/.* DNS_TYPE_(\w+).*/\1/p`.
- Dependencies/integration: Feeds the Python gperf generator.
- Risks: Regex is format-sensitive; changes in upstream macro formatting can silently break extraction.
- Study notes: Keep this synchronized with actual enum definition formatting in headers.

## `sources/base-system/systemd/src/shared/generate-ip-protocol-list.sh`
- Purpose: Build-time extraction of `IPPROTO_*` constants via compiler macros.
- Important symbols/configuration: Uses `$CC -dM -include netinet/in.h`, then `awk`/`sed` to strip prefix.
- Dependencies/integration: Requires compiler and libc headers; outputs protocol-name list for generated lookup tables.
- Risks: Toolchain/header differences may alter macro set; strict `set -eu -o pipefail` will fail hard.
- Study notes: Repro issues by running command manually with the same compiler flags.

## `sources/base-system/systemd/src/shared/generate-syscall-list.py`
- Purpose: Convert line-based syscall names into C NULSTR literal entries.
- Important symbols/configuration: Emits `"name\0"` per line from input file.
- Dependencies/integration: Used in compile-time table generation.
- Risks: No trimming/validation beyond `strip()`, so empty/invalid lines can propagate.
- Study notes: Inspect upstream source list quality when generated outputs look odd.

## `sources/base-system/systemd/src/shared/generator.c`
- Purpose: Shared primitives for systemd generators that emit unit files, drop-ins, symlinks, and mount/fs-related dependency wiring.
- Important symbols/configuration: Unit file creation (`generator_open_unit_file_full`), symlink/ordering helpers, fsck dependency logic, timeout drop-ins, network-device deps, mkfs/mkswap/growfs/pcrfs/validatefs/quota hooks, cryptsetup/verity unit section emitters, logging setup, `parse_gpt_auto_root`.
- Dependencies/integration: Central integration point across fstab parsing, initrd detection, unit-name/path escaping, drop-in writing, special target names, and kernel/env inputs.
- Risks: Direct file generation and symlink creation can produce subtle boot-order bugs; branch-heavy initrd/root special-cases are easy to regress; relies on many helpers returning sanitized names.
- Study notes: Trace one end-to-end scenario (e.g., `/etc/fstab` line → generated mount/fsck/drop-ins) to understand integration behavior.

## `sources/base-system/systemd/src/shared/generator.h`
- Purpose: Public API for generator helpers and main-entry macro.
- Important symbols/configuration: `DEFINE_MAIN_GENERATOR_FUNCTION` bootstraps logging + positional arg contract; declares all hook/write helpers; `GptAutoRoot` enum and parser.
- Dependencies/integration: Included by concrete generator binaries.
- Risks: Macro-enforced argc contract (`2` or `4`) must match caller conventions.
- Study notes: Use as map of reusable generator operations before implementing new generator logic.

## `sources/base-system/systemd/src/shared/geneve-util.c`
- Purpose: String conversion table for Geneve DF mode enum.
- Important symbols/configuration: `geneve_df_table`, `DEFINE_STRING_TABLE_LOOKUP(geneve_df, GeneveDF)`.
- Dependencies/integration: Used by netdev config parsing/serialization.
- Risks: Enum/table drift if kernel constants change.
- Study notes: Minimal file; check header and call sites for full context.

## `sources/base-system/systemd/src/shared/geneve-util.h`
- Purpose: Geneve DF enum wrapper and lookup declarations.
- Important symbols/configuration: `GeneveDF` mirrors Linux `GENEVE_DF_*`; lookup API declaration.
- Dependencies/integration: Depends on `<linux/if_link.h>` constants.
- Risks: Compile-time dependency on kernel headers/constant availability.
- Study notes: Keep synchronized with kernel enum expansion.

## `sources/base-system/systemd/src/shared/gnutls-util.c`
- Purpose: Runtime dynamic loader for optional GnuTLS support.
- Important symbols/configuration: `dlopen_gnutls(log_level)` resolves required symbols into `DLSYM_PROTOTYPE` pointers from `libgnutls.so.30`.
- Dependencies/integration: Uses systemd `sd-dlopen` abstraction and ELF-note metadata; callers can gate TLS features on load success.
- Risks: ABI lock to SONAME `libgnutls.so.30`; partial symbol mismatch fails feature activation.
- Study notes: Review caller error handling to ensure clean fallback when TLS is unavailable.

## `sources/base-system/systemd/src/shared/gnutls-util.h`
- Purpose: Public declarations for dynamic GnuTLS loading and symbol pointers.
- Important symbols/configuration: Conditional `HAVE_GNUTLS` exports, macro `#undef gnutls_free` workaround for function-like macro collision.
- Dependencies/integration: Bridges native gnutls headers with systemd dlsym indirection.
- Risks: Macro/typedef conflicts if header include order changes.
- Study notes: Important for understanding how systemd avoids hard link-time dependency on GnuTLS.

## `sources/base-system/systemd/src/shared/gpt.c`
- Purpose: GPT partition-type knowledge base and probing/parsing helpers.
- Important symbols/configuration: Partition designator helpers (verity/data mappings), large `gpt_partition_type_table` with architecture aliases, UUID/string conversion, feature predicates (`knows_read_only/growfs/no_auto/has_filesystem`), low-level GPT header signature checks and `gpt_probe()`.
- Dependencies/integration: Depends on `sd-id128`, architecture abstraction, UTF conversion, and is used by auto-discovery/generator/storage tooling.
- Risks: Alias/canonical-name ordering is intentional and fragile; GPT probe validates limited invariants and can fail on unusual disk layouts; endian/size arithmetic must stay strict.
- Study notes: Study `gpt_partition_type_from_string()` alias resolution and `gpt_probe()` sector-size detection loop for correctness assumptions.

## `sources/base-system/systemd/src/shared/gpt.h`
- Purpose: GPT shared types, enums, and API declarations.
- Important symbols/configuration: `PartitionDesignator`, `GptPartitionType`, on-disk packed structs `GptPartitionEntry`/`GptHeader`, helpers/macros for UUID-to-string and verity classification.
- Dependencies/integration: Exports `sd-gpt.h` and endian-safe wire structs for parsers.
- Risks: Packed struct layout and field sizes are ABI-sensitive for disk parsing.
- Study notes: Use this header as authoritative schema for GPT-related callers.

## `sources/base-system/systemd/src/shared/group-record.c`
- Purpose: JSON-backed group identity record lifecycle: allocate/load/augment/clone/match/disposition helpers.
- Important symbols/configuration: `GroupRecord` refcount object; JSON dispatch tables for core/privileged/per-machine/binding/status sections; augmentation of `group_name@realm`; matching against `UserDBMatch`.
- Dependencies/integration: Integrates deeply with `sd_json_variant` dispatch, user/group validation helpers, uid/gid classification, and userdb lookup flows.
- Risks: `group_record_load()` can leave partial state on failure (documented); override ordering (`perMachine`/`binding`/`status` after base parse) is subtle; mask/flag semantics must remain consistent.
- Study notes: Follow parse pipeline in order and inspect `group_record_disposition()` inference rules for implicit behavior.

## `sources/base-system/systemd/src/shared/group-record.h`
- Purpose: Public struct/API for group records.
- Important symbols/configuration: `GroupRecord` fields include identity, metadata, members/admins/password hashes, backing JSON; build/clone/match utilities.
- Dependencies/integration: Tied to `user-record` flags/masks and userdb query filters.
- Risks: Exposed struct fields enable broad direct access; callers must honor ownership/refcount semantics.
- Study notes: Prefer API helpers (`group_record_match`, `group_record_disposition`) over reimplementing logic in callers.

## `sources/base-system/systemd/src/shared/help-util.c`
- Purpose: Standardized formatting helpers for `--help` output.
- Important symbols/configuration: `help_cmdline`, `help_abstract`, `help_section`, `help_man_page_reference`; ANSI styling and clickable man-page URL generation.
- Dependencies/integration: Used by command-line tools for consistent UX.
- Risks: Output assumes terminal ANSI support expectations; low risk.
- Study notes: Keep usage order consistent with file comments (cmdline → abstract → sections → man reference).

## `sources/base-system/systemd/src/shared/help-util.h`
- Purpose: Public declarations for help-text formatting helpers.
- Important symbols/configuration: Four small rendering APIs.
- Dependencies/integration: Included by binaries implementing `--help`.
- Risks: None significant.
- Study notes: Tiny API, mostly convention-enforcing.

## `sources/base-system/systemd/src/shared/hibernate-util.c`
- Purpose: Discover/validate hibernation resume target, inspect swap/layout details, and manage resume configuration.
- Important symbols/configuration: `read_fiemap()` extent gathering (including XFS behavior), `/sys/power/resume*` parsing, `/proc/swaps` parsing, swapfile dev/offset derivation (Btrfs special handling), `find_suitable_hibernation_device_full()`, safety check `hibernation_is_safe()`, resume writers and EFI var cleanup.
- Dependencies/integration: Uses blockdev/btrfs/stat/proc-cmdline/EFI helpers and kernel interfaces (`FIEMAP`, `/proc/swaps`, `/sys/power/*`).
- Risks: Security-sensitive selection logic (must only use trusted active swap/resume config); filesystem-specific extent logic may fail on edge setups; threshold heuristic (`0.98`) can reject borderline systems.
- Study notes: Read the long security comment near device selection; then trace decision tree for resume-config-set vs auto-selection paths.

## `sources/base-system/systemd/src/shared/hibernate-util.h`
- Purpose: Public hibernation utility interface.
- Important symbols/configuration: `HibernationDevice` (`devno`, page `offset`, `path`), discovery/safety/write APIs, and test-only `read_fiemap()` exposure.
- Dependencies/integration: Consumed by sleep/hibernate orchestration paths.
- Risks: Callers must release `HibernationDevice.path` via `hibernation_device_done`.
- Study notes: Return-value contract of `find_suitable_hibernation_device_full()` is important (`>0` means explicit resume config matched).

## `sources/base-system/systemd/src/shared/hostname-setup.c`
- Purpose: Hostname sourcing, normalization, wildcard substitution, setting, and retrieval (including namespace-aware reads).
- Important symbols/configuration: Source precedence in `hostname_setup()` (kernel cmdline `systemd.hostname` → `/etc/hostname` with wildcard substitution → credential `system.hostname` → existing kernel hostname → default); source hint file management; wildcard `?` replacement via SipHash(machine-id,counter); `gethostname_full()` flags; `pidref_gethostname_full()` cross-UTS namespace helper.
- Dependencies/integration: Integrates with credentials, cmdline, initrd detection, sd_notify, namespace/pidref helpers, machine-id, and hostname validators.
- Risks: Hostname validity/normalization and fallback semantics are subtle; namespace fork/setns flow is complex; wildcard substitution intentionally avoids exposing raw machine-id.
- Study notes: Focus on precedence and `GetHostnameFlags` behavior, then review namespace retrieval path for process-isolation tooling.

## `sources/base-system/systemd/src/shared/hostname-setup.h`
- Purpose: Public API/types for hostname setup and querying.
- Important symbols/configuration: `HostnameSource`, `GetHostnameFlags`, helpers for strict/default/short hostname retrieval, setup/update APIs.
- Dependencies/integration: Used by early boot and host management paths.
- Risks: Caller confusion around fallback/localhost acceptance flags can cause unexpected hostname choices.
- Study notes: Use provided inline wrappers (`gethostname_strict`, `gethostname_short_malloc`) to avoid flag mistakes.

