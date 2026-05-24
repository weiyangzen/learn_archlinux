# Research: sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/vp9/VP9-TEST-VECTORS-HIGH.json

Source group: `group-023703-1b9474f09e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/vp9/VP9-TEST-VECTORS-HIGH.json`

- **Purpose:** Defines a VP9 high-bit-depth conformance suite (10/12-bit) for CI decode validation against known-good frame output hashes.
- **Important symbols/configuration:** Top-level `name`, `codec`, `description`, and `test_vectors[]`.  
  Each vector uses:
  - `source` + `source_checksum` for fixture download/integrity
  - `input_file` for local fixture name
  - `output_format` (`yuv420p10le`, `yuv420p12le`, `yuv422p10le`, `yuv422p12le`, `yuv444p10le`, `yuv444p12le`)
  - `result` as expected decoded-output digest
- **Dependencies:** External fixture hosting on `storage.googleapis.com/downloads.webmproject.org/test_data/libvpx/`; CI runner must support VP9 high profiles and matching pixel formats.
- **Integration role:** Acts as reference data for fluster/visl CI, specifically extending VP9 coverage to high bit depth and non-4:2:0 chroma paths.
- **Risks:** Network or remote fixture churn, checksum mismatches, decoder pixel-format negotiation differences, and hash sensitivity to any output-normalization changes.
- **Study notes:** Small, targeted suite (6 vectors) with high signal for profile/chroma-depth regressions; useful as a quick gate before broader VP9 runs.

---

### FILE: `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/vp9/VP9-TEST-VECTORS.json`

- **Purpose:** Main VP9 regression catalogue covering broad bitstream/tooling behaviors and edge-case geometries, using deterministic expected output hashes.
- **Important symbols/configuration:** Same schema as above (`name`, `codec`, `description`, `test_vectors[]` with `source`, `source_checksum`, `input_file`, `output_format`, `result`).  
  Coverage clusters visible in names:
  - Quantizer sweep (`vp90-2-00-quantizer-00..63`)
  - Sharpness, deltaq, aq2, lf deltas
  - Extensive odd/even size grids and boundary dimensions
  - Tiling and frame-parallel combinations
  - Resize scenarios across many resolutions
  - Droppable/show-existing-frame/superframe/intra-only/skip cases
  - SVC samples
  - Chroma-profile vectors (`vp91` yuv422/yuv444)
- **Dependencies:** Same remote libvpx test-data bucket; decoder + test harness must reproduce canonical raw output (`yuv420p`, plus `yuv422p`/`yuv444p` for profile-1 vectors).
- **Integration role:** Core VP9 compliance baseline in CI; catches functional regressions in parser/state handling, reference frame logic, tiling/threading, and resolution-change paths.
- **Risks:** Very large suite implies longer CI time and higher flake exposure from network fetches; hash-based validation is strict and can fail on legitimate pipeline output-format changes if not coordinated.
- **Study notes:** Repeated identical `result` across related variants indicates equivalence assertions (different encodings producing same decoded frames); naming convention encodes scenario intent, so test selection can be reasoned about without opening bitstreams.

