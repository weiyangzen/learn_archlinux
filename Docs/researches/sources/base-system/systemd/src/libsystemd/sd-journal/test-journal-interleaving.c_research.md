# Research: sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-interleaving.c

Source group: `group-008708-6db3491a34f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-journal/sd-journal.c`
- **Purpose:** Main `sd_journal` implementation: open/discover journals, build match expressions, seek/cursor APIs, iterate merged entries across files, expose data/fields/unique values, and process change notifications.
- **Important symbols/config:** `Match` tree (`AND/OR/DISCRETE`), `Location` (`HEAD/TAIL/SEEK/DISCRETE`), `Directory` watch state, `newest_by_boot_id` prioq index; flags like `SD_JOURNAL_ASSUME_IMMUTABLE`, `LOCAL_ONLY`, `RUNTIME_ONLY`, namespace flags; `DEFAULT_DATA_THRESHOLD`, `JOURNAL_FILES_RECHECK_USEC`.
- **Dependencies:** Heavy reliance on `journal-file.*` primitives (object movement/lookups/cutoffs), `ordered_hashmap/hashmap/prioq`, `inotify`, `id128`, mmap cache, catalog lookup, and utility parsers.
- **Integration role:** This is the high-level read/query engine on top of low-level journal file objects; used by API consumers (`journalctl`, libraries, tests) as the canonical traversal/filtering surface.
- **Risks:** Very stateful logic (current file/location, per-file candidate locations, match-tree levels) plus multi-file ordering heuristics can be fragile; correctness depends on tie-breakers (`seqnum`, boot ordering, realtime, xor hash) and robust handling of rotated/corrupt/disappearing files.
- **Study notes:** Trace key paths: `sd_journal_add_match()` → `find_location_with_matches()`/`next_for_match()` → `real_journal_next()`; separately trace discovery/watch lifecycle: `add_root_directory()`/`add_directory()`/`add_any_file()` → `sd_journal_wait()`/`sd_journal_process()`.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-audit-type.c`
- **Purpose:** Smoke test for audit-type string mapping utilities.
- **Important symbols/config:** `audit_type_name_alloca()`, `audit_type_to_string()`, loop up to `AUDIT_KERNEL`.
- **Dependencies:** `linux/audit.h`, `audit-type.h`, test harness macros.
- **Integration role:** Verifies audit label conversion behavior used when rendering audit-related fields.
- **Risks:** Minimal coverage; mostly output inspection, not strict assertions on all mappings.
- **Study notes:** Good for confirming expected naming path and stack-allocation helper usage.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-catalog.c`
- **Purpose:** Validates catalog import/merge/lang parsing/update/list/get behavior.
- **Important symbols/config:** `catalog_import_file`, `catalog_update`, `catalog_list`, `catalog_get`, `catalog_file_lang`; `setlocale(LC_ALL, "de_DE.UTF-8")`.
- **Dependencies:** catalog subsystem, ordered hashmap, tempfile/fd helpers, `sd-messages.h`.
- **Integration role:** Exercises message catalog lookup pipeline used by `sd_journal_get_catalog`.
- **Risks:** Locale/catalog-dir assumptions can vary by environment; some checks rely on installed catalog data presence.
- **Study notes:** Focus on merge semantics (header override + payload inheritance) and filename language extraction rules.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-append.c`
- **Purpose:** Corruption-resilience test: flip bits in journal bytes, reopen, and try appending repeatedly.
- **Important symbols/config:** CLI options (`--start-offset`, `--iterations`, `--corrupt-step`, `--sequential`, `--run-one`), `journal_file_append_entry`, reopen loop.
- **Dependencies:** journal file layer, mmap cache, random parsing helpers, filesystem tempdir setup.
- **Integration role:** Fuzz-like robustness check for write path under damaged files.
- **Risks:** Not validating semantic correctness after corruption; success criterion is mostly “no crash/assert”.
- **Study notes:** Useful reproducer harness via logged offset/step + single-shot mode.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-dump.c`
- **Purpose:** CLI-like utility test to open journal files and print headers.
- **Important symbols/config:** `journal_file_open`, `journal_file_print_header`, `pager_open`.
- **Dependencies:** journal-file API, pager, argument vector helpers.
- **Integration role:** Simple diagnostics path for inspecting file metadata.
- **Risks:** No deep validation; mainly checks open/print path tolerates per-file errors and continues.
- **Study notes:** Demonstrates `RET_GATHER` pattern for best-effort multi-file processing.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-enum.c`
- **Purpose:** Basic API enumeration test with matches and backward iteration.
- **Important symbols/config:** Opens with `SD_JOURNAL_LOCAL_ONLY | SD_JOURNAL_ASSUME_IMMUTABLE`; matches `_TRANSPORT=syslog` and `_UID=0`.
- **Dependencies:** public `sd-journal` API and test harness.
- **Integration role:** Verifies end-to-end filtering + `sd_journal_get_data("MESSAGE")`.
- **Risks:** Host-dependent output/data availability; no strict count beyond first 10.
- **Study notes:** Good minimal example of match + backwards traversal.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-file.c`
- **Purpose:** Unit tests for `journal_file_parse_uid_from_filename`.
- **Important symbols/config:** Expected errors (`-EISDIR`, `-EREMOTE`, `-EINVAL`, `-ENXIO`) and valid parse for `user-1000.journal`.
- **Dependencies:** `journal-file.h`, test macros.
- **Integration role:** Guards filename-based user-journal classification logic.
- **Risks:** Narrow scope; does not cover all filename permutations.
- **Study notes:** Clarifies contract: archived/disposed-like names are intentionally treated as “remote/non-online”.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-flush.c`
- **Purpose:** Copies entries from source journals into a new journal, then tests archive/offline transitions and object readability boundaries.
- **Important symbols/config:** `journal_file_copy_entry`, `journal_file_archive`, `journal_file_set_offline`, `SYSTEMD_JOURNAL_COMPACT` toggles.
- **Dependencies:** both high-level `sd_journal` iteration and low-level `journal_file_*` copy/archive APIs.
- **Integration role:** Regression coverage for flush/migration-like workflows and post-archive object handling.
- **Risks:** Environment-dependent source journal availability; accepts several errors for corrupted/rotated entries by design.
- **Study notes:** Pay attention to offset scanning after `tail_end_by_mmap()` to validate object-space integrity expectations.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-init.c`
- **Purpose:** Repeated open/close and fork-safety (`origin_id`) checks.
- **Important symbols/config:** Loop count argument, `sd_journal_open`, `sd_journal_open_directory`, child process expects `-ECHILD`.
- **Dependencies:** process fork helpers, journal internals (`LocationType` check), test harness.
- **Integration role:** Ensures handle invalidation semantics across process boundaries.
- **Risks:** Mostly behavioral assertions, not stress on content parsing.
- **Study notes:** Confirms post-fork operations are rejected while pre-fork state remains unchanged.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-interleaving.c`
- **Purpose:** Comprehensive correctness suite for multi-file ordering, seek/skip/cursor behavior, boot-id navigation, seqnum logic, and time-based seeking.
- **Important symbols/config:** synthetic entries across multiple files/boot IDs, `JOURNAL_STRICT_ORDER`, cursor roundtrip tests, `journal_get_boots`/`journal_find_boot`, generic bisect verification helpers.
- **Dependencies:** broad: `sd-journal` APIs + `journal_file_*` internals + vacuum/rotation/util layers.
- **Integration role:** Core regression net for the complex merge/ordering algorithms implemented in `sd-journal.c`.
- **Risks:** Large, stateful test surface; failures can be subtle and environment/timing sensitive.
- **Study notes:** High-value file for understanding expected semantics of seek/next/previous across boots, realtime regressions, and matched subsets.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-match.c`
- **Purpose:** Validates match input validation and boolean expression construction/serialization.
- **Important symbols/config:** invalid/valid `FIELD=VALUE` cases, conjunction/disjunction layering, expected canonical expression string.
- **Dependencies:** `sd-journal` public match APIs + internal `journal_make_match_string`.
- **Integration role:** Directly tests match-tree building logic used by runtime filtering.
- **Risks:** String-form assertion is strict; sensitive to internal ordering/canonicalization changes.
- **Study notes:** Useful map for understanding 4-level term hierarchy in `sd_journal_add_match`.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-send.c`
- **Purpose:** Exercises journald send APIs (`print`, `send`, `sendv`, `perror`) including size boundaries and binary/newline payloads.
- **Important symbols/config:** `LONG_LINE_MAX` boundary check (`ENOBUFS`), huge field (`HUGE_SIZE`), duplicated keys, test of macro-wrapped and raw `sd_journal_sendv`.
- **Dependencies:** send path (`journal-send.h`), libc `syslog`, fd cleanup helper.
- **Integration role:** Validates client-side emission paths to journald socket.
- **Risks:** Mostly return-code checks; does not verify persisted journal content in this test.
- **Study notes:** Highlights practical constraints on message formatting and field size handling.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-stream.c`
- **Purpose:** Builds multi-file journal dataset and validates matching, cursor consistency, full enumeration, and unique-field enumeration.
- **Important symbols/config:** `N_ENTRIES=200`, fields `NUMBER`/`MAGIC`, toggles `SYSTEMD_JOURNAL_KEYED_HASH` and `SYSTEMD_JOURNAL_COMPACT`.
- **Dependencies:** low-level writer (`journal_file_append_entry`) plus high-level reader APIs.
- **Integration role:** End-to-end cross-check that read-side logic stays correct under different hashing/compaction modes.
- **Risks:** Depends on `/etc/machine-id`; some checks are print-driven rather than asserting all values.
- **Study notes:** Good practical trace for how match filters impact traversal and cursor verification.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-verify.c`
- **Purpose:** Integrity verification test for journal files, including bit-flip tampering detection and optional sealing-key verification.
- **Important symbols/config:** `N_ENTRIES=6000`, `bit_toggle`, `journal_file_verify`, optional gcrypt path with test key, CI-limited iterations.
- **Dependencies:** journal verify/authentication paths, mmap cache, random entry generation.
- **Integration role:** Security/integrity regression coverage for corruption and seal verification.
- **Risks:** Brute-force bit toggling is expensive in full mode; behavior varies with seal support/build flags.
- **Study notes:** Distinguishes unsealed vs sealed detection guarantees; logs potentially undetected flips in exhaustive mode.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-journal.c`
- **Purpose:** Core journal-file functional tests: empty/non-empty files, entry lookup by data/seqnum, rotation, sealing/compression behaviors, compression-threshold boundary checks.
- **Important symbols/config:** `JOURNAL_COMPRESS`, `JOURNAL_SEAL`, optional `HAVE_GCRYPT` tag append, `SYSTEMD_JOURNAL_COMPACT` toggles.
- **Dependencies:** `journal-file` APIs, vacuum cleanup, timestamp/id helpers.
- **Integration role:** Broad foundational coverage for low-level journal file operations that `sd-journal` depends on.
- **Risks:** Some branches compile-time gated (`HAVE_COMPRESSION`, `HAVE_GCRYPT`); behavior can differ by build config.
- **Study notes:** Especially useful for learning expected semantics of `next_entry`, `find_data_object`, `move_to_entry_by_seqnum`, and rotate lifecycle.

## `sources/base-system/systemd/src/libsystemd/sd-journal/test-mmap-cache.c`
- **Purpose:** Validates mmap cache fd mapping behavior and pointer consistency across adjacent lookups.
- **Important symbols/config:** `mmap_cache_add_fd`, `mmap_cache_fd_get`, pointer arithmetic assertions.
- **Dependencies:** `mmap-cache` and tempfile/fd helpers.
- **Integration role:** Supports confidence in shared mapping layer used heavily by journal file parsing.
- **Risks:** Tiny scope; does not stress eviction/pinning complexity.
- **Study notes:** Good starter for understanding cache window reuse expectations.

