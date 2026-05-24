# Research: sources/virtualization-containers/moby/daemon/libnetwork/docs/images/vlans-deeper-look.svg

Source group: `group-032523-90d57ff41231`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/vlans-deeper-look.svg`

- **Purpose**
  - Documentation diagram explaining Docker/libnetwork VLAN segmentation on a host using an `802.1Q` trunk.
  - Shows how multiple app tiers are isolated by VLAN/subnet while still sharing a physical parent NIC/trunk path.

- **Important symbols / configuration shown**
  - Host uplink and trunk: `eth0` with text noting “802.1Q Trunk” (single or bonded Ethernet links).
  - VLAN parent subinterfaces: `eth0.10`, `eth0.20`, `eth0.30`.
  - VLAN IDs: `10`, `20`, `30`.
  - Per-tier container subnets:
    - Frontend: `10.1.10.0/24`, gateway `10.1.10.1`
    - Backend: `10.1.20.0/24`, gateway `10.1.20.1`
    - Credit Cards: `10.1.30.0/24`, gateway `10.1.30.1`
  - Text claims tiers are isolated but can communicate via parent VLAN IDs / interfaces.

- **Dependencies**
  - Pure SVG asset (no script logic); depends on SVG-capable renderers (browser, docs viewer).
  - Semantically depends on surrounding libnetwork/macvlan docs for operational meaning and commands.

- **Integration role**
  - Serves as a conceptual reference image inside `daemon/libnetwork/docs`, likely embedded by Markdown docs for VLAN/macvlan trunk explanations.
  - Bridges Docker networking terms (parent, container `eth0`, subnet/gateway) with physical network constructs (trunk, VLAN tagging).

- **Risks / maintenance concerns**
  - High visual complexity and many absolute coordinates make manual edits error-prone.
  - Color meaning is implied, not explicitly legend-bound in the snippet, which can reduce accessibility.
  - Potential doc drift: if recommended topology/driver behavior changes, this static diagram can become outdated.

- **Study notes**
  - Read this as a mapping: **one physical/trunk link** -> **multiple VLAN-tagged parent interfaces** -> **separate container IP domains per tier**.
  - Cross-check with libnetwork/macvlan docs for exact runtime setup (network create flags, parent interface requirements, host switch config).


