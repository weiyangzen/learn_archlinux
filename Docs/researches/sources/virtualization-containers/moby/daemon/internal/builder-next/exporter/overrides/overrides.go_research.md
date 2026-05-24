# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/exporter/overrides/overrides.go

Source group: `group-032439-e49078585190`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/builder-next/exporter/overrides/overrides.go`

### Purpose
Provides a single sanitizer utility for image name overrides used by the builder/exporter path. It normalizes user-provided image references, rejects digest-qualified inputs, and returns a de-duplicated list of `repo:tag` strings.

### Important Symbols / Configuration
- `SanitizeRepoAndTags(names []string) ([]string, error)`
  - Skips empty entries.
  - Parses each input via `reference.ParseNormalizedNamed`.
  - Fails if parsed reference implements `reference.Digested` (`build tag cannot contain a digest`).
  - Applies `reference.TagNameOnly(ref)` so untagged names become tag-qualified (typically `:latest`).
  - De-duplicates by normalized/tagged string using `map[string]struct{}` while preserving first-seen input order in output.

### Dependencies
- Stdlib: `errors`
- External: `github.com/distribution/reference`
  - Core parsing/normalization and tag-defaulting behavior is delegated to this library.

### Integration Role
This is a guardrail/normalization layer at exporter override boundaries: it converts potentially messy CLI/API-provided names into canonical tag references acceptable for downstream image export/tagging logic.

### Risks / Edge Cases
- Any parsing strictness or normalization behavior changes in `distribution/reference` will directly affect accepted inputs and canonical output.
- Digest rejection is binary and immediate; mixed valid/invalid input fails whole operation.
- Implicit tag addition (`TagNameOnly`) may surprise callers expecting untagged names to remain untagged.

### Study Notes
- Key contract: output is unique, normalized, non-digested, tag-qualified names.
- Good test targets:
  - duplicate aliases collapsing after normalization,
  - empty inputs,
  - digest input rejection,
  - untagged input becoming tagged,
  - order preservation of first occurrence.

