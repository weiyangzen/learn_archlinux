# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/interlace/interlace_deinterlace_alternate.validatetest

Source group: `group-024164-905be50f8453`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/interlace/interlace_deinterlace.validatetest`

- **Purpose**
  - Defines a GstValidate pipeline test that verifies `interlace` output (`I420`, `interlace-mode=mixed`) can be converted back to progressive by `deinterlace`.
  - Uses buffer recording/checksums at sink pad to make output behavior regression-detectable.

- **Important symbols/configuration**
  - `args` pipeline:
    - `videotestsrc num-buffers=10`
    - `interlace`
    - caps filter: `video/x-raw,format=I420,interlace-mode=mixed`
    - `deinterlace`
    - caps filter: `video/x-raw,interlace-mode=progressive`
    - `fakevideosink name=fakevideosink`
  - `configs`:
    - `[validateflow, pad=fakevideosink:sink, record-buffers=true, buffers-checksum=true]`

- **Dependencies**
  - GStreamer elements: `videotestsrc`, `interlace`, `deinterlace`, `fakevideosink`.
  - GstValidate framework (`validateflow` config support, pad-level buffer capture/checksum).

- **Integration role**
  - Acts as a deterministic interlace/deinterlace regression test in the integration testsuite, checking both caps negotiation and transformed output consistency.

- **Risks**
  - Checksum-based assertions can be sensitive to plugin behavior changes, architecture/SIMD differences, or upstream algorithm updates.
  - Only `num-buffers=10` and one pixel format (`I420`) are covered; edge cases are not exercised.

- **Study notes**
  - Compare with alternate-mode test to understand coverage split between `interlace-mode=mixed` and other interlaced caps semantics.
  - Useful anchor for tracing how GstValidate stores/compares recorded checksums over time.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/interlace/interlace_deinterlace_alternate.validatetest`

- **Purpose**
  - Similar regression test path, but targets an alternate interlaced caps declaration style before `deinterlace`.
  - Validates that deinterlacing works when input caps are expressed as `video/x-raw(format:Interlaced),format=I420`.

- **Important symbols/configuration**
  - `args` pipeline:
    - `videotestsrc num-buffers=10`
    - `interlace`
    - caps filter: `video/x-raw\(format:Interlaced\),format=I420`
    - `deinterlace`
    - caps filter: `video/x-raw`
    - `fakevideosink name=fakevideosink`
  - `configs`:
    - `[validateflow, pad=fakevideosink:sink, record-buffers=true, buffers-checksum=true]`
  - Note: escaped `\(` `\)` indicates parser-sensitive caps syntax in this file format.

- **Dependencies**
  - Same core runtime dependencies as above: GStreamer interlace/deinterlace path + GstValidate tooling.

- **Integration role**
  - Expands compatibility coverage for caps negotiation/parsing variants (alternate interlaced caps expression), reducing risk of regressions in caps handling rather than only algorithm output.

- **Risks**
  - Caps syntax is less common and parser-fragile; failures may come from caps parsing changes rather than functional deinterlacing.
  - Output caps after `deinterlace` are broad (`video/x-raw`) vs explicitly progressive, so test intent is slightly less strict at the final caps stage.

- **Study notes**
  - Investigate how `format:Interlaced` maps to internal interlace metadata versus `interlace-mode` keys.
  - If debugging failures, inspect whether breakage is in negotiation/parsing, not necessarily in deinterlacing math.

