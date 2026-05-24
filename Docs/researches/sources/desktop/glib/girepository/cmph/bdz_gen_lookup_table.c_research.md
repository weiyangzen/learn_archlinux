# Research: sources/desktop/glib/girepository/cmph/bdz_gen_lookup_table.c

Source group: `group-009822-87b9da4f5d89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/girepository/cmph/README-CMPH-IMPORT.txt`
- **Purpose:** Records provenance of the vendored CMPH snapshot (revision `bfdcc3a...`) and that only `COPYING` + `src/*.[ch]` were imported.
- **Integration role:** Acts as legal/audit metadata for the GLib vendored copy.
- **Risk/study note:** This is a **partial import** by design; missing upstream files/features should be treated as intentional unless a build/runtime gap appears.

### `sources/desktop/glib/girepository/cmph/bdz.c`
- **Purpose:** Full BDZ minimal perfect hash implementation (build, search, serialize, packed search).
- **Key symbols/config:** `UNASSIGNED=3`, `bdz_lookup_table`, `b`/`k` rank parameters, defaults `c=1.23`, `b=7`; mapping → assigning → ranking pipeline.
- **Dependencies/integration:** Uses `hash_state_*`, `hash_vector`, `bitbool` macros, CMPH core structs/types.
- **Risks/study notes:** Manual memory/error handling is dense; `bdz_remove_edge` hard-exits on inconsistency; many allocations unchecked; good candidate for fuzzing/ASan.

### `sources/desktop/glib/girepository/cmph/bdz.h`
- **Purpose:** Public BDZ API declarations (config, build, search, dump/load, pack).
- **Integration role:** Included by dispatcher (`cmph.c`) and external callers selecting `CMPH_BDZ`.
- **Risk/study note:** API surface is stable C-style; lifetime ownership is manual and easy to misuse.

### `sources/desktop/glib/girepository/cmph/bdz_gen_lookup_table.c`
- **Purpose:** Utility generator for lookup constants used by BDZ bit-packed rank counting.
- **Key behavior:** Iterates 2-bit fields and counts values not equal to `3` (unassigned marker).
- **Integration role:** Offline/dev helper, not runtime library logic.
- **Risk/study note:** Command help text formatting is rough; no bounds validation on args.

### `sources/desktop/glib/girepository/cmph/bdz_ph.c`
- **Purpose:** BDZ_PH perfect hash variant (space-optimized `g` storage with base-3 packing).
- **Key symbols/config:** `pow3_table`, large 5x256 `lookup_table`, `c` default `1.23`, mapping/assigning/optimization steps.
- **Dependencies/integration:** Similar graph+hash machinery as BDZ; selected via `CMPH_BDZ_PH`.
- **Risks/study notes:** Returns perfect-hash vertex (not minimized rank like BDZ); many casts and packed-table assumptions; same manual allocation/error patterns.

### `sources/desktop/glib/girepository/cmph/bdz_ph.h`
- **Purpose:** Public BDZ_PH API declarations.
- **Integration role:** Used by `cmph.c` dispatch and clients needing `CMPH_BDZ_PH`.
- **Risk/study note:** Similar lifecycle/ownership caveats as other algorithm headers.

### `sources/desktop/glib/girepository/cmph/bdz_structs.h`
- **Purpose:** Internal BDZ runtime/config structs.
- **Key data:** `m/n/r`, packed `g`, linear hash state `hl`, ranktable fields (`k`, `b`, `ranktablesize`).
- **Integration role:** Shared between BDZ config/build/search paths.
- **Risk/study note:** Internal ABI-sensitive layout; changing field order breaks serialization/packing assumptions.

### `sources/desktop/glib/girepository/cmph/bdz_structs_ph.h`
- **Purpose:** Internal BDZ_PH runtime/config structs.
- **Key data:** `m/n/r`, packed `g`, one linear hash state `hl`, hashfunc in config.
- **Integration role:** Supports `bdz_ph.c` constructor/search/dump/load.
- **Risk/study note:** Minimal metadata means packed formats depend heavily on code conventions.

### `sources/desktop/glib/girepository/cmph/bitbool.h`
- **Purpose:** Bit/bitfield primitives used across all algorithms.
- **Key symbols:** `GETBIT/SETBIT`, `GETVALUE/SETVALUE0/SETVALUE1`, 32-bit variants, generic bit-table helpers.
- **Integration role:** Foundational utility for occupancy tables, packed arrays, compressed structures.
- **Risks/study notes:** `UNSETBIT`/`UNSETBIT32` use XOR (toggle), not clear; misuse can silently corrupt state.

### `sources/desktop/glib/girepository/cmph/bmz.c`
- **Purpose:** BMZ hash construction/search with critical-node traversal and collision-aware labeling.
- **Key symbols/config:** Two hash funcs, default `c=1.15`, mapping retries and optional heuristic traversal.
- **Dependencies/integration:** Uses `graph.*`, `vqueue.*`, `bitbool`, hash-state APIs; selected by `CMPH_BMZ`.
- **Risks/study notes:** Search path has `++h2 > n` style checks (edge-case off-by-one risk); recursive traversal depth can be large.

### `sources/desktop/glib/girepository/cmph/bmz.h`
- **Purpose:** Public BMZ API.
- **Integration role:** Dispatcher and consumer-facing entry points.
- **Risk/study note:** Packed/non-packed formats are algorithm-specific; cross-version compatibility must be validated.

### `sources/desktop/glib/girepository/cmph/bmz8.c`
- **Purpose:** 8-bit constrained BMZ variant for very small key sets.
- **Key symbols/config:** Enforces `<256` keys; many `cmph_uint8` counters/state arrays.
- **Dependencies/integration:** Same graph/hash pipeline as BMZ; selected by `CMPH_BMZ8`.
- **Risks/study notes:** High overflow sensitivity due to 8-bit arithmetic/casts; same off-by-one-style `h2` checks appear in search code.

### `sources/desktop/glib/girepository/cmph/bmz8.h`
- **Purpose:** Public BMZ8 API.
- **Integration role:** Used when caller chooses `CMPH_BMZ8` (also as BRZ bucket backend).
- **Risk/study note:** Output type is `cmph_uint8`; caller assumptions about range must match.

### `sources/desktop/glib/girepository/cmph/bmz8_structs.h`
- **Purpose:** Internal BMZ8 structs.
- **Key data:** `m/n` as `uint8`, `g` byte array, graph pointer and hash-state array in config.
- **Integration role:** Memory layout for BMZ8 build/search/serialize.
- **Risk/study note:** Capacity hard-limit is structural, not just runtime validation.

### `sources/desktop/glib/girepository/cmph/bmz_structs.h`
- **Purpose:** Internal BMZ structs.
- **Key data:** 32-bit `m/n`, `g` table, graph pointer, hash states.
- **Integration role:** Shared BMZ runtime/config state.
- **Risk/study note:** Graph ownership transfers are manual; cleanup paths need careful auditing.

### `sources/desktop/glib/girepository/cmph/brz.c`
- **Purpose:** External-memory scalable MPHF builder that partitions keys into buckets and builds per-bucket MPHFs (FCH or BMZ8).
- **Key symbols/config:** `MAX_BUCKET_SIZE=255`, `b` (bucket target), `memory_availability`, temp dir, `h0/h1/h2`.
- **Dependencies/integration:** Uses `buffer_manager`, `cmph_io_byte_vector_adapter`, and sub-algorithms `FCH`/`BMZ8`; selected by `CMPH_BRZ`.
- **Risks/study notes:** Heavy file I/O and temp-file churn; assumes valid `mphf_fd`; cleanup of temp artifacts is fragile; many moving parts to test under low-memory and large-input scenarios.

### `sources/desktop/glib/girepository/cmph/brz.h`
- **Purpose:** Public BRZ API including temp-dir/memory/fd configuration.
- **Integration role:** Exposes external-memory tuning knobs not present in other algorithms.
- **Risk/study note:** Misconfiguration (fd/tmp_dir/memory) can fail late during generation.

### `sources/desktop/glib/girepository/cmph/brz_structs.h`
- **Purpose:** Internal BRZ structs for both config and runtime.
- **Key data:** bucket `size/offset`, per-bucket `g` + `h1/h2`, global `h0`, algo selection (`FCH`/`BMZ8`), I/O settings.
- **Integration role:** Bridges partitioning metadata to per-bucket search.
- **Risk/study note:** Pointer-rich layout makes packed representation and ownership transfer easy to break.

### `sources/desktop/glib/girepository/cmph/buffer_entry.c`
- **Purpose:** Buffered reader for key-length-prefixed records from a file.
- **Key behavior:** Reloads internal buffer and reconstructs `[keylen|keybytes]` blobs across chunk boundaries.
- **Dependencies/integration:** Used by buffer manager wrappers in BRZ pipeline.
- **Risks/study notes:** Byte/word pointer arithmetic around `keylen` copying is delicate; no open/read error propagation beyond EOF semantics.

### `sources/desktop/glib/girepository/cmph/buffer_entry.h`
- **Purpose:** `buffer_entry_t` API declarations.
- **Integration role:** Low-level module boundary for buffered key stream reading.
- **Risk/study note:** API assumes caller-managed `keylen` and returned buffer ownership.

### `sources/desktop/glib/girepository/cmph/buffer_manage.c`
- **Purpose:** Legacy/alternate memory manager wrapper around `buffer_entry`.
- **Integration role:** Similar intent to `buffer_manager.c` but older interface.
- **Risks/study notes:** Appears API-stale (`buffer_entry_read_key` signature mismatch in this snapshot); likely dead/unused and a maintenance hazard.

### `sources/desktop/glib/girepository/cmph/buffer_manage.h`
- **Purpose:** Header for legacy `buffer_manage` API.
- **Integration role:** Parallel to `buffer_manager.h`.
- **Risk/study note:** Coexistence with near-duplicate module increases confusion and accidental include/usage risk.

### `sources/desktop/glib/girepository/cmph/buffer_manager.c`
- **Purpose:** Active buffer manager used by BRZ for multi-file merge reads.
- **Key behavior:** Redistributes per-entry buffer capacity as entries hit EOF.
- **Dependencies/integration:** Wraps `buffer_entry` and feeds BRZ bucket merge loop.
- **Risks/study notes:** No explicit bounds/error checks on index; relies on caller discipline.

### `sources/desktop/glib/girepository/cmph/buffer_manager.h`
- **Purpose:** Public declarations for `buffer_manager`.
- **Integration role:** Consumed by BRZ code.
- **Risk/study note:** Include guard name reuses `__CMPH_BUFFER_MANAGE_H__`, colliding conceptually with `buffer_manage.h`.

### `sources/desktop/glib/girepository/cmph/chd.c`
- **Purpose:** CHD minimal hash built by composing CHD_PH perfect hash + compressed rank over empty bins.
- **Key symbols/config:** Internal nested config (`chd_ph`), packed artifacts `packed_chd_phf` and `packed_cr`.
- **Dependencies/integration:** Depends on `chd_ph`, `compressed_rank`, generic packed-search API.
- **Risks/study notes:** Two-layer packing/serialization; correctness depends on consistent occupancy table interpretation.

### `sources/desktop/glib/girepository/cmph/chd.h`
- **Purpose:** Public CHD API and tuning knobs (`keys_per_bin`, `keys_per_bucket`).
- **Integration role:** High-level minimal hash option (`CMPH_CHD`).
- **Risk/study note:** Parameters are forwarded to CHD_PH; behavior is indirect.

### `sources/desktop/glib/girepository/cmph/chd_ph.c`
- **Purpose:** Core CHD_PH perfect hashing engine (bucket mapping, ordering, displacement search, compressed displacement sequence).
- **Key symbols/config:** `keys_per_bucket`, `keys_per_bin`, `use_h` heuristic, prime `n`, `disp_table`, `occup_table`.
- **Dependencies/integration:** Uses `hash_vector`, `compressed_seq`, `miller_rabin`, `bitbool`; backend for CHD.
- **Risks/study notes:** Complex multi-phase placement code with many retries and state resets; strong candidate for targeted property tests and stress fuzzing.

### `sources/desktop/glib/girepository/cmph/chd_ph.h`
- **Purpose:** Public CHD_PH API.
- **Integration role:** Direct algorithm entry points and packed search interface.
- **Risk/study note:** Packed format must stay synchronized with `compressed_seq` layout.

### `sources/desktop/glib/girepository/cmph/chd_structs.h`
- **Purpose:** Internal CHD wrapper structs.
- **Key data:** Packed CHD_PH and packed compressed-rank blobs with sizes.
- **Integration role:** Enables compact runtime object with no mutable build-time state.
- **Risk/study note:** Runtime is purely packed-memory driven; corruption in either blob breaks search determinism.

### `sources/desktop/glib/girepository/cmph/chd_structs_ph.h`
- **Purpose:** Internal CHD_PH runtime/config structs.
- **Key data:** `compressed_seq_t *cs`, `nbuckets`, `n`, linear hash state, occupancy table and tuning fields.
- **Integration role:** Shared state across CHD_PH mapping/searching and serialization.
- **Risk/study note:** `occup_table` dual representation (bitset vs counters) depends on `keys_per_bin`.

### `sources/desktop/glib/girepository/cmph/chm.c`
- **Purpose:** CHM algorithm implementation using acyclic graph mapping and DFS assignment.
- **Key symbols/config:** Two hashes, default `c=2.09`, graph-cycle rejection loop.
- **Dependencies/integration:** Uses `graph` module heavily; selected by default in `cmph_config_new`.
- **Risks/study notes:** Recursive traversal may be deep; correctness depends on acyclicity and consistent edge IDs.

### `sources/desktop/glib/girepository/cmph/chm.h`
- **Purpose:** Public CHM API.
- **Integration role:** Baseline/default algorithm interface.
- **Risk/study note:** Simple surface hides nontrivial graph preconditions.

### `sources/desktop/glib/girepository/cmph/chm_structs.h`
- **Purpose:** Internal CHM structs.
- **Key data:** `m/n`, `g` table, graph pointer and hash states.
- **Integration role:** Shared between config and runtime assembly.
- **Risk/study note:** Parallel shape with BMZ structs helps comparison but can cause copy/paste maintenance errors.

### `sources/desktop/glib/girepository/cmph/cmph.c`
- **Purpose:** Top-level CMPH API dispatcher and key-source adapter implementations.
- **Key symbols/config:** `cmph_names[]`, algorithm switch for config/build/search/dump/pack, adapters for file/vector/byte-vector/struct-vector.
- **Dependencies/integration:** Central integration point across all algorithms and internal struct APIs.
- **Risks/study notes:** Large switch-based control plane is brittle to enum/API drift; performance of newline adapter read/realloc path is workload-sensitive.

### `sources/desktop/glib/girepository/cmph/cmph.h`
- **Purpose:** Public library API surface.
- **Integration role:** Consumer entry point for adapters, config, build/search, serialize, packed search.
- **Risk/study note:** C API requires strict ownership/lifecycle handling by caller.

### `sources/desktop/glib/girepository/cmph/cmph_structs.c`
- **Purpose:** Generic config/mph object helpers and common dump/load prefix logic.
- **Key behavior:** Writes/reads algorithm name string + `size` before algorithm-specific payloads.
- **Integration role:** Shared infrastructure used by all `*_dump/load`.
- **Risks/study notes:** Algorithm name lookup is string-based; malformed stream handling is minimal.

### `sources/desktop/glib/girepository/cmph/cmph_structs.h`
- **Purpose:** Internal definitions for `cmph_config_t` and `cmph_t`.
- **Key data:** `algo`, `key_source`, verbosity, `c`, and opaque algorithm data pointer.
- **Integration role:** Backbone for dispatcher and per-algorithm modules.
- **Risk/study note:** Public/private boundary is thin; internal changes ripple widely.

### `sources/desktop/glib/girepository/cmph/cmph_time.h`
- **Purpose:** Timing macro indirection (`CMPH_TIMING`) with `gettimeofday` helpers.
- **Integration role:** Optional instrumentation used in construction routines.
- **Risk/study note:** Macro behavior differs by compiler flags/platform; not a monotonic clock.

### `sources/desktop/glib/girepository/cmph/cmph_types.h`
- **Purpose:** CMPH fixed-width typedefs and global enums.
- **Key symbols:** `CMPH_HASH` currently only `CMPH_HASH_JENKINS`, `CMPH_ALGO` set for supported algorithms.
- **Integration role:** Global type contract across all modules.
- **Risks/study notes:** Presence of `djb2_*` files suggests potential enum drift vs this trimmed snapshot.

### `sources/desktop/glib/girepository/cmph/compressed_rank.c`
- **Purpose:** Rank/select-like compressed structure for counting values up to index (used by CHD).
- **Key behavior:** Splits values into quotient via `select` plus remainder bit-table; supports dump/load/packed query.
- **Dependencies/integration:** Depends on `select` + `bitbool` helpers; consumed by `chd.c`.
- **Risks/study notes:** Requires sorted input values; packed parsing assumes layout/alignment consistency.

### `sources/desktop/glib/girepository/cmph/compressed_rank.h`
- **Purpose:** API for compressed-rank lifecycle, query, and packing.
- **Integration role:** Utility contract used by CHD wrapper.
- **Risk/study note:** Caller must guarantee valid input domain/order for generation.

### `sources/desktop/glib/girepository/cmph/compressed_seq.c`
- **Purpose:** Compressed sequence of displacement values (used by CHD_PH).
- **Key behavior:** Variable-length integer encoding with prefix-length support via `select`, plus packed query APIs.
- **Dependencies/integration:** Core to CHD_PH’s displacement-table compression.
- **Risks/study notes:** Query correctness depends on tight bit-level invariants; packed path has fewer safety checks.

### `sources/desktop/glib/girepository/cmph/compressed_seq.h`
- **Purpose:** API for compressed-sequence generation/query/packing.
- **Integration role:** Shared utility for CHD_PH runtime and serialization.
- **Risk/study note:** Struct fields are low-level and easy to misuse outside intended flow.

### `sources/desktop/glib/girepository/cmph/debug.h`
- **Purpose:** Compile-time debug logging macro abstraction (`DEBUGP`).
- **Integration role:** Widely included; toggled by `#define DEBUG`.
- **Risks/study notes:** Non-GNU fallback allocates per-call format buffer; debug builds can perturb timing and memory behavior.

### `sources/desktop/glib/girepository/cmph/djb2_hash.c`
- **Purpose:** Implements DJB2 hash state/new/hash/dump/load/copy.
- **Integration role:** Standalone hash module; not clearly wired into current CMPH enum table in this snapshot.
- **Risks/study notes:** References `CMPH_HASH_DJB2`, which is absent from `cmph_types.h` here; likely stale/orphaned code in this import cut.

### `sources/desktop/glib/girepository/cmph/djb2_hash.h`
- **Purpose:** Declarations for DJB2 hash module.
- **Integration role:** Companion header to `djb2_hash.c`.
- **Risk/study note:** Same enum-compatibility concern; verify whether this file is excluded from build in this vendored subset.

