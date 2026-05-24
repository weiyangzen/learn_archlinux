# Research: sources/graphics/mesa/src/gallium/drivers/r600/ci/r600-turks-flakes.txt

Source group: `group-021111-c945e64ce2c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/r600/ci/r600-rv770-fails.txt`

- **Purpose:** Static allowlist of known failing tests for the `r600` driver on **RV770**; prevents CI noise by marking expected non-pass outcomes.
- **Important symbols/config:**
  - Line format is `test-name,Fail` (plus a few `Crash`/`Timeout`-style outcomes in same ecosystem elsewhere).
  - Test namespaces include `KHR-*`, `dEQP-*`, `shaders@*`, and `spec@*` (Piglit-style).
  - Contains dense pattern clusters: texture formats/filtering/swizzle, cube/depth-stencil sampling, MSAA derivatives, copy-image format matrices, atomic/sample shading, layered rendering, legacy GL fixed-function cases.
- **Dependencies:** Consumed by CI harness that maps exact test IDs to expected failures; relies on stable upstream test naming (KHR-CTS, dEQP, Piglit).
- **Integration role:** Defines RV770 conformance baseline; separates “known broken” from regressions in pipeline results.
- **Risks:**
  - Very broad expected-fail surface can hide real regressions in adjacent functionality.
  - If upstream test names change, stale entries silently stop matching.
  - Mixed root causes (shader compiler limits, sampling precision, format handling) are co-located, making ownership/prioritization harder.
- **Study notes:**
  - High-value buckets for root-cause reduction: `texture_swizzle/bordercolor`, `cube/depth-stencil`, `MSAA derivative/sample-mask`, `copy_image format conversion`.
  - Comment-free entries here require cross-reference with other files or commit history for rationale.

## `sources/graphics/mesa/src/gallium/drivers/r600/ci/r600-rv770-flakes.txt`

- **Purpose:** Lists RV770 tests that are intermittently failing/passing (non-deterministic behavior).
- **Important symbols/config:** Plain test IDs without explicit result suffix; tiny targeted list (`adj-prims`, `layered-rendering`, `arb_fragment_layer_viewport`).
- **Dependencies:** CI flake classification support in runner.
- **Integration role:** Prevents random CI red while preserving signal that these tests are unstable.
- **Risks:** Small flake list can go stale quickly; true regressions may be misread as “just flaky.”
- **Study notes:** All entries touch geometry/layered pipeline behavior; likely shared instability domain.

## `sources/graphics/mesa/src/gallium/drivers/r600/ci/r600-rv770-skips.txt`

- **Purpose:** Hard skip patterns for RV770 runs where tests are invalid/unreliable/hanging in this environment.
- **Important symbols/config:**
  - Pattern lines (e.g., `glx@`, `built-in-functions@gs`, `texelfetch@gs`, `variable-indexing@gs-in`).
  - Comments document rationale: missing Xorg, instability, GPU hangs, intermittent OOM, timeout.
- **Dependencies:** Regex/prefix matching behavior of CI test selection layer.
- **Integration role:** Protects CI throughput and runner stability by excluding known-bad execution paths.
- **Risks:** Over-broad patterns (especially `@gs`-related) can mask broad geometry-shader regressions.
- **Study notes:** This file captures **environmental** assumptions (not only driver defects), especially Xorg presence.

## `sources/graphics/mesa/src/gallium/drivers/r600/ci/r600-turks-fails.txt`

- **Purpose:** Expected-fail baseline for `r600` on **Turks** ASIC, including GLES 3.1-era functionality.
- **Important symbols/config:**
  - Same `test,Fail` style with inline rationale comments and occasional `Crash`.
  - Notable annotated failure causes:
    - `find_hw_atomic_counter` assertion (atomic counter indexing issue).
    - `fc_pushlevel` assertion (control-flow depth/stack pressure).
    - “sub-pixel sampling errors” notes for large filtering blocks.
    - stencil stride/readback mismatch notes.
  - Large failure domains: compute/SSBO/image load-store, tessellation/geometry, multisample/sample variables, texture gather/swizzle/border color, compressed texture mipmap+texwrap, legacy GL compatibility.
- **Dependencies:** Same CTS/Piglit naming stability and CI parser behavior.
- **Integration role:** Turks-specific conformance contract; broader/more modern failure scope than RV770, especially GLES31 and advanced shader features.
- **Risks:**
  - Massive list size increases maintenance burden and false confidence risk.
  - Crash-tagged tests indicate potential hard stability defects, not just conformance mismatches.
  - Repeated families suggest systemic backend limitations (TGSI/NIR lowering interactions, sample/shader memory semantics).
- **Study notes:**
  - Prioritize crash/assert families first (`atomic_counter`, `fc_pushlevel`), then high-fanout families (`texture gather/swizzle`, `sample shading`, `image load/store`).
  - Inline comments are valuable breadcrumbs; preserve them during edits.

## `sources/graphics/mesa/src/gallium/drivers/r600/ci/r600-turks-flakes.txt`

- **Purpose:** Turks intermittent failures list.
- **Important symbols/config:** Includes comments about occasional assertions (`args_equal` size mismatch), unstable compute/atomic/image-barrier tests, and timer-query drift.
- **Dependencies:** Flake-handling in CI plus deterministic test infra assumptions.
- **Integration role:** Isolates nondeterminism from deterministic expected-fail sets.
- **Risks:** Timing-related flakes (`arb_timer_query`, `ext_timer_query`) may indicate deeper clock/synchronization inaccuracies affecting unrelated tests.
- **Study notes:** Flakes cluster around synchronization, atomic/image barriers, and UBO indexing control flow.

## `sources/graphics/mesa/src/gallium/drivers/r600/ci/r600-turks-skips.txt`

- **Purpose:** Turks hard skip list for hang-prone or non-runnable tests.
- **Important symbols/config:**
  - `glx@` skipped due to absent Xorg.
  - Explicit GPU hang skip families: `arb_shader_image_load_store@atomicity`, selected GLSL temp/varying-array cases, SSBO atomic tests, output-array variable indexing regex.
- **Dependencies:** Test runner pattern matching.
- **Integration role:** Safety valve to keep CI alive on known GPU hang paths.
- **Risks:** Skipping synchronization/atomic tests can hide severe correctness issues in modern APIs.
- **Study notes:** Skip patterns imply priority debt in shader-memory/array-indexing robustness; useful roadmap for future unskip work.

