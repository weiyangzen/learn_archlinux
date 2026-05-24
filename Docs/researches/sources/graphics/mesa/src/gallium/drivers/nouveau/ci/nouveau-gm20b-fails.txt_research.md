# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-fails.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-fails.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-fails.txt/chunk-b6b12b6b83c0-00001-of-00002_research.md` |
| 2 | 262144-268671 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-fails.txt/chunk-b6b12b6b83c0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b6b12b6b83c0-00001-of-00002`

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

### Chunk 2: `chunk-b6b12b6b83c0-00002-of-00002`

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-fails.txt` (chunk 2/2)

- **Purpose**: This chunk is a continuation of a newline-delimited failure manifest, mapping dEQP GLES 3.1 test case IDs to `Fail` for the Nouveau GM20B CI profile.
- **Important symbols/configuration**:
  - Line format is effectively `test_identifier,Fail`.
  - Test namespaces are dominated by:
    - `dEQP-GLES31.functional.tessellation.invariance.*`
    - `dEQP-GLES31.functional.tessellation.tesscoord.*`
    - `dEQP-GLES31.functional.tessellation.user_defined_io.*`
    - `dEQP-GLES31.functional.tessellation_geometry_interaction.feedback.*`
  - Repeated parameter axes in IDs: primitive type (`isolines`, `quads`, `triangles`), spacing mode (`equal`, `fractional_even`, `fractional_odd`), winding (`ccw`/`cw`), and `point_mode`.
- **Dependencies**:
  - Depends on dEQP GLES31 test naming conventions and a CI consumer that parses this file as expected-fail metadata.
  - Implicit dependency on tessellation + geometry shader support behavior in Nouveau GM20B.
- **Integration role**:
  - Acts as a CI control artifact to classify known failing conformance cases, likely preventing these from being treated as regressions/noise during automated runs.
- **Risks**:
  - Large concentration of tessellation-related failures can mask real regressions in nearby functionality.
  - If parser expectations are strict, malformed/truncated entries (this chunk begins mid-token: `riangle_set...`) can cause misclassification.
  - Stale expected-fail entries may hide fixes and reduce pressure to re-enable tests.
- **Study notes**:
  - Failure clustering strongly suggests systemic issues in tessellation invariance/tesscoord correctness rather than isolated tests.
  - Multiple `*_point_mode` and tessellation-geometry feedback failures indicate possible cross-stage interface or primitive-generation inconsistencies.
  - Good follow-up is to diff against adjacent GPU fail lists and track which subfamilies are unique to GM20B vs shared Nouveau limitations.
