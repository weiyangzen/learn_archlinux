# Research: sources/virtualization-containers/moby/daemon/libnetwork/docs/images/multi_tenant_8021q_vlans.gliffy

Source group: `group-032521-4e01cabf1277`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/macvlan_bridge_simple.gliffy`
- **Purpose**: Editable Gliffy source for a “simple macvlan bridge” topology diagram.
- **Important symbols/config**:
  - Host NIC: `eth1 172.16.86.0/24`
  - Router: `172.16.86.1/24`
  - Docker macvlan network: `pub_net (eth0)`
  - Containers: `container1 172.16.86.2/24`, `container2 172.16.86.3/24`
  - Embedded command:
    - `docker network create -d macvlan`
    - `--subnet=172.16.86.0/24`
    - `--gateway=172.16.86.1`
    - `-o parent=eth1 pub_net`
- **Dependencies**: Gliffy JSON schema, Gliffy shape libraries/stencils.
- **Integration role**: Canonical editable source; used to regenerate/export PNG/SVG documentation assets.
- **Risks**: Source/export drift (Gliffy vs PNG/SVG), stale IP/interface examples, no executable validation.
- **Study notes**: Treat this as the primary truth for labels and topology intent; compare against SVG text nodes for consistency checks.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/macvlan_bridge_simple.png`
- **Purpose**: Raster export of the simple macvlan bridge topology.
- **Important symbols/config**: Not reliably reviewable from binary blob here; expected to mirror the Gliffy/SVG content.
- **Dependencies**: PNG rendering pipeline only.
- **Integration role**: Display-friendly static asset for docs/readme rendering.
- **Risks**: Non-diffable semantic changes, text can become blurry on scaling, easy to drift from editable source.
- **Study notes**: Validate visually against `.gliffy`/`.svg` after edits; prefer source edits upstream.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/macvlan_bridge_simple.svg`
- **Purpose**: Vector export of the same simple macvlan bridge diagram.
- **Important symbols/config**: Preserves textual labels from Gliffy (same network/IP/command values), with explicit SVG text/path elements.
- **Dependencies**: SVG renderer; generated gradients and transformed groups from export tool.
- **Integration role**: Scalable doc asset (better for web/docs zoom than PNG).
- **Risks**: Machine-generated SVG is verbose and hard to hand-edit; potential mismatch with Gliffy source over time.
- **Study notes**: Best machine-readable asset for extracting labels programmatically; still treat Gliffy as authoring source.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/multi_tenant_8021q_vlans.gliffy`
- **Purpose**: Editable Gliffy source for multi-tenant macvlan using 802.1Q trunking.
- **Important symbols/config**:
  - Host uplink: `eth0 - 802.1q trunk`
  - Subinterfaces: `eth0.10`, `eth0.20`, `eth0.30`
  - Containers/tenants:
    - `container1 - vlan10 192.168.1.2/24`
    - `container2 - vlan20 172.16.1.2/24`
    - `container3 - vlan30 10.1.1.2/16`
  - Router/gateways:
    - `vlan10 - 192.168.1.1/24`
    - `vlan20 - 172.16.1.1/24`
    - `vlan30 - 10.1.1.1/16`
- **Dependencies**: Gliffy JSON + shape libraries.
- **Integration role**: Authoritative editable topology for tenant/VLAN segmentation docs.
- **Risks**: VLAN/IP examples can become misleading if copied as production defaults; export drift risk.
- **Study notes**: Good reference for conceptual isolation boundaries and subinterface naming conventions.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/multi_tenant_8021q_vlans.png`
- **Purpose**: Raster export of the multi-tenant 802.1Q VLAN topology.
- **Important symbols/config**: Not extractable from raw binary text here; expected to reflect Gliffy/SVG labels.
- **Dependencies**: PNG tooling/rendering only.
- **Integration role**: Static image for documentation display.
- **Risks**: Hard to review in diffs; accessibility/searchability weaker than SVG/text docs.
- **Study notes**: Use for quick visual consumption; verify against `.gliffy`/`.svg` for authoritative values.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/multi_tenant_8021q_vlans.svg`
- **Purpose**: Vector export of the 802.1Q multi-tenant topology.
- **Important symbols/config**: Carries the same VLAN IDs, subinterfaces, container IPs, and router gateway mappings as Gliffy.
- **Dependencies**: SVG viewer/renderers; generated transforms/paths from export process.
- **Integration role**: Scalable, inspectable diagram asset for web/docs.
- **Risks**: Verbose generated structure complicates manual edits; may diverge from Gliffy source.
- **Study notes**: Useful for text extraction and consistency checks of VLAN/IP annotations.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/network_flow_bridge.png`
- **Purpose**: Bridge network flow diagram in PNG form (from filename and embedded metadata).
- **Important symbols/config**:
  - Contains embedded Draw.io metadata (`mxfile` in PNG text chunk), including:
    - host: `www.draw.io`
    - modified: `2019-12-05T16:04:05.578Z`
    - version: `12.3.7`
    - page name: `Page-1`
- **Dependencies**: Draw.io export pipeline + PNG renderer.
- **Integration role**: Static diagram artifact for bridge networking flow documentation.
- **Risks**: Source diagram file is not present in this item; hard to edit/review semantically from PNG alone.
- **Study notes**: If future edits are needed, recover or locate the original `.drawio`/XML source rather than patching the PNG.

