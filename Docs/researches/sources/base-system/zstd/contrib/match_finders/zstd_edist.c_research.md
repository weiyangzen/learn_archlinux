# Research: sources/base-system/zstd/contrib/match_finders/zstd_edist.c

Source group: `group-009567-e2c7dbc48a62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/contrib/match_finders/README.md`
- **Purpose:** Documents an experimental edit-distance-based match finder for zstd dictionary matching, inspired by Myers O(ND) diff algorithm.
- **Important concepts/config:** Explains “snake”-style diff traversal and that heuristics were added from tools like GNU diff/bsdiff/xdelta to reduce runtime.
- **Dependencies:** Conceptual dependency on diff/edit-script theory; no build-time API content here.
- **Integration role:** Sets expectations for this contrib module: research artifact, not a recommended production path.
- **Risks/limitations called out:** Author reports poor practical results for target use case (large similar files): ~5–10x slower than `zstd -19`, often 2–3x larger output; cannot discover overlapping matches.
- **Study notes:** Only consistently good niche is very small source+dictionary pairs (<10 KB) with high similarity.

### `sources/base-system/zstd/contrib/match_finders/zstd_edist.c`
- **Purpose:** Implements sequence generation from `dict` + `src` via recursive divide-and-conquer around Myers-style forward/backward diagonals, then converts matches into `ZSTD_Sequence`.
- **Important symbols/configuration:**  
  - `ZSTD_EDIST_SNAKE_THRESH`, `ZSTD_EDIST_SNAKE_ITER_THRESH`, `ZSTD_EDIST_EXPENSIVE_THRESH`: heuristic controls.  
  - `ZSTD_eDist_state`, `ZSTD_eDist_match`, `ZSTD_eDist_partition`: working state and recursion split points.  
  - Core flow: `ZSTD_eDist_genSequences()` → `ZSTD_eDist_compare()` → `ZSTD_eDist_diag()` → `ZSTD_eDist_combineMatches()` → `ZSTD_eDist_convertMatchesToSequences()`.
- **Dependencies:** `mem.h` alloc/free helpers and utility macros; `zstd_edist.h` / `zstd_internal.h` types (`ZSTD_Sequence`, likely `MINMATCH`); libc `qsort`, `memcpy`, `memcmp`, `assert`.
- **Integration role:** Produces sequence arrays compatible with zstd internals from dictionary/source similarity; lives in `contrib` as alternative match-finder experiment.
- **Risks:**  
  - `useHeuristics` API parameter is ignored at entry (`ZSTD_eDist_compare(..., 1)` hardcoded).  
  - No allocation failure checks for `buffer` / `state.matches`.  
  - `ZSTD_eDist_combineMatches()` assumes `state->nbMatches >= 1`; empty-match case can lead to invalid memcpy/access.  
  - Deep recursion in `ZSTD_eDist_compare()` and expensive behavior on large inputs.  
  - 32-bit diagonal/index math (`S32`) may not scale safely to very large buffers.  
  - Helper `ZSTD_eDist_levenshteinDist()` is explicitly naive/exponential and unsafe for large inputs (test-only utility).
- **Study notes:**  
  - Match accumulation starts as length-1 points, then post-merged by contiguity.  
  - Non-overlapping match model is a structural compression disadvantage versus zstd’s native match finding.

### `sources/base-system/zstd/contrib/match_finders/zstd_edist.h`
- **Purpose:** Public header for this contrib matcher; exposes one API to generate sequences from edit-distance matching.
- **Important symbols/configuration:** `ZSTD_eDist_genSequences(...)` contract says “optimal or near-optimal depending on heuristics.”
- **Dependencies:** `zstd_internal.h` (`ZSTD_Sequence`), `stddef.h`.
- **Integration role:** Bridge for consumers that want to call this experimental sequence generator.
- **Risks:** Header/API promise includes `useHeuristics`, but current `.c` implementation does not honor caller choice at top-level.
- **Study notes:** Large explanatory block duplicates README rationale/results; good historical context, but keeps caveats close to API.

