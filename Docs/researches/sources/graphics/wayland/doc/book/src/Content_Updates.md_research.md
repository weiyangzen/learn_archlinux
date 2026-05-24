# Research: sources/graphics/wayland/doc/book/src/Content_Updates.md

Source group: `group-022247-b385163b8838`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland/doc/book/src/Architecture.md`

- **Purpose**: Explains why Wayland collapses X server + compositor responsibilities into the compositor, then details rendering/buffer exchange/display programming paths.
- **Important symbols/configuration**:
  - Concepts: scenegraph-based input targeting, damage reporting, direct rendering, pageflip.
  - Protocols/extensions: `linux-dmabuf-v1`, `linux-drm-syncobj-v1`.
  - APIs/extensions: `VK_EXT_external_memory_dma_buf`, `VK_EXT_image_drm_format_modifier`, `EGL_EXT_image_dma_buf_import(_modifiers)`.
  - System interfaces: DRM/KMS ioctls, `logind` `TakeDevice`, `udev`.
- **Dependencies**: Linux kernel input + DRM stacks (`evdev`, KMS), GPU stacks (Vulkan/EGL/GBM), dmabuf ecosystem, compositor support for explicit or implicit sync.
- **Integration role**: Serves as the architecture bridge between conceptual Wayland flow and concrete Linux graphics plumbing used by compositor/client implementations.
- **Risks**:
  - Sync mistakes (implicit/explicit fences) can cause tearing/flicker/stalls.
  - Buffer lifecycle/ownership bugs across client-compositor boundary.
  - Privilege/device-access assumptions (`TakeDevice`) vary by system setup.
- **Study notes**: Treat this as the high-level map before reading protocol chapters; the synchronization and dmabuf sections are key for modern GPU correctness.

---

## FILE: `sources/graphics/wayland/doc/book/src/Color.md`

- **Purpose**: Introduces Wayland color-management model focused on display-referred content and compositor-managed color handling.
- **Important symbols/configuration**:
  - Protocols: staging `color-management` and `color-representation`.
  - Core object: **image description** (parametric or ICC-based) associated with `wl_surface`.
  - Concepts: CIE 1931 observer, primaries/white point/transfer function/dynamic range, YCbCr conversion metadata, premultiplication.
- **Dependencies**: Compositor support for staging protocols; monitor capability awareness; client metadata tagging discipline.
- **Integration role**: Defines metadata contract so compositor can map mixed client content across heterogeneous outputs (SDR/HDR/WCG), including power-efficient video paths.
- **Risks**:
  - Optional protocol flavor support (parametric vs ICC) may cause capability fragmentation.
  - Incorrect or missing client tagging leads to visibly wrong output.
  - Multi-output spanning remains physically constrained despite metadata correctness.
- **Study notes**: Distinguish colorimetry (`color-management`) from pixel representation (`color-representation`); they are complementary but independently deployable.

---

## FILE: `sources/graphics/wayland/doc/book/src/Compositors.md`

- **Purpose**: Classifies compositor roles: system, session, and embedding compositors.
- **Important symbols/configuration**:
  - Libraries/components named: `libwayland-server`, `libudev`, EGL, KMS, `evdev`, Cairo.
  - Modes: nested session compositors, root-less X server usage for X apps.
- **Dependencies**: Linux graphics/input stack for system compositor; asynchronous Wayland semantics for practical nesting.
- **Integration role**: Frames deployment topology choices (boot/session/multiseat/embedding), clarifying where compositor responsibilities live.
- **Risks**:
  - Embedding/foreign-window workflows depend on out-of-band buffer sharing conventions.
  - Nested setups can become complex around input forwarding and lifecycle ownership.
- **Study notes**: Useful as architecture taxonomy; not a protocol spec. Pair with Xwayland chapter for legacy app strategy.

---

## FILE: `sources/graphics/wayland/doc/book/src/Content_Updates.md`

- **Purpose**: Specifies `wl_surface.commit` semantics via Content Update (CU) queues and dependency DAGs, especially with synchronized subsurfaces and constraints.
- **Important symbols/configuration**:
  - CU types: `SCU` (synchronized) vs `DCU` (desynchronized).
  - Rules: per-surface queues, dependency edges, candidate DAG selection, atomic DAG apply.
  - Transition rule: sync→desync conversion behavior for unreachable SCUs.
- **Dependencies**: Core `wl_surface`/`wl_subsurface` semantics; compositor implementation strategy (queue model vs legacy merge model when constraints absent).
- **Integration role**: This is behavioral ground truth for frame/state atomicity across subsurface trees, impacting correctness of complex UIs.
- **Risks**:
  - Easy to mis-implement dependency and candidate logic, causing visual glitches or state reordering.
  - Constraint handling introduces deadlock/starvation-like states if not modeled carefully.
- **Study notes**: The examples encode edge cases; converting them into tests is the most direct way to validate compositor behavior.

---

## FILE: `sources/graphics/wayland/doc/book/src/Foreword.md`

- **Purpose**: Preface/scope and navigation entrypoint for the book; points readers to authoritative protocol docs.
- **Important symbols/configuration**:
  - Canonical references: `wayland.xml`, `wayland-protocols`, `wayland.app`.
  - Tooling note: authored in Markdown, built via `mdBook` with listed extensions.
- **Dependencies**: External protocol repositories and mdBook rendering support.
- **Integration role**: Establishes documentation boundaries (architecture/model focus, not app-dev tutorial) and legal/license context.
- **Risks**:
  - Date/copyright context is old; readers must rely on linked upstream protocol specs for current details.
- **Study notes**: Treat this as orientation metadata; technical semantics live in later chapters and linked protocol XMLs.

---

## FILE: `sources/graphics/wayland/doc/book/src/Introduction.md`

- **Purpose**: Motivates Wayland by describing X architecture complexity and the shift of responsibilities to kernel/libs and compositor.
- **Important symbols/configuration**:
  - Historical components: DRI2, Cairo, GTK+/Qt evolution, kernel display/memory management.
  - Architectural claim: compositor as display server reduces context switches and split ownership.
- **Dependencies**: Assumes Linux graphics stack modularization already exists (KMS/DRM, client rendering libs).
- **Integration role**: Conceptual rationale for the whole book; explains “why Wayland” before protocol mechanics.
- **Risks**:
  - Some comparisons are framing-level and may omit trade-offs for specific workloads/platforms.
- **Study notes**: Read together with `Architecture.md` for concrete event/render path differences.

---

## FILE: `sources/graphics/wayland/doc/book/src/Message_XML.md`

- **Purpose**: Formal grammar/reference for Wayland protocol XML language used by code generators and protocol authors.
- **Important symbols/configuration**:
  - Element model: `protocol`, `interface`, `request`, `event`, `arg`, `enum`, `entry`, `description`, `copyright`.
  - Versioning attrs: `since`, `deprecated-since`, `frozen`.
  - Semantics flags: request/event `type="destructor"`, arg `allow-null`, `interface`, `enum`.
  - Constraints: opcode append-only compatibility, argument count/order/type rules.
- **Dependencies**: `wayland.xml`/extension XMLs, language binding/codegen tools, runtime libwayland behavior.
- **Integration role**: This is the schema-level contract linking protocol design to generated APIs and wire compatibility.
- **Risks**:
  - Backward-compatibility footguns: reordering messages, cross-protocol interface deps, destructor-event races.
  - Mismatch between XML metadata and prose semantics can create binding/runtime bugs.
- **Study notes**: Essential for anyone authoring extensions; pair with `Protocol.md` (wire/runtime semantics).

---

## FILE: `sources/graphics/wayland/doc/book/src/Protocol.md`

- **Purpose**: Defines core operational model: async object protocol, wire format, versioning, object IDs, and subsystem behaviors (input/output/data transfer).
- **Important symbols/configuration**:
  - Env vars: `WAYLAND_DISPLAY`, `WAYLAND_SOCKET`.
  - Wire details: 32-bit words, 8-byte min header, opcode/size packing, ancillary FD transport.
  - ID ranges: client `[1, 0xfeffffff]`, server `[0xff000000, 0xffffffff]`, dense allocation requirement.
  - Versioning rules: parent-child interface tree, global bind versions, `wl_display` exception.
  - Core globals/interfaces referenced: `wl_compositor`, `wl_surface`, `wl_seat`, `wl_output`, data device family.
- **Dependencies**: UNIX domain sockets, libwayland/client-server runtime behavior, protocol XML definitions.
- **Integration role**: Foundation chapter for implementation correctness across transport, dispatch, object lifecycle, and feature negotiation.
- **Risks**:
  - FD/data stream ordering assumptions are subtle; incorrect buffering causes hard-to-debug failures.
  - Version negotiation/object ancestry mistakes lead to invalid_method or semantic drift.
  - Some sections are incomplete/high-level (security/auth placeholders).
- **Study notes**: Highest priority for implementers; translate key invariants (ID allocation, version gates, queueing) into assertions/tests.

---

## FILE: `sources/graphics/wayland/doc/book/src/SUMMARY.md`

- **Purpose**: mdBook table of contents for this source set.
- **Important symbols/configuration**: Ordered chapter links define reader flow and build navigation.
- **Dependencies**: mdBook link resolution and file naming consistency.
- **Integration role**: Structural index tying all chapter markdown files into one book artifact.
- **Risks**:
  - Broken/renamed paths will break navigation/build.
  - Chapter ordering influences comprehension (conceptual dependency chain).
- **Study notes**: Use as manifest baseline for completeness checks in doc maintenance/research runs.

---

## FILE: `sources/graphics/wayland/doc/book/src/Xwayland.md`

- **Purpose**: Explains how to support X11 apps under Wayland via Xwayland, with focus on rootless integration.
- **Important symbols/configuration**:
  - Roles: Wayland compositor, Xwayland, internal XWM (X window manager), WWM bridge.
  - Modes: rootful vs rootless; chapter focuses rootless.
  - Interop mechanism: X11 `ClientMessage` atom `WL_SURFACE_ID` carries Wayland `wl_surface` object ID.
  - Rendering note: optional acceleration via GLAMOR.
- **Dependencies**: Xwayland from Xorg codebase, compositor-managed XWM, dual async channels (Wayland + X11).
- **Integration role**: Legacy compatibility architecture; keeps X11 apps usable while preserving native Wayland desktop control.
- **Risks**:
  - Circular dependency and dual-protocol async coordination can deadlock if XWM uses blocking X11 calls.
  - Single Xwayland instance preserves app interop but weakens X11-client isolation.
  - Event ordering races for `wl_surface` creation vs `WL_SURFACE_ID` delivery require robust matching logic.
- **Study notes**: Practical implementation emphasis is on fully asynchronous XWM design and deterministic window-surface association handling.

