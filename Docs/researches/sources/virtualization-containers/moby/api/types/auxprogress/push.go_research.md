# Research: sources/virtualization-containers/moby/api/types/auxprogress/push.go

Source group: `group-032324-86613b887efd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/api/types/auxprogress/push.go`

### Purpose
Defines auxiliary progress payload types for image push operations, specifically for non-standard outcomes that need to be surfaced to API clients.

### Important symbols / configuration
- `type ManifestPushedInsteadOfIndex`
  - `ManifestPushedInsteadOfIndex bool` (`json:"manifestPushedInsteadOfIndex"`)  
    Sentinel flag, documented as always `true`.
  - `OriginalIndex ocispec.Descriptor` (`json:"originalIndex"`)  
    Descriptor for the intended multi-platform index.
  - `SelectedManifest ocispec.Descriptor` (`json:"selectedManifest"`)  
    Descriptor for the single manifest actually pushed.
- `type ContentMissing`
  - `ContentMissing bool` (`json:"contentMissing"`)  
    Sentinel flag, documented as always `true`.
  - `Desc ocispec.Descriptor` (`json:"desc"`)  
    Descriptor of the root object whose push failed due to missing content.

### Dependencies
- External: `github.com/opencontainers/image-spec/specs-go/v1` as `ocispec`
  - Uses `ocispec.Descriptor` to keep pushed-object references aligned with OCI image-spec types.
- No local functions or logic; pure data-model file.

### Integration role
- Lives under `api/types/auxprogress`, so these structs are likely serialized into push progress streams/events.
- Provides machine-detectable, typed “note” messages for clients/CLIs to distinguish:
  - fallback behavior (manifest pushed instead of index), and
  - hard failure cause (content missing).
- JSON tags indicate wire compatibility expectations with API consumers.

### Risks / edge cases
- “Always true” sentinel booleans rely on producer discipline; zero-value structs would violate intent if emitted uninitialized.
- Field names duplicate type intent (`ContentMissing.ContentMissing`), which can be awkward but stable for wire parsing.
- Backward/forward compatibility depends on consumers tolerating unknown/optional fields and correctly handling these auxiliary message types.

### Study notes
- Track where these structs are instantiated to verify sentinel booleans are explicitly set.
- Check push progress emitter path to see whether these are terminal events, warnings, or informational side-channel messages.
- Validate client handling paths for `manifestPushedInsteadOfIndex` vs `contentMissing` to understand UX/reporting differences.

