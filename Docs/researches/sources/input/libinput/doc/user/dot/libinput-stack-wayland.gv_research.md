# Research: sources/input/libinput/doc/user/dot/libinput-stack-wayland.gv

Source group: `group-022657-251eff2dcabf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/doc/user/dot/evemu.gv`
- Purpose: Minimal architecture sketch contrasting the normal `Kernel -> libinput -> X Server` path with an `evemu` capture path.
- Important symbols/configuration: `rankdir="LR"`, `shape="box"`, nodes `kernel`, `libinput`, `xserver`, `evemu`, `stdout`.
- Dependencies: Graphviz DOT only; conceptual dependency on Linux input events and tools (`libinput`, `evemu`).
- Integration role: Supports user docs by showing where `evemu` sits relative to the input stack.
- Risks: Highly simplified; omits device nodes, permissions, and any bidirectional/control paths.
- Study notes: Read as a topology diagram, not behavioral timing or API contract.

## `sources/input/libinput/doc/user/dot/libinput-contexts.gv`
- Purpose: Shows two independent libinput contexts consuming the same kernel event devices.
- Important symbols/configuration: Clustered graph (`Kernel`, `Compositor process`, `libinput debug-events`), port-qualified edges (`event0:e -> libinput:w`), `splines=line`, `rankdir="LR"`.
- Dependencies: DOT clusters and edge attributes (`ltail`, labels); runtime concepts are `/dev/input/event*`, compositor libinput context, debug-events context.
- Integration role: Explains that a compositor and debugging tool can each create their own context over the same devices, with outputs to Wayland client vs `stdout`.
- Risks: Can be misread as guaranteed safe concurrent access behavior in all environments; real access/arbitration details are not shown.
- Study notes: Key takeaway is separation of contexts and outputs, not process lifecycle details.

## `sources/input/libinput/doc/user/dot/libinput-record.gv`
- Purpose: Mirrors `evemu.gv` but for `libinput record`, showing capture path alongside regular stack.
- Important symbols/configuration: Nodes `kernel`, `libinput`, `xserver`, `record` (`label="libinput record"`), `stdout`.
- Dependencies: DOT plus conceptual tools (`libinput`, `libinput record`).
- Integration role: Documentation aid for troubleshooting/repro capture flow from kernel events to recorded output.
- Risks: No indication of replay format, metadata, or interaction with compositor/X ownership.
- Study notes: Best used with surrounding prose that defines what gets recorded and how it is consumed.

## `sources/input/libinput/doc/user/dot/libinput-stack-gnome.gv`
- Purpose: GNOME-on-X.Org relationship sketch linking settings, mutter, X server, xf86 input driver, and libinput.
- Important symbols/configuration: Clusters for `X.Org` and `gsettings`; node ids/labels differ (`gcc` labeled `gnome-control-center`, `gsd` labeled `mutter`).
- Dependencies: GNOME components (`gnome-control-center`, `gsettings`, `mutter`) and X stack (`X Server`, `xf86-input-libinput`, `libinput`).
- Integration role: Places libinput in the wider desktop stack, including how settings/control components connect.
- Risks: Naming can confuse readers (`gcc`/`gsd` ids vs labels); diagram is directional but not exhaustive of real control/data flow.
- Study notes: Treat node labels as authoritative human-facing names; ids are DOT internals.

## `sources/input/libinput/doc/user/dot/libinput-stack-wayland.gv`
- Purpose: Basic Wayland input stack diagram.
- Important symbols/configuration: Kernel cluster with `/dev/input/event0/1`, compositor cluster containing `libinput`, edge label `Wayland protocol`.
- Dependencies: Wayland compositor model and kernel event devices.
- Integration role: Canonical high-level pipeline: kernel events into compositor’s libinput, then protocol events to clients.
- Risks: Abstracts away compositor internals, security boundaries, and seat/device routing details.
- Study notes: Good baseline before reading seat/context-specific diagrams.

## `sources/input/libinput/doc/user/dot/libinput-stack-xorg.gv`
- Purpose: Basic X.Org input stack diagram with `xf86-input-libinput` context.
- Important symbols/configuration: Nested clusters (`X server process` -> `xf86-input-libinput`), edge label `X protocol`, kernel event nodes.
- Dependencies: X server architecture and libinput-backed xf86 driver.
- Integration role: Documents how kernel events enter X server-side libinput path before reaching X11 clients.
- Risks: Duplicate `libinput;` declaration may visually confuse source readers, though intent is clear.
- Study notes: Compare directly with Wayland stack diagram to understand where protocol boundary moves.

## `sources/input/libinput/doc/user/dot/plugin-stack.gv`
- Purpose: Illustrates a plugin pipeline feeding into libinput core before compositor consumption.
- Important symbols/configuration: Clustered `Plugin pipeline` with ordered script-like nodes `00-foo.lua` -> `10-bar.lua`; `libinput core`; API edge labeled `libinput API`.
- Dependencies: DOT clusters plus conceptual plugin stage ordering.
- Integration role: Communicates extensibility hook point between raw kernel event input and libinput core processing.
- Risks: Uses placeholder plugin names; may be illustrative rather than a strict API/ABI guarantee.
- Study notes: Emphasis is pipeline order and boundary to compositor, not plugin language/runtime specifics.

## `sources/input/libinput/doc/user/dot/seats-sketch-libinput.gv`
- Purpose: Seat/device mapping sketch from libinput-context perspective.
- Important symbols/configuration: `rankdir="BT"` (bottom-to-top), contexts `ctx1/ctx2`, seat labels combining physical/logical mapping, device nodes.
- Dependencies: libinput seat concepts; Doxygen cross-reference URLs on context nodes.
- Integration role: Shows one context spanning multiple logical seats on one physical seat, and another context on different physical seat.
- Risks: No kernel/event layer shown; simplified mapping can hide dynamic hotplug/reassignment behavior.
- Study notes: Use with `seats-sketch.gv` for full chain from kernel events to devices.

## `sources/input/libinput/doc/user/dot/seats-sketch.gv`
- Purpose: Full conceptual model from kernel events to physical seats, libinput contexts, logical seats, and devices.
- Important symbols/configuration: `rankdir="BT"`, Doxygen `URL="\ref ..."` links on events/seats/contexts, explicit nodes for `phys seat*` and `logical seat *`.
- Dependencies: libinput docs entities (`libinput_event`, seat getter APIs, context object).
- Integration role: Core documentation artifact for explaining physical vs logical seat layering and context scoping.
- Risks: Static snapshot; does not encode policy rules, event ordering, or runtime mutability.
- Study notes: Primary learning path is chain decomposition: `kernel -> event -> physical seat -> context -> logical seat -> device`.

