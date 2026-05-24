# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/shortnames/shortnames.go

Source group: `group-027989-87c211758dd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/shortnames/shortnames.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/shortnames/shortnames.go)

**Purpose**
- Implements short-name image resolution for pulls/local lookup in Podman/Buildah image stack.
- Converts unqualified names (e.g. `alpine`) into fully-qualified pull candidates using:
  - explicit short-name aliases,
  - unqualified-search registries,
  - optional interactive disambiguation.

**Important symbols and configuration**
- `IsShortName`, `parseUnnormalizedShortName`: classify/parse short vs fully-qualified refs.
- `splitUserInput`: strips tag/digest for alias lookup, preserves and reapplies later.
- `Add` / `Remove`: manage user short-name aliases via `sysregistriesv2`.
- `Resolved`:
  - `PullCandidates []PullCandidate`
  - `Description()` for user-facing resolution rationale
  - `FormatPullErrors()` aggregates pull failures.
- `PullCandidate.Record()`: persists chosen candidate as alias when `record=true`.
- `Resolve(ctx, name)`:
  - honors `ShortNameMode` (`Disabled`, `Permissive`, `Enforcing`)
  - honors `ctx.PodmanOnlyShortNamesIgnoreRegistriesConfAndForceDockerHub`
  - can prompt user via `promptui` if ambiguous and TTY exists.
- `ResolveLocally(ctx, name)`:
  - local candidate order: alias -> `localhost/` -> unqualified-search registries.

**Dependencies**
- Internal/container stack:
  - `go.podman.io/image/v5/docker/reference` for parsing/normalization/tag-digest ops.
  - `go.podman.io/image/v5/pkg/sysregistriesv2` for alias + registries.conf resolution.
  - `go.podman.io/image/v5/types` for `SystemContext`/short-name mode.
  - `go.podman.io/image/v5/internal/multierr` for aggregated error formatting.
- External:
  - `github.com/manifoldco/promptui` for interactive selection.
  - `golang.org/x/term` for TTY detection.
  - `github.com/opencontainers/go-digest` for digest handling.

**Integration role**
- Core decision point before pulling images when input may be unqualified.
- Bridges CLI/API behavior and registry policy (`registries.conf`, aliases, mode).
- Delegates persistence and config origin tracking to `sysregistriesv2`.
- Exposes caller contract: after successful pull, caller should invoke `PullCandidate.Record()`.

**Risks / edge cases**
- Caller omission of `Record()` means no alias learning despite user selection.
- Ambiguous short names in enforcing mode fail in non-TTY contexts.
- No candidate deduplication; alias/localhost/USR may overlap.
- Short-name heuristic treats domains without `.`/`:` and not `localhost` as short; single-label private registry patterns may be interpreted as short.
- Behavior depends heavily on external config (`registries.conf`, alias files), so runtime environment can change outcomes.

**Study notes**
- Resolution precedence in `Resolve`: fully-qualified passthrough -> forced Docker Hub (optional) -> alias -> USR list -> prompt/TTY-mode handling.
- `rationale` enum is used only for user-facing transparency and pull-error context, not pull mechanics.
- `ResolveLocally` is intentionally broader than `Resolve` (includes `localhost` and all USRs, no prompt).

