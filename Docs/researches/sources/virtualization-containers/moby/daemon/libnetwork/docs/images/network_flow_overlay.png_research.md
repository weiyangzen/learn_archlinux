# Research: sources/virtualization-containers/moby/daemon/libnetwork/docs/images/network_flow_overlay.png

Source group: `group-032522-fd051153f912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/network_flow_overlay.png`

**Purpose**
- Binary documentation image for libnetwork overlay flow (`network_flow_overlay`), intended for reader-facing architecture/packet-flow explanation.

**Important symbols/configuration**
- PNG file with embedded `tEXt` metadata containing a URL-encoded Draw.io `mxfile` payload.
- Metadata shows:
  - `host="www.draw.io"`
  - `modified="2019-12-05T16:04:38.421Z"`
  - `version="12.3.7"`
  - one diagram page (`Page-1`).
- This implies the source diagram is embedded in the PNG, even though editable XML is compressed/encoded in metadata rather than stored as a separate `.drawio` file here.

**Dependencies**
- Runtime: none (static asset).
- Authoring dependency: Draw.io/diagrams.net format compatibility for extracting/editing embedded `mxfile`.

**Integration role**
- Used by libnetwork docs as a rendered architectural figure.
- Acts as a frozen visual artifact for overlay-network behavior explanation.

**Risks**
- Diagram/source drift risk if people edit/re-export without preserving embedded metadata.
- Hard to review in diffs (binary-only changes).
- Tooling portability risk: not all editors preserve PNG text chunks.

**Study notes**
- If updates are needed, first extract/verify embedded `mxfile` from PNG text chunks.
- Prefer keeping a separate text-based source (`.drawio`/`.xml`) for auditable history.

---

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/vlans-deeper-look.gliffy`

**Purpose**
- Editable source diagram for VLAN segmentation in Docker/libnetwork docs (“deeper look” view).

**Important symbols/configuration**
- Gliffy JSON (`contentType: application/gliffy+json`, `version: 1.3`).
- Stage/config:
  - `width: 566`, `height: 581`
  - grid enabled, snap-to-grid disabled
  - theme: `com.gliffy.theme.beach_day`
- Core modeled concepts in objects/text:
  - Parent interfaces: `eth0.10`, `eth0.20`, `eth0.30`
  - VLAN IDs: `10`, `20`, `30`
  - Gateways: `10.1.10.1`, `10.1.20.1`, `10.1.30.1`
  - Container subnets per tier: `10.1.10.0/24`, `10.1.20.0/24`, `10.1.30.0/24`
  - Tier labels: `Frontend`, `Backend`, `Credit Cards`
  - Trunk label: `802.1Q Trunk` (single or bonded Ethernet links)
  - Host-level note: tiers isolated but communicate via parent interface/VLAN across Docker hosts.
- Visual encoding:
  - Color-separated VLAN paths/groups (green/orange/red).
  - Cloud/network symbols from Cisco stencil libraries.

**Dependencies**
- Authoring/viewing dependency on Gliffy schema + listed libraries (basic, flowchart, swimlanes, images, network/cisco stencils).
- Export pipeline dependency for producing the PNG used in docs.

**Integration role**
- Canonical editable source for the VLAN explainer image.
- Feeds rendered `vlans-deeper-look.png` consumed in docs.

**Risks**
- Large absolute-position object graph (`id`-heavy) is hard to manually diff/review.
- Potential mismatch risk between this source and exported PNG.
- Vendor-format lock-in (Gliffy tooling).

**Study notes**
- Treat this file as source-of-truth for content edits; regenerate PNG after changes.
- Validate textual labels/IPs carefully (they encode networking semantics for docs).

---

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/images/vlans-deeper-look.png`

**Purpose**
- Static rendered documentation image corresponding to the VLAN deep-dive diagram.

**Important symbols/configuration**
- Indexed-color PNG (`IHDR ... 8, color type 3`) with explicit palette (`PLTE` chunk visible).
- Binary raster export of the editable Gliffy model.

**Dependencies**
- Runtime: none (image asset).
- Upstream dependency: generated from `vlans-deeper-look.gliffy`.

**Integration role**
- Consumable artifact for Markdown/HTML docs where Gliffy source is not directly rendered.

**Risks**
- Binary-only diffs obscure semantic changes.
- Potential staleness if Gliffy source changes without re-export.
- Palette/indexed format can introduce export/render differences if regenerated with different tools.

**Study notes**
- When reviewing changes, compare against `.gliffy` text labels and structure, not only PNG diff.
- Keep export procedure deterministic to reduce noisy asset churn.

