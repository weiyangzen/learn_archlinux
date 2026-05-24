# Research: sources/virtualization-containers/moby/daemon/libnetwork/cmd/ssd/Dockerfile

Source group: `group-032514-25f5218b2d80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/cmd/ssd/Dockerfile`

- **Purpose**
  - Builds a runnable image for `ssd.py`, a Docker Swarm networking diagnostic tool.
- **Important symbols/config**
  - Base image: `alpine:3.23`.
  - `PACKAGES` includes network/debug tooling (`iproute2`, `ipvsadm`, `ethtool`, `strace`, `drill`, `iperf`) plus build/runtime deps.
  - Python setup forces Python 2.7-era command names (`python`, `pip`, `easy_install`) via symlinks.
  - Installs `docker-py` from Git (`git://github.com/docker/docker-py.git`) instead of a pinned release.
  - Entrypoint: `python /ssd.py`.
- **Dependencies**
  - Host socket/netns mounts expected at runtime (`/var/run/docker.sock`, `/var/run/docker/netns`).
  - Privileged/host-network style execution implied by README examples.
- **Integration role**
  - Packaging layer for running the checker as a container in swarm troubleshooting flows.
- **Risks**
  - Python 2 + `easy_install` + unpinned git dependency is fragile and supply-chain risky.
  - `git://` transport may fail in restricted environments.
  - Alpine package names for Python 2 may be obsolete depending on mirror state.
- **Study notes**
  - Treat this as legacy tooling environment; modernization likely requires Python 3 + pinned SDK version.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/cmd/ssd/README.md`

- **Purpose**
  - Explains `ssd` use cases: node-local control-plane vs datapath consistency and cross-node gossip consistency.
- **Important symbols/config**
  - Main commands:
    - Default check: `ssd <network>`
    - Cluster state check: `ssd <network> gossip-consistency`
  - Runtime requirements shown: bind Docker socket and netns path, `--privileged`, often `--net=host`.
- **Dependencies**
  - Assumes Docker Swarm mode, overlay networks, services with replicas, ingress networking.
- **Integration role**
  - Operational guidance for SRE/devs validating libnetwork/IPVS programming and gossip convergence.
- **Risks**
  - Examples reference external image `sanimej/ssd` while code uses `docker/ssd`; potential doc/runtime mismatch.
  - Documentation focuses happy-path output, with limited failure interpretation guidance.
- **Study notes**
  - Key concept: compare network inspect (`--verbose`) state with kernel-programmed IPVS and ingress iptables behavior.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/cmd/ssd/ssd.py`

- **Purpose**
  - Implements swarm network diagnostics:
    - `default`: verify per-node IPVS/iptables programming against daemon control-plane state.
    - `gossip-consistency`: compare hashed network state across nodes by launching a global service.
- **Important symbols/config**
  - `which(...)`: resolves binaries with optional fallback paths.
  - `check_iptables(name, plist)`: validates `DOCKER-INGRESS` DNAT rules for published ports.
  - `get_namespaces(data, ingress=False)`: maps container names to network namespace paths; special handling for ingress sandbox.
  - `check_network(...)`: core reconciliation of daemon `Services/Tasks` (`LocalLBIndex`, `EndpointIP`) vs `ipvsadm -ln` output.
  - Commands in `__main__`:
    - `gossip-consistency`: creates global service `gossip-hash`, sleeps 5s, reads service logs, removes service.
    - `gossip-hash`: builds MD5 over sorted service/task fields and blocks forever after printing hash.
- **Dependencies**
  - Python 2 syntax/runtime.
  - Docker SDK for Python (`docker.APIClient`, swarm service APIs).
  - Host tools: `nsenter`, `bash`, `ifconfig`, `iptables`, `ipvsadm`.
  - Docker socket and `/var/run/docker/netns/*`.
- **Integration role**
  - Directly introspects daemon network state and kernel datapath from inside containerized diagnostics.
  - Used as an ad-hoc verification utility for libnetwork/swarm behavior.
- **Risks**
  - Python 2 EOL and legacy SDK patterns.
  - Non-deterministic readiness (`sleep(5)`) for global service log collection.
  - Mutates dictionaries during iteration (`del` while iterating `keys()`), safe in Py2 list-return semantics but brittle.
  - Uses MD5 for consistency digest (acceptable for checksum, not cryptographic integrity).
  - Assumes specific interface naming and `ifconfig` output (`eth1`, `inet addr`), environment-sensitive.
  - Potential cleanup leak if failures occur before `remove_service`.
- **Study notes**
  - This script is a strong example of swarm-era troubleshooting logic tied to IPVS ingress model.
  - `gossip-hash` intentionally parks the task so logs can be collected from global service replicas.

