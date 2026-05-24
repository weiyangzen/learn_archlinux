# Research: sources/virtualization-containers/podman/pkg/ps/ps.go

Source group: `group-034766-8e0b6cc67387`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/ps/ps.go`

**Purpose**
- Implements Podman container listing (`ps`) logic for local (non-remote) Linux/FreeBSD builds.
- Produces `[]entities.ListContainer` from libpod-managed containers, and optionally from storage-only “external” containers (e.g., buildah-created).

**Important symbols / configuration**
- `GetContainerLists(runtime, options)`:
  - Main entrypoint.
  - Builds filter funcs from `options.Filters`.
  - `all := options.All || options.Last > 0`.
  - Special case: if `status` filter exists, forces `all = true` (Docker-compatible behavior).
  - If not `all`, injects `status=running` filter.
  - Loads containers via `runtime.GetContainers(true, filterFuncs...)` (state-prefetch path).
  - Applies `Last` limit both before detailed per-container inspection and again after mixing externals.
- `ListContainerBatch(rt, ctr, opts)`:
  - Uses `ctr.Batch(...)` to reduce lock/state-query overhead.
  - Collects state, exit info, pid, ports, networks, health, restart count, optional namespace IDs, optional size, optional pod name.
  - Returns populated `entities.ListContainer`.
- `GetExternalContainerLists(runtime, filterExtFuncs...)` + `ListStorageContainer(...)`:
  - Enumerates storage containers from `runtime.StorageContainers()`.
  - Converts each to `entities.ListContainer`, with state `"storage"` and command `"buildah"`/`"storage"`.
- Namespace helpers:
  - `getNamespaceInfo(path)` reads `/proc/<pid>/ns/*` symlink and extracts bracketed namespace id via regex helper.
- Sorting helpers:
  - `SortCreateTime` (libpod containers): newest first (`After`).
  - `SortPSCreateTime` (final list): oldest first (`Created.Before`).

**Dependencies**
- Core libpod runtime/container APIs: `go.podman.io/podman/v6/libpod`, `define`, `entities`, `filters`.
- Networking port type: `go.podman.io/common/libnetwork/types`.
- Storage APIs/types: `go.podman.io/storage`, `go.podman.io/storage/types`.
- Host FS/proc inspection: `os.Readlink`, `/proc/.../ns/...`.
- Logging: `logrus`.

**Integration role**
- Acts as the data assembly layer behind `podman ps`-style listing.
- Bridges multiple sources:
  - libpod runtime-managed containers (rich runtime state),
  - storage-only/external containers (best-effort metadata).
- Enforces CLI-compatible filtering/selection semantics (`--all`, `--last`, `--filter status`, namespace/size/pod enrichment).

**Risks / edge cases**
- Final sort direction mismatch risk:
  - Internal pre-limit uses newest-first sort,
  - Final combined sort uses oldest-first; may produce surprising `--last` behavior after external merge.
- Staleness is accepted by design (`GetContainers(true)` comment): list may be slightly outdated.
- Namespace extraction depends on `/proc` readability and running PID; errors are ignored for namespace fields.
- Some expensive/runtime calls in batch can fail per container; non-fatal for time/size logs but fatal for others (PID, networks, health, etc.).
- External container image lookup can fail and abort listing for that container path.

**Study notes**
- Verify intended ordering semantics by checking callers/CLI expectations for `--last` and mixed external/internal sets.
- Review `filters.GenerateContainerFilterFuncs` and `GenerateExternalContainerFilterFuncs` for parity gaps.
- Check `entities.ListContainer.Status` usage: here it is filled from health status, while `State` carries lifecycle state.

