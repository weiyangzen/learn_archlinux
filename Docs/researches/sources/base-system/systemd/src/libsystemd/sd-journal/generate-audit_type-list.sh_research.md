# Research: sources/base-system/systemd/src/libsystemd/sd-journal/generate-audit_type-list.sh

Source group: `group-008706-52f80a5b7cc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/audit-type.c`
- **Purpose:** Thin translation unit that includes generated mapping code (`audit_type-to-name.inc`) for audit type lookup.
- **Important symbols/config:** No local symbols; behavior is entirely generated at build time.
- **Dependencies:** Generated include file must exist and be kept in sync with kernel `linux/audit.h`.
- **Integration role:** Provides runtime implementation backing `audit_type_to_string()` declared in header.
- **Risks/study notes:** If generation pipeline breaks, this file still compiles only if stale `.inc` remains; trace Meson/build rules for regeneration.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/audit-type.h`
- **Purpose:** Public/internal interface for audit type numeric-to-string lookup and fallback formatting.
- **Important symbols/config:** `DECLARE_STRING_TABLE_LOOKUP(audit_type, int)` and `audit_type_name_alloca(type)` macro (`AUDIT%04i` fallback).
- **Dependencies:** `sd-forward.h`, `alloc-util.h`, stack allocator macro `newa`, decimal length helpers.
- **Integration role:** Used by journal/audit presentation paths to display readable audit type names.
- **Risks/study notes:** `sprintf` in macro depends on buffer math correctness; fallback format intentionally DNS-like but may hide unknown enum provenance.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/audit_type-to-name.awk`
- **Purpose:** Code generator producing C switch mapping `AUDIT_*` constants to string names.
- **Important symbols/config:** Emits `audit_type_to_string(int type)` with `default: NULL`.
- **Dependencies:** Input list format from generation script; kernel header naming conventions.
- **Integration role:** Generates source included by `audit-type.c`, decoupling mapping from handwritten tables.
- **Risks/study notes:** Assumes first column is symbol suffix; malformed input silently generates bad/partial mapping.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/catalog.c`
- **Purpose:** Implements journal message catalog import, merge, binary database write/read, lookup, and listing.
- **Important symbols/config:** `CatalogHeader`, `CatalogItem`, signature `"RHHHKSLP"`, language handling, `catalog_update/get/list`.
- **Dependencies:** `OrderedHashmap`, `strbuf`, `sd-id128`, mmap/filesystem helpers, endian helpers, locale (`LC_MESSAGES`).
- **Integration role:** Builds and serves message catalog entries keyed by `sd_id128_t` + language, consumed by journal tooling for richer messages.
- **Risks/study notes:**  
  - Merge behavior (`combine_entries`) prioritizes first body then second; header/body parsing is line-structure sensitive.  
  - Language parsing limits (31 bytes) and filename-derived defaults can cause subtle mismatches/warnings.  
  - Binary file validation is strict but lookup pointer arithmetic depends on header/item offsets; corruption handling paths are important to test.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/catalog.h`
- **Purpose:** API surface for catalog import/update/query/list helpers.
- **Important symbols/config:** `catalog_import_file`, `catalog_update`, `catalog_get`, `catalog_list`, `catalog_list_items`, `catalog_file_lang`.
- **Dependencies:** `sd-forward.h` types (`OrderedHashmap`, `sd_id128_t`, etc.).
- **Integration role:** Header bridge between catalog implementation and journal CLI/library callers.
- **Risks/study notes:** No explicit ownership docs in header; confirm caller frees returned strings and handles mixed success return codes.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/fsprg.c`
- **Purpose:** Implements seekable forward-secure pseudorandom generator (FSPRG) for journal sealing key evolution.
- **Important symbols/config:** `FSPRG_GenMK`, `GenState0`, `Evolve`, `Seek`, `GetKey`; secpar validation (16..16384, step 16); SHA-256 hash; CRT math.
- **Dependencies:** libgcrypt MPI/MD APIs via wrappers, `initialize_libgcrypt`, memory zeroing.
- **Integration role:** Cryptographic core used by journal authentication layer to derive per-epoch HMAC keys.
- **Risks/study notes:**  
  - Heavy reliance on asserts and variable-length stack buffers (`uint8_t buf[buflen]`) in crypto internals.  
  - Returns `-EOPNOTSUPP` when `HAVE_GCRYPT` off; callers must degrade cleanly.  
  - Deterministic seed paths are security-sensitive; seed management quality dominates effective security.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/fsprg.h`
- **Purpose:** Declares FSPRG API and recommended parameters.
- **Important symbols/config:** `FSPRG_RECOMMENDED_SECPAR 1536`, `FSPRG_RECOMMENDED_SEEDLEN 12`, byte-size helper APIs.
- **Dependencies:** `sd-forward.h` for fixed-width types/annotations.
- **Integration role:** Contract consumed by journal sealing/authentication code.
- **Risks/study notes:** Seed length recommendation is small by modern DRBG norms; study threat model and historical compatibility constraints.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/generate-audit_type-list.sh`
- **Purpose:** Build-time extractor of numeric `AUDIT_*` constants from preprocessor macros.
- **Important symbols/config:** Filters out `FIRST/LAST` marker macros; regex expects exactly 4-digit numeric values; sorted by numeric column.
- **Dependencies:** Compiler preprocessor, `linux/audit.h`, `grep`, `sed`, `sort`.
- **Integration role:** Feeds AWK generator input for stable audit type mapping.
- **Risks/study notes:** Regex strictness may drop valid future constants (non-4-digit or expression-valued defines).

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/journal-authenticate.c`
- **Purpose:** Journal sealing/authentication logic: HMAC tag creation, FSPRG epoch handling, FSS state loading/parsing.
- **Important symbols/config:** `journal_file_append_tag`, `journal_file_hmac_*`, `journal_file_fsprg_*`, `journal_file_fss_load`, `FSS_HEADER_SIGNATURE` checks.
- **Dependencies:** `fsprg`, `gcrypt-util`, journal object model (`journal-def.h`, `journal-file.h`), mmap/time helpers.
- **Integration role:** Enforces tamper-evident chain for sealed journals and synchronizes key evolution with time epochs.
- **Risks/study notes:**  
  - Correctness depends on strict ordering of `hmac_put_header/object` calls and tag append timing.  
  - `journal_file_parse_verification_key` parsing is format-sensitive (`seed/start-interval` hex style).  
  - FSS file mapping and state mutation are high-impact; corruption or host mismatch disables sealing paths.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/journal-authenticate.h`
- **Purpose:** Declares journal authentication/sealing operations.
- **Important symbols/config:** Tag append APIs, HMAC setup/update APIs, FSS load/parse APIs, FSPRG evolve/seek, next-evolve scheduling helper.
- **Dependencies:** `journal-file.h`, shared forward types.
- **Integration role:** Interface used by journal write/open paths.
- **Risks/study notes:** API mostly mutation-heavy and order-dependent; call sequencing should be documented/tested in higher layers.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/journal-def.h`
- **Purpose:** Canonical on-disk journal and FSS format definitions, limits, flags, and object/header layouts.
- **Important symbols/config:** `ObjectType`, compression flags, `Header`, `Object` union variants, `TagObject`, `FSSHeader`, compatibility/incompatibility bitmasks, max size macros.
- **Dependencies:** endian wrappers, `sd-id128`, compile-time feature flags (`HAVE_XZ/LZ4/ZSTD/GCRYPT`).
- **Integration role:** Shared ABI contract for all journal read/write/verify/auth components and external format docs.
- **Risks/study notes:** Packed struct compatibility is critical; any field/order/size drift is format-breaking and must align with documented format versioning.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/journal-file.c`
- **Purpose:** Core journal file engine: open/verify/init, allocation, object append/link/find, compression, iteration/bisection, rotation, metrics, diagnostics.
- **Important symbols/config:** Hash table defaults, file sizing/rotation thresholds, object/header validators, entry-array algorithms, chain cache, keyed hash/compression env toggles.
- **Dependencies:** Broad: mmap cache, hashing (jenkins+siphash), compression backends, gcrypt sealing hooks, fs/stat/xattr/chattr utilities, sd-event.
- **Integration role:** Central implementation used by journald and libsystemd journal readers/writers.
- **Risks/study notes:**  
  - Very high complexity; multiple corruption-recovery branches and mixed return-value conventions (`FIXME` markers present).  
  - Concurrency/offline thread state machine and mmap invalidation handling are subtle failure points.  
  - Compact vs regular format dual-path logic affects offsets/item sizes across many helpers; regression tests should cover both modes.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/journal-file.h`
- **Purpose:** Public/internal declarations for `JournalFile` operations, structures, flags, macros, and inline helpers.
- **Important symbols/config:** `JournalFile`, `JournalMetrics`, navigation/search APIs, format flag macros (`JOURNAL_HEADER_*`), compression conversion helpers.
- **Dependencies:** `journal-def.h`, `mmap-cache.h`, compression/gcrypt headers, endian helpers.
- **Integration role:** Primary interface contract for journal file manipulation across sd-journal internals.
- **Risks/study notes:** Header encodes many invariants in macros/inlines; incorrect caller assumptions about compact mode or ownership can cause silent corruption.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-journal/journal-internal.h`
- **Purpose:** Internal `sd_journal` state model and match/location/directory helper types.
- **Important symbols/config:** `JOURNAL_FILES_MAX`, `JOURNAL_LOG_RATELIMIT`, `Match` tree model, `Location`, `Directory`, `NewestByBootId`, `sd_journal` struct fields.
- **Dependencies:** `journal-file.h`, list/hash/prioq abstractions, time utilities.
- **Integration role:** Glue state for higher-level journal iteration, filtering, inotify invalidation tracking, unique-field enumeration.
- **Risks/study notes:** Large mutable state surface; invalidation counters and file-lost flags indicate many edge cases in incremental iteration logic.

