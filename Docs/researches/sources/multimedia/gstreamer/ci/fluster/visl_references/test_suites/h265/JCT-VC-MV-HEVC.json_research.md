# Research: sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h265/JCT-VC-MV-HEVC.json

Source group: `group-023701-feb2200ff34d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h265/JCT-VC-HEVC-V1.json`
- **Purpose:** Primary HEVC v1 conformance manifest for Fluster/VISL CI; defines a large baseline decode corpus across many coding tools (AMP, AMVP, DBLK, SAO, WPP, tiles, etc.).
- **Important symbols/configuration:** Top-level `name`, `codec`, `description`, and `test_vectors[]`; each vector uses `source` (zip URL), `source_checksum` (archive integrity), `input_file` (path inside extracted zip), `output_format` (mostly `yuv420p`, some `yuv420p10le`), and `result` (expected decoded-frame digest).
- **Dependencies:** Public ITU bitstream archive availability, unzip/extract correctness, Fluster runner schema compatibility, decoder pixel-format support for 8-bit and Main10 output.
- **Integration role:** Acts as the core HEVC reference set in GStreamer CI’s VISL reference flow; catches regressions in parser, DPB/reference handling, motion tools, entropy, in-loop filters, and profile/bit-depth handling.
- **Risks:** External URL fragility; case/path sensitivity in `input_file` (mixed `.bit`/`.bin`, nested dirs); checksum/hash mismatch behavior depends on harness assumptions; very large suite size can increase CI latency/flakiness.
- **Study notes:** Repeated `result` hashes across related vectors indicate tool-variation tests that should decode to identical output; useful to group failures by prefix (`DBLK_`, `RQT_`, `WPP_`, etc.) for faster triage.

### `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h265/JCT-VC-MV-HEVC.json`
- **Purpose:** HEVC Multiview Extension conformance subset (`MV-HEVC`) for validating multiview-specific decode behavior.
- **Important symbols/configuration:** Same schema as other suites; 9 vectors with mixed `input_file` layouts (some nested directories, some root-level `.bit`).
- **Dependencies:** ITU MV-HEVC draft conformance assets; decoder support for MV-HEVC syntax/extensions beyond base HEVC.
- **Integration role:** Complements base HEVC coverage with MV extension checks; ensures extension handling does not regress while base codec stays green.
- **Risks:** Small corpus can leave coverage gaps; path inconsistency (`MVHEVCS_C/...` vs name suffix) may trigger extraction/path bugs; repeated expected digests across variants can mask some differentiating failures.
- **Study notes:** Keep failures separated from base HEVC triage; extension-specific breakages may appear as parser acceptance issues before pixel/hash mismatches.

### `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h265/JCT-VC-RExt.json`
- **Purpose:** HEVC Range Extensions conformance suite for high bit depth, non-4:2:0 chroma, monochrome, and high-throughput modes.
- **Important symbols/configuration:** Same manifest schema, but broad `output_format` matrix (`yuv444p`, `yuv444p10le/12le/16le`, `yuv422p10le/12le`, `gray`, `gray12le`, `gray16le`, plus some `yuv420p` cases).
- **Dependencies:** Decoder support for RExt profiles/tools, pixel-format negotiation/conversion correctness, and robust handling of diverse bit depths/chroma subsampling.
- **Integration role:** Critical for validating advanced profile support beyond Main/Main10; exposes format-conversion and precision-handling regressions that base HEVC vectors won’t catch.
- **Risks:** Highest format complexity in this group; potential confusion where test names imply high-throughput 4:4:4/14-bit but expected `output_format` is `yuv420p`; deep nested `input_file` paths can fail if extraction assumptions are brittle.
- **Study notes:** Triaging by feature prefixes (`GENERAL_`, `EXTPREC_`, `TSCTX_`, `WPP_AND_TILE_`) is effective; verify whether `result` hashing occurs pre/post any colorspace normalization to avoid false root-cause conclusions.

### `sources/multimedia/gstreamer/ci/fluster/visl_references/test_suites/h265/JCT-VC-SCC.json`
- **Purpose:** HEVC Screen Content Coding extension suite, targeting SCC tools (palette, ACT/QP behavior, screen-style motion/residual cases).
- **Important symbols/configuration:** Same keys as other manifests; mostly `yuv444p` outputs with selective `yuv420p` and one `yuv444p10le`.
- **Dependencies:** SCC bitstream support in decoder, proper handling of 4:4:4 workflows, and ITU SCC conformance archive accessibility.
- **Integration role:** Adds screen-content-focused regression coverage not represented by natural-video HEVC vectors, especially chroma-rich and synthetic-content coding paths.
- **Risks:** Limited vector count means narrower SCC coverage; mixed 4:4:4/4:2:0 expectations can hide pipeline conversion bugs if output-format handling is inconsistent.
- **Study notes:** Several pairs share expected digests across variant names (useful for differential tool toggles); when failures occur, separate parser/bitstream acceptance issues from pixel-format/output-hash mismatches early.

