# Research: sources/virtualization-containers/moby/integration/internal/image/load.go

Source group: `group-032722-f099ad35da87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/internal/image/load.go`

### Purpose
Helper for integration tests that builds a synthetic image tarball, calls Docker/Moby `ImageLoad`, parses the streamed JSON response, and returns the loaded image identifier (ID or ref string).

### Important symbols and behavior
- `Load(ctx, t, apiClient, imageFunc) string`
- Uses `t.TempDir()` as build context for `imageFunc`.
- Packages the temp dir with `archive.TarWithOptions`.
- Calls `apiClient.ImageLoad(ctx, rc, client.ImageLoadWithQuiet(true))`.
- Reads full response body, decodes newline-delimited `jsonstream.Message`.
- Extracts first matching:
  - `"Loaded image ID: <id>"`
  - `"Loaded image: <ref>"`
- Fails test via `t.Fatalf` if no identifier is found.

### Dependencies
- `github.com/moby/go-archive` for tar stream creation.
- `github.com/moby/moby/client` for daemon API call.
- `github.com/moby/moby/api/types/jsonstream` for decoding load output messages.
- `github.com/moby/moby/v2/internal/testutil/specialimage` for test image generation.
- `gotest.tools/v3/assert` for test assertions.

### Integration role
Acts as a reusable test utility in Moby integration tests: it abstracts image fixture generation + daemon load + output parsing, so test cases can focus on assertions against resulting image availability/metadata.

### Risks / fragility
- Parsing depends on exact stream text prefixes; daemon output format changes could break extraction.
- Entire response is buffered into memory (`io.ReadAll`), acceptable for tests but not streaming-friendly.
- Contains a seemingly redundant post-`NilError` check on `err` (`assert.Check(t, err)`), likely defensive/legacy and effectively unreachable for non-nil error paths.

### Study notes
- `ImageLoad` returns progress/status JSON messages, not just a plain result object.
- Test helpers often normalize daemon stream output (`TrimSpace`) before matching.
- Returning either ID or ref indicates tests must tolerate both daemon output variants.

