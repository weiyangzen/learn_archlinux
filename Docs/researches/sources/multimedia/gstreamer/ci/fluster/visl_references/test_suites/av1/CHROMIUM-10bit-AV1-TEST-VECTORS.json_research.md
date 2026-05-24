# Research: sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/av1/CHROMIUM-10bit-AV1-TEST-VECTORS.json

Source group: `group-023699-0355ba42ffbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/av1/AV1-TEST-VECTORS.json`

- **Purpose**: Primary AV1 conformance/reference suite manifest for Fluster in GStreamer CI, mapping many AV1 bitstreams to expected decoded-frame digests.
- **Important symbols/config**:
  - Top-level: `name`, `codec: "AV1"`, `description`, `test_vectors`.
  - Per vector: `name`, `source`, `source_checksum`, `input_file`, `output_format`, `result`.
  - Coverage includes:
    - Large `av1-1-b10-00-quantizer-00..63` block (`yuv420p10le`).
    - Large `av1-1-b8-00-quantizer-00..63` block (`yuv420p`).
    - Geometry edge cases (`size-*` patterns, odd/even dimensions).
    - Feature cases (`allintra`, `sizeup/sizedown`, `cdfupdate`, `mv`, `mfmv`, `svc-*`, `film_grain`).
- **Dependencies**: External media from `https://storage.googleapis.com/aom-test-data`; local runner must fetch, verify `source_checksum`, decode AV1, and compare decoded output hash (`result`).
- **Integration role**: Acts as the baseline “ground truth” catalogue for decoder validation (likely software and VISL-backed paths) in CI.
- **Risks**:
  - External hosting/network dependency can make CI flaky.
  - Hash-based validation is strict; decoder output-format drift or postprocessing changes will fail tests.
  - Potential naming/normalization pitfalls (`film_grain` tokens, file extensions `.ivf` vs `.mkv`).
- **Study notes**:
  - This file is the most complete AV1 matrix here; Chromium manifests below are subsets/remapped sources.
  - Good starting point to understand expected AV1 feature coverage breadth.

## `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/av1/CHROMIUM-10bit-AV1-TEST-VECTORS.json`

- **Purpose**: ChromiumOS-hosted 10-bit AV1 vector manifest for the same verification flow, using Tast asset URLs.
- **Important symbols/config**:
  - Same schema as above (`name/codec/description/test_vectors`).
  - `output_format` is consistently `yuv420p10le`.
  - Mix of numeric IDs (`00000671...`) and selected canonical AV1 vectors (`av1-1-b10-*` + film grain).
  - Inputs include Chromium date suffixes (`*_20210310.ivf`) while semantic names remain shorter.
- **Dependencies**: Assets from `https://storage.googleapis.com/chromiumos-test-assets-public/...`; checksum + decode + digest comparison expected.
- **Integration role**: Provides alternate-host mirror/subset coverage for 10-bit decode validation in CI, likely for ChromiumOS parity.
- **Risks**:
  - Cross-repo drift between Chromium-hosted copies and AOM originals.
  - Filename mapping differences (`name` vs `input_file`) can break scripts if assumptions are strict.
- **Study notes**:
  - Several checksums/results match vectors in `AV1-TEST-VECTORS.json`, indicating intentional overlap for reproducibility across asset sources.

## `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/av1/CHROMIUM-8bit-AV1-TEST-VECTORS.json`

- **Purpose**: ChromiumOS-hosted 8-bit AV1 vector manifest focused on practical/edge feature cases.
- **Important symbols/config**:
  - Same manifest schema.
  - `output_format` is consistently `yuv420p`.
  - Vector set emphasizes scenario coverage: delayed output, all-intra, resize, film grain, short signaling refs, non-uniform tiling, tile-row/col power-of-2 and 3x3 cases.
- **Dependencies**: Same ChromiumOS public test asset bucket; requires deterministic decode path and hash validation.
- **Integration role**: Complements the large canonical suite with targeted Chromium-origin 8-bit stress vectors relevant to hardware/driver decode edge behavior.
- **Risks**:
  - Smaller set may miss broad quantizer/size combinatorics covered in the canonical file.
  - Date-stamped asset names (`_20201006`, `_20210111`) suggest versioned snapshots; updates may require synchronized hash refresh.
- **Study notes**:
  - Contains overlap with canonical vectors (`allintra`, `film_grain`, `sizeup`) plus Chromium-specific stress clips; useful for quick regression triage before full-suite runs.

