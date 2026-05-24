# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/xml/error_utils.go

Source group: `group-032969-ed007bf2e0a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/xml/error_utils.go`

### Purpose
Parses AWS-style XML error response bodies into a normalized `ErrorComponents` struct (`Code`, `Message`, `RequestID`), handling two wire formats: wrapped (`<Error>...</Error>`) and unwrapped.

### Important symbols / configuration
- `type ErrorComponents`
  - Canonical output container for parsed error metadata.
- `GetErrorResponseComponents(r io.Reader, noErrorWrapping bool) (ErrorComponents, error)`
  - Main entry point.
  - `noErrorWrapping` toggles which XML shape to decode:
    - `true` → `noWrappedErrorResponse` (`Code`, `Message`, `RequestId` at top level).
    - `false` → `wrappedErrorResponse` (`Error>Code`, `Error>Message`, plus top-level `RequestId`).
  - Decode errors are wrapped with context via `fmt.Errorf(... %w ...)`.
  - Special-cases `io.EOF` as non-fatal.
- Internal decode structs:
  - `noWrappedErrorResponse` with XML tags:
    - `xml:"Code"`, `xml:"Message"`, `xml:"RequestId"`
  - `wrappedErrorResponse` with XML path tags:
    - `xml:"Error>Code"`, `xml:"Error>Message"`, `xml:"RequestId"`

### Dependencies
- Standard library only:
  - `encoding/xml` for deserialization
  - `io` for `Reader` and EOF sentinel
  - `fmt` for wrapped error construction

### Integration role
Sits in AWS SDK v2 XML protocol handling as a low-level utility used by higher-level error unmarshalling paths. It isolates XML shape differences so upstream logic can consume a single `ErrorComponents` model.

### Risks / edge cases
- `io.EOF` is treated as success; empty/truncated bodies may yield zero-value fields without error.
- `RequestId` tag spelling is fixed (`RequestId`), so alternate forms (e.g., `RequestID`) would be missed.
- Boolean format switch is caller-driven; wrong `noErrorWrapping` choice can silently produce empty fields.
- Unknown/extra XML fields are ignored by `encoding/xml`, which is usually good for compatibility but may hide schema drift.

### Study notes
- Compare this with JSON/protocol-specific error parsers to see how SDK normalizes cross-protocol error metadata.
- Trace call sites of `GetErrorResponseComponents` to understand when `noErrorWrapping` is selected and whether retries/logging rely on `RequestID`.


