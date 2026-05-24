# Research: sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h264/JVT-AVC_V1.json

Source group: `group-023700-96cf0b31b6ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h264/JVT-AVC_V1.json`

**Purpose**
- Manifest for the H.264 `JVT-AVC_V1` conformance suite in CI/fluster reference testing.
- Enumerates many legacy JVT AVCv1 vectors and the expected decoded-frame digest per vector.

**Important symbols / configuration**
- Top-level keys: `name`, `codec`, `description`, `test_vectors`.
- Per-vector contract:
  - `source`: downloadable ZIP URL (ITU JVT archive)
  - `source_checksum`: archive integrity gate (MD5-style hex)
  - `input_file`: bitstream path inside extracted archive
  - `output_format`: expected raw pixel format (mostly `yuv420p`)
  - `result`: expected output digest for pass/fail comparison
- Naming encodes feature/profile families (`CABAC`, `CAVLC`, `MBAFF/PAFF`, `NL`, `FI`, `MR`, `SP`, vendor tags like `Sony`, `TOSHIBA`, `SVA`, `HHI`, etc.).

**Dependencies**
- External dependency on long-lived ITU-hosted ZIP assets.
- Requires fluster/CI logic that can:
  - fetch + checksum archives,
  - locate nested `input_file` paths,
  - decode H.264 streams,
  - normalize to declared `output_format`,
  - hash output and compare with `result`.

**Integration role**
- Acts as reference truth table for broad AVCv1 decoder coverage, especially syntax-feature regressions.
- Large repeated `result` values implicitly define equivalence groups (different streams expected to decode to identical frame output).

**Risks**
- Archive availability/URL drift can break CI despite correct decoder behavior.
- Mixed container/extension patterns (`.264`, `.jsv`, `.26l`, `.avc`, `.jvt`, `.h264`) and nested paths increase path-handling fragility.
- Digest-only validation can miss some semantic issues if hashing scope/ordering differs across runners.
- File appears very large and manually curated; typo risk is nontrivial.

**Study notes**
- Good candidate for tooling that auto-validates schema and checks that every `input_file` exists after extraction.
- Repeated hashes can be mined to understand which conformance vectors are intended as transform-equivalent cases.

---

## `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h264/JVT-FR-EXT.json`

**Purpose**
- Manifest for H.264 Fidelity Range Extensions (`JVT-FR-EXT`) conformance vectors.
- Focuses on FRExt/high-profile capabilities beyond baseline AVCv1 coverage.

**Important symbols / configuration**
- Same schema as AVCv1 manifest (`name/codec/description/test_vectors` + per-vector fields).
- Key coverage signal is `output_format` diversity:
  - `yuv420p`, `yuv422p`, and high bit-depth formats (`yuv420p10le`, `yuv422p10le`).
- Vector names indicate FRExt feature stress (Hi422FR*, FREXT*, HPCA/HPCV variants, HCAFF/HCAMFF, etc.).

**Dependencies**
- Same operational dependencies: ITU ZIP retrieval, checksum verification, extraction, decode pipeline, format conversion, digest comparison.
- Additional dependency on decoder/output path correctly supporting 4:2:2 and 10-bit surfaces.

**Integration role**
- Extends CI from “AVC decodes” to “advanced profile + chroma/bit-depth correctness”.
- Critical for catching regressions in high-profile/FRExt parsing and pixel-format handling, not just baseline bitstreams.

**Risks**
- Format mismatch risk is higher here (wrong chroma or bit depth can produce deterministic but incorrect hashes).
- Nested `input_file` paths and naming inconsistencies still present.
- External-hosted conformance assets remain a supply/availability bottleneck.

**Study notes**
- Prioritize runner-side assertions that decoded surface format matches declared `output_format` before hashing.
- Useful to segment this suite by format class (420/422, 8/10-bit) for faster triage when failures occur.

