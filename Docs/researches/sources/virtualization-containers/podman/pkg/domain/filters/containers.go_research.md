# Research: sources/virtualization-containers/podman/pkg/domain/filters/containers.go

Source group: `group-034703-61541665cc67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/domain/filters/containers.go`

**Purpose**
- Builds container filter predicates for three contexts:
  - `GenerateContainerFilterFuncs` for normal libpod containers.
  - `GeneratePruneContainerFilterFuncs` for prune-safe subset.
  - `GenerateExternalContainerFilterFuncs` for storage/external container views (`types.ListContainer`).

**Important symbols / behavior**
- Build tag: `!remote && (linux || freebsd)` (server-side/local runtime only).
- Core helpers: `prepareUntilFilterFunc`, `filters.ComputeUntilTimestamp`, `filters.FilterID`, label matchers.
- Rich filter keys: `id`, `name`, `status`, `exited`, `ancestor`, `before/since/until`, `pod`, `network`, `restart-policy`, `volume`, `health`, `command`, `should-start-on-boot`.
- `status` normalizes `stopped -> exited` for Docker-compat behavior.
- `network` supports `network=container:<id|name>` for regular containers.

**Dependencies**
- `libpod.Runtime`, `libpod.Container`, `libpod.Pod`.
- `define` constants/errors/status parsing.
- Common filter/util packages and `storage.Container` for external lookup.

**Integration role**
- Central translation layer from CLI/API filter strings into executable predicates used by list/prune flows.
- Encodes compatibility semantics (Docker-like aliasing and partial ID matching).

**Risks / edge cases**
- Possible panic on empty command arrays: `c.Command()[0]` and `listContainer.Command[0]`.
- External `pod` filter appears suspicious: compares pod ID against `listContainer.ID` (container ID), likely mismatch-prone.
- `ancestor` loops `filterValues` but regex checks use full `filterValues` each iteration (redundant/inefficient).
- `network=container:<...>` does runtime lookup per container evaluation (can be expensive at scale).
- `should-start-on-boot`: multiple values are parsed, but last parsed value effectively wins.
- `restart-policy` returns a function plus error for invalid policies; caller error handling must be consistent.

**Study notes**
- Compare semantics of multi-value `before/since` with Docker expectations.
- Confirm external-container field mapping (`pod` logic) against `types.ListContainer` schema.
- Audit command-field assumptions where empty command metadata is possible.

---

## `sources/virtualization-containers/podman/pkg/domain/filters/pods.go`

**Purpose**
- Produces pod-level filter predicates via `GeneratePodFilterFunc`.

**Important symbols / behavior**
- Filters: `ctr-ids`, `ctr-names`, `ctr-number`, `ctr-status`, `id`, `name`, `status`, `label`, `label!`, `until`, `network`.
- Status validation is explicit; container-status path remaps configured/stopped to `created`/`exited`.
- Network filtering resolves network names via runtime inspect, then checks pod infra container networks.

**Dependencies**
- `libpod.Pod`, `libpod.Runtime`.
- `define` for status constants/errors.
- Shared filter and regex utilities.

**Integration role**
- Backend predicate builder for pod list/query commands, including nested container-state filtering inside pods.

**Risks / edge cases**
- `ctr-names` returns inside the loop on first container, so only first container name is effectively checked.
- `until` recomputes/parses timestamp on every pod evaluation (performance + parse errors become silent false).
- `ctr-number` treats any parse failure in input values as immediate non-match (no partial tolerance).

**Study notes**
- `ctr-names` early-return pattern is likely a correctness bug and worth targeted test coverage.
- Consider hoisting `until` timestamp parsing out of closure, mirroring container/volume patterns.

---

## `sources/virtualization-containers/podman/pkg/domain/filters/volumes.go`

**Purpose**
- Builds volume filter predicates for general and prune operations:
  - `GenerateVolumeFilters`
  - `GeneratePruneVolumeFilters`

**Important symbols / behavior**
- Supported filters include `after/since`, `name`, `driver`, `scope`, `label`, `label!`, `opt`, `until`, `dangling`, `anonymous`.
- Helper constructors:
  - `createAfterFilterVolumeFunction`
  - `createUntilFilterVolumeFunction`
  - `createAnonymousFilterVolumeFunction`
- Boolean filters accept Docker-like forms (`true/false/1/0`) with inversion logic for false values.

**Dependencies**
- `libpod.Volume`, `libpod.Runtime`.
- Common timestamp/label filtering helpers.
- Local regex util (`go.podman.io/podman/v6/pkg/util`).

**Integration role**
- Canonical mapping from user filter expressions to `libpod.VolumeFilter` functions across list/prune commands.

**Risks / edge cases**
- `after` and `since` are treated identically (both map to `createAfter...`), so semantic divergence is not represented.
- Multi-value boolean filters (`dangling`, `anonymous`) are OR-combined; contradictory values can produce broad matches.
- `opt` uses exact key (and optional value) matching only; no regex/wildcard semantics.

**Study notes**
- Validate `after/since` parity against CLI/API docs and Docker behavior.
- The helper structure is cleaner than container/pod files and is a good reference pattern for future filter additions.

