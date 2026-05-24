# Research: sources/base-system/networkmanager/docs/internal/hostname.drawio

Source group: `group-003900-09af9ddec8d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/docs/internal/hostname.drawio`

**Purpose**
- Source diagram (draw.io XML) defining NetworkManager hostname-selection workflow, including per-device evaluation and DNS resolution subflow.

**Important symbols / configuration**
- Root container: `<mxfile>` with editor metadata (`host=app.diagrams.net`, `version=24.4.13`, modified timestamp).
- Diagram model settings: `gridSize=10`, `pageWidth=827`, `pageHeight=1169`, orthogonal edges, swimlanes.
- Core decision/process nodes (by visible labels):
- `Static hostname set?` → if yes, `Use it`.
- `Build a sorted list of devices eligible for hostname evaluation`.
- Per-device swimlane: `Got a hostname from DHCP?`, then `Resolve via DNS`, then `Got a hostname from DNS?`.
- Fallback: `Hostname set externally?` → `Use it` if yes.
- DNS subflow swimlane:
- `systemd-resolved available?`
- `Resolve via systemd-resolved` / `spawn helper (dns, files)`
- `systemd-resolved replied?`
- `returned a result?`
- `spawn helper (files)`
- Labels `Y/N` encode branch semantics.

**Dependencies**
- Depends on diagrams.net/draw.io schema (`mxfile`, `mxGraphModel`, `mxCell`).
- Semantically depends on NM concepts documented in `hostname.md` (DHCP/DNS sources, external hostname, helper behavior).

**Integration role**
- Authoritative editable source for the rendered image consumed by docs (`hostname.png`) and referenced from `hostname.md`.

**Risks**
- Auto-generated cell IDs are opaque and fragile for diffs/reviews.
- Easy for XML diagram and narrative (`hostname.md`) to drift.
- Branch meaning is partly implicit (edge geometry + nearby `Y/N` text labels), which can be misread in raw XML.

**Study notes**
- Treat this as the canonical logic map; inspect labels, not cell IDs.
- Verify flow consistency against implementation paths for:
- static/transient hostname handling
- device ordering/eligibility
- DNS resolver fallback chain (`resolved` vs helper paths).

---

## FILE: `sources/base-system/networkmanager/docs/internal/hostname.md`

**Purpose**
- Human-readable explanation of hostname management behavior in NetworkManager, paired with workflow diagram.

**Important symbols / configuration**
- Explicit policy: if `/etc/hostname` (static hostname) exists, NM does not override; NM manages transient hostname only.
- Device list construction uses connection `hostname` settings and properties:
- `from-dhcp`
- `from-dns-lookup`
- `only-from-default`
- `priority` (tie-break: device with default route first).
- Evaluation order per device:
- DHCP-provided hostname first.
- Then reverse DNS using first IPv4 and first IPv6 addresses.
- DNS helper semantics:
- `dns` NSS service -> DNS query.
- `files` NSS service -> `/etc/hosts`.
- Final fallback: keep valid transient hostname set outside NM if no DHCP/DNS result is valid.

**Dependencies**
- Links to systemd-hostnamed semantics doc (`org.freedesktop.hostname1`).
- Depends on companion image `hostname.png` for workflow visualization.
- References NSS behavior (`nsswitch.conf`).

**Integration role**
- Internal design/behavior reference for maintainers; bridges high-level policy and lower-level resolution mechanisms.

**Risks**
- Doc can lag implementation (especially property behavior and tie-break rules).
- Typo-level ambiguity exists (`an hostname`) but does not affect technical meaning.
- “first IPv4/IPv6 addresses” can be implementation-sensitive if address ordering changes.

**Study notes**
- Use as requirements baseline for hostname-selection behavior tests.
- Cross-check documented properties against NM connection settings schema and runtime evaluation code.

---

## FILE: `sources/base-system/networkmanager/docs/internal/hostname.png`

**Purpose**
- Rendered artifact of the hostname workflow diagram for markdown consumption.

**Important symbols / configuration**
- PNG contains embedded `tEXt` chunk named `mxfile` with URL-encoded draw.io XML (provenance preserved in image).
- Represents same workflow as `hostname.drawio` for docs rendering.

**Dependencies**
- Produced from draw.io source.
- Referenced by `hostname.md` via `![Hostname management workflow](hostname.png ...)`.

**Integration role**
- Stable visual asset used by markdown viewers that cannot interpret draw.io XML directly.

**Risks**
- Binary diffs are noisy; hard to review semantic changes without checking `.drawio`.
- Potential drift if PNG is not regenerated after draw.io edits.
- Embedded XML metadata can increase file size and complicate reproducibility.

**Study notes**
- For logic review, prefer `hostname.drawio`; use PNG for quick visual scan.
- In change reviews, validate `.drawio` and `.png` are updated together.

