# Research: sources/graphics/mesa/docs/gallium/buffermapping.rst

Source group: `group-020595-91599eded532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/docs/gallium/buffermapping.rst`
- **Purpose:** Driver-facing guidance for handling CPU writes to GL/Gallium buffers without unnecessary GPU stalls, using real game trace patterns.
- **Important symbols/configuration:** `glBufferData`, `glBufferSubData`, `glMapBufferRange`, `glFlushMappedBufferRange`, `glUnmapBuffer`, `GL_MAP_*` flags, `transfer_flush_region`, `pipe_caps.invalidate_buffer`, `pipe_transfer_map`, `invalidate_resource`, `util_debug_callback`.
- **Dependencies:** Relies on Gallium transfer semantics and state-tracker behavior (`mesa/st`), plus sync primitives (`GL_ARB_sync`) and API mapping rules.
- **Integration role:** Acts as behavioral contract between GL frontend patterns and Gallium driver implementations (blitting vs non-blitting upload paths).
- **Risks:** Incorrect valid-range tracking or mishandled invalidate/reallocate paths causes hidden sync stalls, over-blits, or incorrect hazard handling; relying on binding targets for placement heuristics is explicitly warned against.
- **Study notes:** Core conclusions are operational: reallocate on `glBufferData(NULL)` when busy, honor explicit flush regions, track “valid from 0” ranges, and diagnose stalls via debug callbacks.

## FILE: `sources/graphics/mesa/docs/gallium/context.rst`
- **Purpose:** Primary reference for `pipe_context` responsibilities: state objects, resource binding, drawing, queries, synchronization, transfers, compute, and reset handling.
- **Important symbols/configuration:** CSO triplets (`create/bind/destroy_*`), `set_*` non-CSO state, `draw_vbo`, `render_condition`, `flush` flags (`PIPE_FLUSH_*`), transfer APIs (`transfer_map/unmap/flush_region`), barriers (`texture_barrier`, `memory_barrier`), `PIPE_MAP_*`, bindless handle APIs, `resource_commit`.
- **Dependencies:** Tightly coupled to `screen.rst` capabilities (`pipe_caps`, shader/compute caps), resource model, shader semantics, and frontend API semantics (GL/Vulkan/OpenCL behavior notes).
- **Integration role:** Defines the runtime contract each Gallium driver context must implement for state transitions and command submission semantics.
- **Risks:** High semantic density; misuse of map flags, render-condition modes, or cross-context transfer assumptions can introduce races, undefined behavior, or missing visibility.
- **Study notes:** Treat as normative API surface; prioritize sections on uploads, transfer flags, flushing/fences, and conditional rendering for correctness-critical driver work.

## FILE: `sources/graphics/mesa/docs/gallium/cso.rst`
- **Purpose:** Short entry point defining CSO (Constant State Objects) concept and delegation to per-state docs.
- **Important symbols/configuration:** CSO lifecycle pattern: create once, bind many times via opaque context-specific handles.
- **Dependencies:** `.. toctree:: cso/*` indicates detailed definitions live in subordinate pages.
- **Integration role:** Conceptual bridge between high-level context state APIs and concrete state object docs.
- **Risks:** Minimal local detail; readers may assume completeness and miss required specifics in `cso/*`.
- **Study notes:** Use as a map, not a spec; immediately follow linked CSO pages for real implementation details.

## FILE: `sources/graphics/mesa/docs/gallium/debugging.rst`
- **Purpose:** Pointer doc for Gallium debugging utilities and debug environment variables.
- **Important symbols/configuration:** Environment-variable driven debugging; directs to `../envvars`.
- **Dependencies:** Depends on central envvar documentation and driver-specific debug flags.
- **Integration role:** Lightweight discoverability node in docs tree.
- **Risks:** Sparse by design; insufficient alone for troubleshooting workflow.
- **Study notes:** Pair with `envvars` and driver docs when diagnosing stalls/state bugs.

## FILE: `sources/graphics/mesa/docs/gallium/format.rst`
- **Purpose:** Defines Gallium format naming conventions, channel interpretation, suffix semantics, and special cases.
- **Important symbols/configuration:** Naming schemas (`XnYnZnWn`, alias forms), suffixes (`SINT`, `UNORM`, `SRGB`, etc.), packed/float exceptions (`R9G9B9E5_FLOAT`, `R11G11B10_FLOAT`), index-buffer query formats (`R8/R16/R32_UINT` with `PIPE_BIND_INDEX_BUFFER`).
- **Dependencies:** Cross-ecosystem alignment with DXGI and FOURCC references.
- **Integration role:** Common vocabulary for screen format support checks, resource/sampler/surface creation, and shader IO interpretation.
- **Risks:** Endianness and channel-order misunderstandings can cause format-cast bugs; compressed/subsampled naming is easy to misread.
- **Study notes:** Keep this as canonical naming reference before interpreting `is_format_supported` behavior.

## FILE: `sources/graphics/mesa/docs/gallium/glossary.rst`
- **Purpose:** Defines baseline Gallium terminology.
- **Important symbols/configuration:** Terms include `MSAA`, `TCL`, `NPOT`, `LOD`, `layer`, `GLSL`.
- **Dependencies:** Referenced indirectly across other docs via term links.
- **Integration role:** Reduces ambiguity in API docs/spec prose.
- **Risks:** Limited scope; missing terms still require context from main docs.
- **Study notes:** Useful quick refresher for texture/LOD/layer semantics before deeper sections.

## FILE: `sources/graphics/mesa/docs/gallium/index.rst`
- **Purpose:** Top-level Gallium docs index and navigation entry.
- **Important symbols/configuration:** `toctree` ordering (`intro`, `debugging`, `tgsi`, `screen`, `resources`, `format`, `context`, `cso`, `buffermapping`, `glossary`).
- **Dependencies:** Sphinx build structure and referenced pages.
- **Integration role:** Defines documentation traversal and discoverability.
- **Risks:** None technical; ordering can bias reader understanding flow.
- **Study notes:** Good checklist to ensure research coverage across core Gallium concepts.

## FILE: `sources/graphics/mesa/docs/gallium/intro.rst`
- **Purpose:** Brief high-level definition of Gallium as a device-agnostic driver API.
- **Important symbols/configuration:** Conceptual emphasis on object model encapsulating hardware services.
- **Dependencies:** Serves as conceptual prerequisite for `screen/context/resources`.
- **Integration role:** Onboarding context for readers new to Gallium abstractions.
- **Risks:** Very short; not enough for architecture decisions without adjacent docs.
- **Study notes:** Treat as orientation only.

## FILE: `sources/graphics/mesa/docs/gallium/pipeline.txt`
- **Purpose:** ASCII pipeline sketch of vertex-to-fragment flow, including optional software draw helpers.
- **Important symbols/configuration:** Stage chain (VS → GS → clipper/cull/etc. → rasterization → FS), system values, semantic payload changes, note about instance ID omission.
- **Dependencies:** Corresponds conceptually to rasterizer/state/shader semantics in `context.rst` and `tgsi.rst`.
- **Integration role:** Mental model for where state/semantics are consumed or transformed.
- **Risks:** Marked as informal (`XXX`), not Sphinx-formatted, potentially stale vs formal API docs.
- **Study notes:** Use for intuition and debugging pipeline placement issues; verify behavior in formal docs/code.

## FILE: `sources/graphics/mesa/docs/gallium/resources.rst`
- **Purpose:** Introduces resource model (buffers/textures), targets, bindings, and transfer concepts across GL/D3D11/OpenCL mappings.
- **Important symbols/configuration:** `PIPE_BUFFER`, texture targets (`1D/2D/3D/CUBE/RECT/ARRAY`), bind flag implications, target-specific constraints (NPOT, coords, array sizing), surface/sampler-view concepts.
- **Dependencies:** Relies on `pipe_caps` for feature gating; links to API-specific extension/version equivalences.
- **Integration role:** Defines creation-time constraints and usage intent that drive memory layout and compatibility.
- **Risks:** Many `TODO` placeholders and partial spec depth; some limits/caps are noted as unspecified.
- **Study notes:** Use with `screen.rst` to resolve capability-driven legality and with `context.rst` for runtime access semantics.

## FILE: `sources/graphics/mesa/docs/gallium/screen.rst`
- **Purpose:** Reference for `pipe_screen`: capabilities, resource creation, device queries, and thread-safety requirements.
- **Important symbols/configuration:** Large `pipe_caps` catalog, `pipe_shader_caps`, `pipe_compute_caps`, `PIPE_BIND_*`, `PIPE_USAGE_*`, methods like `is_format_supported`, `resource_create`, DMA-BUF modifier queries, timestamp/query APIs.
- **Dependencies:** Core dependency for all higher-level context behavior; consumed by state trackers for feature exposure and fallback decisions.
- **Integration role:** Capability and limits authority used to validate and shape all Gallium frontend/driver interactions.
- **Risks:** Extremely broad and mutable cap surface; misreporting caps leads to API conformance bugs or performance cliffs.
- **Study notes:** Prioritize caps directly tied to current work (buffer invalidation, mapping, shader/resource limits) instead of scanning entire list each time.

## FILE: `sources/graphics/mesa/docs/gallium/tgsi.rst`
- **Purpose:** Comprehensive TGSI language spec: opcode semantics, types/modifiers, declarations/semantics, properties, and resource/synchronization operations.
- **Important symbols/configuration:** Core/compute/integer/double/64-bit/resource/atomic/inter-lane opcode families; declaration tokens (`DCL`, semantics, interpolation, resources); shader properties (`FS_COORD_*`, `LEGACY_MATH_RULES`, tessellation/GS props, etc.); capability dependencies (`pipe_caps`, `pipe_shader_caps`).
- **Dependencies:** Interacts with screen capabilities, context state, resource formats/views, and frontend lowering paths.
- **Integration role:** Historical/compat IR contract and semantic reference across Gallium drivers and frontends.
- **Risks:** Size/complexity, mixed legacy and evolving behavior, undefined-behavior zones, and noted unimplemented paths increase interpretation risk.
- **Study notes:** For targeted work, focus on opcode subsets and semantic/property sections relevant to the active shader stage or feature; avoid full-file memorization.

