# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/internal/exported/exported.go

Source group: `group-032870-cb770c445df4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/internal/exported/exported.go`

**Purpose**
- Provides small internal runtime helpers for Azure SDK HTTP response handling.
- Main roles: status-code checking, one-time response body download with caching, and a reusable in-memory read/seek/close wrapper for cached payload bytes.

**Important symbols / configuration**
- `HasStatusCode(resp *http.Response, statusCodes ...int) bool`
  - Nil-safe status matcher used for response classification.
- `PayloadOptions`
  - Currently only `BytesModifier func([]byte) []byte`; allows post-read byte transformation (example in comments: BOM removal).
- `Payload(resp *http.Response, opts *PayloadOptions) ([]byte, error)`
  - Reads `resp.Body`, applies modifier, caches bytes by replacing `resp.Body` with `*nopClosingBytesReader`.
  - If already cached (`resp.Body` already that type), returns cached bytes without re-reading network stream.
- `PayloadDownloaded(resp *http.Response) bool`
  - Type-check sentinel for cached-body state.
- `nopClosingBytesReader`
  - In-memory `Read`, `Seek`, `Close` implementation over `[]byte` with mutable `Set()` and direct `Bytes()` access.

**Dependencies**
- Standard library only: `net/http`, `io`, `errors`.
- Implicitly coupled to Azure SDK runtime/azcore layers via comments (“Exported as runtime...”, “used by azcore”).

**Integration role**
- Sits in vendored Azure SDK internals; likely used by pipeline/policy/error handling code that may need payload multiple times (logging, decoding, retry diagnostics) without consuming stream irreversibly.
- Enables deterministic repeated body access by normalizing body to an in-memory seekable wrapper.

**Risks / caveats**
- Full-body buffering (`io.ReadAll`) can spike memory on large responses.
- `Payload` closes original body after read; callers expecting original stream semantics must rely on replaced cached body.
- `BytesModifier` can mutate payload content globally for subsequent consumers; misuse may hide original bytes.
- `PayloadDownloaded` relies on concrete type assertion; fragile if body wrapping strategy changes.

**Study notes**
- Track where `runtime.Payload()` is called to understand expected body lifetimes and size assumptions.
- Confirm whether upstream policies guard large payload scenarios or stream-sensitive endpoints.
- Check whether `BytesModifier` is used for BOM-stripping or other normalization across SDK packages.

