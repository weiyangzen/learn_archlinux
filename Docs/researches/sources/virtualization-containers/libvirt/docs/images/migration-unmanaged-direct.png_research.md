# Research: sources/virtualization-containers/libvirt/docs/images/migration-unmanaged-direct.png

Source group: `group-029548-c73ff87b8916`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/docs/images/event_loop_simple.png`
- **Purpose:** Raster diagram for the “simple event loop” flow used in docs.
- **Important symbols/config:** Binary PNG asset (non-editable structure in practice); appears exported from Inkscape.
- **Dependencies:** Consumed by docs HTML as a static image.
- **Integration role:** Published image fallback/primary render alongside its SVG source.
- **Risks / study notes:** Easy to drift from `event_loop_simple.svg`; binary diffs are noisy and hard to review.

### `sources/virtualization-containers/libvirt/docs/images/event_loop_simple.svg`
- **Purpose:** Editable source of a single-thread loop flowchart.
- **Important symbols/config:** Nodes `quit := false`, decision `quit?`, `message := get_next_message()`, `process_message(message)`, `exit()`; true/false control paths; Inkscape metadata and `foreignObject`+`text` dual labeling.
- **Dependencies:** SVG renderer, Helvetica availability (or fallback), optional `foreignObject` support.
- **Integration role:** Canonical diagram definition likely used to regenerate PNG.
- **Risks / study notes:** `foreignObject` text can render inconsistently; maintain both SVG and PNG sync.

### `sources/virtualization-containers/libvirt/docs/images/event_loop_worker.png`
- **Purpose:** Raster diagram for worker-based event loop architecture.
- **Important symbols/config:** PNG export counterpart to worker SVG.
- **Dependencies:** Static docs image pipeline.
- **Integration role:** Display asset for documentation delivery.
- **Risks / study notes:** Same sync risk with `event_loop_worker.svg`; binary edits are opaque.

### `sources/virtualization-containers/libvirt/docs/images/event_loop_worker.svg`
- **Purpose:** Editable two-lane flowchart contrasting controller loop and worker loop.
- **Important symbols/config:** Left lane: `get_next_message()`, decision/exit loop; right lane: `wait_for_message()`, `process_message()`, decision/exit; gradient background lanes via `<linearGradient>` defs; dashed inter-lane message arrow.
- **Dependencies:** SVG support for gradients and `foreignObject` fallback text handling.
- **Integration role:** Shows separation of queueing and processing behavior in docs.
- **Risks / study notes:** Keep semantics consistent with simple-loop figure; lane coloring and dashed arrow convey key architectural intent.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-daemon-arch.png`
- **Purpose:** Raster architecture diagram of libvirt + daemon split.
- **Important symbols/config:** PNG export of daemon architecture figure.
- **Dependencies:** Static docs install and browser image support.
- **Integration role:** Public-facing visual for URI/driver layering.
- **Risks / study notes:** Potentially stale labels if backend ecosystem changes.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-daemon-arch.svg`
- **Purpose:** Editable architecture model of local libvirt API and remote libvirtd path.
- **Important symbols/config:** Driver blocks (`xen`, `qemu`, `openvz`, `lxc`, `test`, `remote`), labeled layers (`Public API`, `Driver API`, `Driver Impl`), URI examples (`lxc://host/`), arrows from app to local libvirt to daemon to remote host.
- **Dependencies:** SVG engine; generated via `fig2dev` (comment metadata).
- **Integration role:** Explains when URI selection uses local vs remote driver chains.
- **Risks / study notes:** Includes historically old backend names (`openvz`); review for modern accuracy.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-driver-arch.png`
- **Purpose:** Raster architecture diagram focused on single libvirt driver path.
- **Important symbols/config:** PNG counterpart of driver-arch SVG.
- **Dependencies:** Docs image install list.
- **Integration role:** Simplified visual for direct driver selection (`lxc:///` style URI).
- **Risks / study notes:** Same stale-label risk as daemon-arch; raster-only edits are expensive.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-driver-arch.svg`
- **Purpose:** Editable “driver architecture” figure for direct local driver usage.
- **Important symbols/config:** Driver list stack, `URI` text (`lxc:///`), single libvirt box with layer separators and angled layer labels.
- **Dependencies:** `fig2dev`-style SVG primitives (`rect`, `polyline`, clipPaths for arrows).
- **Integration role:** Complements daemon-arch by showing non-remote path emphasis.
- **Risks / study notes:** Keep URI example and backend list aligned with current docs narrative.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-object-model.png`
- **Purpose:** Raster object model diagram.
- **Important symbols/config:** PNG version of object relationship graph.
- **Dependencies:** Static image pipeline.
- **Integration role:** Reader-facing quick view of libvirt object handles.
- **Risks / study notes:** Relationship multiplicities should be verified against API docs when updated.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-object-model.svg`
- **Purpose:** Editable graph of libvirt handle/object relationships.
- **Important symbols/config:** Nodes: `virConnectPtr`, `virDomainPtr`, `virNetworkPtr`, `virStoragePoolPtr`, `virStorageVolPtr`; curved connector polylines; multiplicity markers (`n`).
- **Dependencies:** SVG vector rendering.
- **Integration role:** Encodes ownership/association cardinality for API users.
- **Risks / study notes:** No inline explanatory legend beyond labels; study with corresponding prose to avoid over-interpreting arrow semantics.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-virConnect-example.png`
- **Purpose:** Raster walkthrough diagram for `virConnectOpen*` call flow.
- **Important symbols/config:** PNG asset corresponding to virConnect example flow.
- **Dependencies:** Static docs publishing.
- **Integration role:** Demonstrates client/libvirt/libvirtd dispatch path.
- **Risks / study notes:** Provided byte dump appears to contain a second PNG stream after an `IEND`; verify file integrity in-repo.

### `sources/virtualization-containers/libvirt/docs/images/libvirt-virConnect-example.svg`
- **Purpose:** Editable call-flow diagram for `virConnectOpen`, `virConnectOpenReadOnly`, `virConnectOpenAuth`.
- **Important symbols/config:** Boxes for CLI command (`virsh -c qemu:///system list --all`), libvirt.so, libvirtd, remote driver (`remoteOpen`), dispatch (`remoteDispatchOpen`), and direction arrows.
- **Dependencies:** SVG rendering; `fig2dev` output structure.
- **Integration role:** Bridges user CLI action to internal API/dispatch sequence.
- **Risks / study notes:** Text is dense; spacing/font changes can easily reduce readability.

### `sources/virtualization-containers/libvirt/docs/images/meson.build`
- **Purpose:** Declares docs image assets and installation/copy behavior.
- **Important symbols/config:** `docs_image_files` list, `install_data(...)`, Meson version gate (`>=0.64.0`) using `fs.copyfile(file)` vs legacy `configure_file(..., copy: true)`, and `install_web_files` mapping.
- **Dependencies:** Meson build system, `docs_html_dir`, `install_web_deps`, `install_web_files`.
- **Integration role:** Ensures docs images are installed and available in uninstalled build-tree web previews.
- **Risks / study notes:** Filename list is manual; adding/removing images requires synchronized list maintenance.

### `sources/virtualization-containers/libvirt/docs/images/migration-managed-direct.png`
- **Purpose:** Raster migration topology for managed direct migration.
- **Important symbols/config:** PNG counterpart of managed-direct SVG.
- **Dependencies:** Docs image packaging.
- **Integration role:** Visual aid for control/data paths in managed direct mode.
- **Risks / study notes:** Must stay consistent with managed-p2p/native/tunnel/unmanaged variants.

### `sources/virtualization-containers/libvirt/docs/images/migration-managed-direct.svg`
- **Purpose:** Editable migration diagram where client orchestrates both source and destination libvirtd.
- **Important symbols/config:** Source/Dest host boxes with VMs and `libvirtd`; separate Client Host (`management app`, `libvirt.so`); thick arrows from client libvirt to both daemons.
- **Dependencies:** SVG renderer; fig2dev-generated primitives.
- **Integration role:** Documents management-plane topology for “managed direct”.
- **Risks / study notes:** Arrow direction is the key differentiator; easy to confuse with p2p if modified carelessly.

### `sources/virtualization-containers/libvirt/docs/images/migration-managed-p2p.png`
- **Purpose:** Raster migration topology for managed peer-to-peer migration.
- **Important symbols/config:** PNG counterpart of managed-p2p SVG.
- **Dependencies:** Docs install set.
- **Integration role:** Shows that source daemon initiates destination daemon interaction.
- **Risks / study notes:** Visually close to managed-direct; label/arrow fidelity matters.

### `sources/virtualization-containers/libvirt/docs/images/migration-managed-p2p.svg`
- **Purpose:** Editable managed p2p migration topology.
- **Important symbols/config:** Client controls source `libvirtd`; additional direct source→dest daemon arrow (core p2p distinction); includes Client Host box.
- **Dependencies:** SVG primitives and clipPath-based arrowheads.
- **Integration role:** Explains command still originates on client, but migration handshake is daemon-to-daemon.
- **Risks / study notes:** This is the canonical contrast against managed-direct; review arrows first during audits.

### `sources/virtualization-containers/libvirt/docs/images/migration-native.png`
- **Purpose:** Raster migration topology for native hypervisor migration path.
- **Important symbols/config:** PNG counterpart of native SVG.
- **Dependencies:** Static docs image list.
- **Integration role:** Shows direct host-controller interaction without external client box.
- **Risks / study notes:** Terminology “native” can be misunderstood; rely on arrows and labels.

### `sources/virtualization-containers/libvirt/docs/images/migration-native.svg`
- **Purpose:** Editable native migration topology.
- **Important symbols/config:** Source and destination host boxes with `libvirtd`; top cross-host control path plus destination controller arrow; no separate client host region.
- **Dependencies:** SVG renderer.
- **Integration role:** Documents a more direct host-to-host style migration flow.
- **Risks / study notes:** Compare with `migration-tunnel.svg` to understand control/data path shift.

### `sources/virtualization-containers/libvirt/docs/images/migration-tunnel.png`
- **Purpose:** Raster topology for tunnelled migration.
- **Important symbols/config:** PNG counterpart of tunnel SVG.
- **Dependencies:** Docs image packaging.
- **Integration role:** Reader-facing diagram for tunneled route.
- **Risks / study notes:** Path interpretation depends on arrow orientation; keep high contrast and clear.

### `sources/virtualization-containers/libvirt/docs/images/migration-tunnel.svg`
- **Purpose:** Editable tunnel migration topology.
- **Important symbols/config:** Vertical control arrows at source/dest `libvirtd` and a lower cross-host path between hosts (indicating tunneled data/control routing).
- **Dependencies:** SVG rendering.
- **Integration role:** Contrasts with native direct path by routing behavior.
- **Risks / study notes:** Without accompanying prose, “tunnel” may be ambiguous; maintain labeling consistency in docs text.

### `sources/virtualization-containers/libvirt/docs/images/migration-unmanaged-direct.png`
- **Purpose:** Raster topology for unmanaged direct migration.
- **Important symbols/config:** PNG counterpart of unmanaged-direct SVG.
- **Dependencies:** Installed as docs static image.
- **Integration role:** Visual for workflows where libvirtd is not the hypervisor control endpoint.
- **Risks / study notes:** Easy to misread as managed-p2p unless `HV Ctrl` distinction is visible.

### `sources/virtualization-containers/libvirt/docs/images/migration-unmanaged-direct.svg`
- **Purpose:** Editable unmanaged direct migration topology.
- **Important symbols/config:** Source/Dest controller labels are `HV Ctrl` (not `libvirtd`); includes Client Host with management app/libvirt.so plus source→dest control arrow.
- **Dependencies:** SVG primitives from fig2dev pipeline.
- **Integration role:** Captures unmanaged mode where hypervisor-native controller participates directly.
- **Risks / study notes:** `HV Ctrl` vs `libvirtd` is the semantic core; preserve that distinction in any edits.

