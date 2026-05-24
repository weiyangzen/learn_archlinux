# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/cuda/sitemap.txt

Source group: `group-024228-4941f59ac3ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/cuda/index.md`

### Purpose
Documents the GStreamer CUDA support library at a high level: how to link it, API stability status, and runtime behavior toggles via environment variables.

### Important symbols / configuration
- `gstreamer-cuda-{{ gst_api_version.md }}.pc`
  - pkg-config entry to obtain compile/link flags.
- API status note
  - Explicitly marked **unstable**.
- `GST_CUDA_CRITICAL_ERRORS` (Since 1.24)
  - Comma-separated `CUresult` codes.
  - Causes process abort when matched CUDA driver errors are detected.
  - Example given: `2,700` (`CUDA_ERROR_OUT_OF_MEMORY`, `CUDA_ERROR_ILLEGAL_ADDRESS`).
- `GST_CUDA_ENABLE_STREAM_ORDERED_ALLOC` (Since 1.26)
  - Controls default use of stream-ordered allocation paths (e.g. `cuMemAllocAsync`).
  - Feature is otherwise off by default unless requested via buffer pool option.

### Dependencies
- CUDA Driver API semantics (`CUresult` codes, async allocation APIs).
- GStreamer build integration via pkg-config.
- Buffer pool option path (mentioned, but details are outside this file).

### Integration role
Acts as the entry doc for library consumers/integrators:
- Build-time integration: link flags via pkg-config.
- Runtime operational policy: fail-fast error handling and memory allocation mode defaults.

### Risks / operational concerns
- Unstable API implies potential breaking changes across versions.
- `GST_CUDA_CRITICAL_ERRORS` can intentionally terminate the process; useful for unrecoverable GPU faults but risky if set too broadly.
- Enabling stream-ordered allocation by default may change memory behavior/perf characteristics; should be validated per deployment/runtime.

### Study notes
- Track version-gated behavior (`Since 1.24`, `Since 1.26`) when correlating with deployed GStreamer versions.
- Follow-up reading needed in CUDA Driver API docs for exact `CUresult` mapping and in GStreamer CUDA buffer pool docs for option-level control details.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/cuda/sitemap.txt`

### Purpose
Minimal sitemap/index pointer for the CUDA docs section.

### Important symbols / configuration
- `gi-index`
  - Likely the only listed page entry for this doc subtree.

### Dependencies
- Depends on the docs tooling/site generator interpreting `sitemap.txt` and `gi-index`.

### Integration role
Provides navigation wiring for documentation generation/discovery, not runtime behavior.

### Risks / operational concerns
- Extremely sparse sitemap: if additional pages exist but are not listed, discoverability could be limited (cannot confirm from this file alone).

### Study notes
- Verify what `gi-index` resolves to in the generated docs and whether CUDA docs are intentionally single-page at this layer.

