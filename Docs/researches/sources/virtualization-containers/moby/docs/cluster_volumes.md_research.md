# Research: sources/virtualization-containers/moby/docs/cluster_volumes.md

Source group: `group-032674-1ee5ff8c62a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/docs/cluster_volumes.md`

### Purpose
Explains Docker Swarm **Cluster Volumes**: using CSI-based Docker managed plugins to provide cluster-aware volume lifecycle, placement, and scheduling behavior for Swarm services.

### Important Symbols / Configuration
- CSI plugin interface types in plugin `config.json`:
  - `docker.csicontroller/1.0`
  - `docker.csinode/1.0`
- Plugin socket + env linkage:
  - `interface.socket` (plugin socket name)
  - `CSI_ENDPOINT=/run/docker/plugins/<socket>`
- Required Linux capability:
  - `CAP_SYS_ADMIN`
- Required propagated mount for Swarm integration:
  - `propagatedMount: "/data/published"` (hard-coded expectation)
- Settable plugin config fields:
  - `settable: ["source"]` style pattern for runtime install/update config (`docker plugin install/set`)
- Cluster volume create/ops flags:
  - `docker volume create`: `--driver`, plus cluster flags (`--type`, `--sharing`, `--scope`, `--limit-bytes`, `--required-bytes`, `--group`)
  - `docker volume ls --cluster`
- Service mount syntax:
  - `--mount type=cluster,src=<name|group:...>,dst=...`
- Volume availability states:
  - `active`, `pause`, `drain`

### Dependencies
- Docker Engine managed plugin system (`docker plugin ...`).
- CSI-compatible storage plugin binaries, adapted from typical Kubernetes packaging.
- Swarm manager/worker plugin reporting and service scheduler behavior.

### Integration Role
- Bridges Swarm storage scheduling to CSI providers.
- Influences task placement using volume state/access constraints (`scope=single`, node availability, plugin-reported accessibility).
- Adds “group” abstraction so services can consume interchangeable pre-provisioned volumes.

### Risks / Caveats
- Operational fragility if manager nodes lack required CSI plugin: leadership change can break driver usability.
- No automatic cluster-wide plugin deployment; manual node-by-node consistency required.
- Alias names must match across nodes when using `--alias`.
- Split-component plugin constraints:
  - Doc says “Docker does support running two plugins with the same name” in a paragraph that otherwise describes limitations; likely wording inconsistency to verify against source behavior.
  - Node/controller driver split can prevent manager-node volume scheduling unless proxied as combined.
- Group volumes are not service-dedicated; compatibility assumptions (e.g., readonly sharing) can cause runtime mismatch.
- Removal requires `drain` + full unpublish.
- Explicit unsupported CSI features: snapshots, cloning, expansion.

### Study Notes
- This is implementation/operations guidance, not API reference.
- Highest-value details for future work:
  - exact plugin `config.json` requirements,
  - scheduler behavior tied to cluster-volume metadata,
  - lifecycle controls (`availability`) and group semantics.
- If building tooling/docs around this, validate split-plugin wording and current Swarm behavior in upstream docs/code before automating.

