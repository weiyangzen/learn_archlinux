### `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-fails.txt` (chunk `00001/00002`)

**Purpose**
- This is an expected-fail manifest for Nouveau `gm20b` CI runs: each line records a conformance test case currently known to fail.
- It is baseline data, not executable code.

**Important symbols / configuration**
- Line format is effectively CSV: `<test-case-id>,Fail`.
- Test namespaces present in this chunk:
  - `KHR-GLES3.*`, `KHR-GLES31.*`
  - `dEQP-GLES2.*`, `dEQP-GLES3.*`, `dEQP-GLES31.*`
- One inline comment appears: `# No useful log information`.
- No alternative statuses (`Pass`, `Skip`, etc.) appear in this chunk.

**Dependencies**
- Depends on external conformance suites (KHR/dEQP) and their stable test naming.
- Depends on CI tooling that parses this file and matches test IDs exactly.

**Integration role**
- Acts as a suppression/allowlist for known failures on GM20B so CI can distinguish:
  - expected failures (listed here),
  - unexpected regressions (new failures not listed),
  - potential fixes (listed tests that start passing).

**Observed failure concentration (from this chunk)**
- Very heavy failures in:
  - `copy_tex_image_conversions`
  - `packed_pixels`
  - compute shader / atomics / shared vars
  - image load/store
  - SSBO layout/atomic/synchronization
  - transform feedback (large matrix of precision/topology/layout variants)
  - tessellation invariance and spacing
  - occlusion query behavior

**Risks**
- Large, broad fail list can hide real regressions if not regularly pruned.
- Name-based matching is brittle: test renames upstream can silently desync expectations.
- Comment lines and plain CSV-like parsing require parser robustness.
- This is only chunk 1; file is incomplete here (ends mid-entry: `...outer_t`), so final conclusions should wait for chunk 2.

**Study notes**
- The spread suggests systemic gaps in advanced GLES3.1 pipeline features (memory model, atomics, image/SSBO correctness, tessellation, transform feedback), not isolated single-test flakiness.
- Next review step should compare chunk 2 and then map clusters to Nouveau subsystems (compute, memory/barriers, shader stages, buffer layout handling).
