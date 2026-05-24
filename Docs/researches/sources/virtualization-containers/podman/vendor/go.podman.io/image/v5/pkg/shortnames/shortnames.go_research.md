# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/shortnames/shortnames.go

Source group: `group-035715-dee70dc7a51c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/shortnames/shortnames.go`

### Purpose
Implements Podman/image short-name resolution: detect whether an image reference is unqualified, resolve it to pull candidates, optionally prompt user selection, and persist alias decisions. Also provides a local-resolution variant used for local image lookup precedence.

### Important symbols and configuration
- `IsShortName`, `parseUnnormalizedShortName`: classify/parse names; treat `domain` containing `.`/`:` or `localhost` as fully qualified.
- `splitUserInput`: strips tag/digest for alias lookup while preserving them for re-attachment.
- `Add`, `Remove`: manage user short-name aliases via `sysregistriesv2`.
- `Resolved`:
  - `PullCandidates []PullCandidate`
  - resolution metadata: `rationale`, `originDescription`, `userInput`, `systemContext`
  - helpers: `Description()`, `FormatPullErrors(...)`
- `PullCandidate.Record()`: conditionally persists chosen candidate as alias.
- `Resolve(...)`: main pull-time resolver honoring `ShortNameMode`:
  - `Disabled`: no prompt, return all candidates
  - `Permissive`: prompt when possible; if no TTY, return all candidates
  - `Enforcing`: requires disambiguation prompt; errors without TTY
- `ResolveLocally(...)`: local search order:
  1. alias (if present)
  2. `localhost/...`
  3. unqualified-search registries
- Special override: `SystemContext.PodmanOnlyShortNamesIgnoreRegistriesConfAndForceDockerHub` forces docker.io behavior.

### Dependencies
- `go.podman.io/image/v5/docker/reference`: parse/normalize/tag/digest operations.
- `go.podman.io/image/v5/pkg/sysregistriesv2`: short-name mode, alias store, unqualified-search registries (+ origin metadata).
- `go.podman.io/image/v5/types`: `SystemContext`, short-name mode enums.
- `github.com/manifoldco/promptui` + `golang.org/x/term`: interactive candidate selection with TTY checks.
- `go.podman.io/image/v5/internal/multierr`: aggregate pull error formatting.
- `github.com/opencontainers/go-digest`: digest handling.

### Integration role
Sits on the critical boundary between user-facing image input and actual registry pull targets. It coordinates policy (`registries.conf` + mode), UX transparency (`Description`), persistence of trust decisions (`Record` alias), and fallback/error behavior in non-interactive environments.

### Risks and edge cases
- Non-TTY + `Enforcing` mode hard-fails ambiguous short names; automation can break if config/mode mismatched.
- Resolution behavior depends heavily on external config state (`registries.conf`, alias files), so environment drift changes outcomes.
- Candidate construction uses user input plus registry prefix; malformed inputs or uncommon reference forms fail early via parse normalization.
- Alias recording strips tag/digest (`TrimNamed`) before persisting; this is intentional but may surprise users expecting tag-specific alias persistence.
- `Resolve` and `ResolveLocally` have different intent/order semantics; callers must choose correctly to avoid behavioral mismatches.

### Study notes
- Read alongside `sysregistriesv2` alias + registry-loading code to understand effective precedence and origin reporting.
- Verify call sites always invoke `PullCandidate.Record()` after successful pull when required by mode/prompt flow.
- For debugging user reports, capture: input name, active short-name mode, TTY availability, alias origin, and unqualified-search registry list.

