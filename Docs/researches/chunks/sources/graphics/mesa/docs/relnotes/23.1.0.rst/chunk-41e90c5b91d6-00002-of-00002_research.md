### `sources/graphics/mesa/docs/relnotes/23.1.0.rst` (chunk `00002/00002`)
**Purpose**
This chunk is a release-notes segment for Mesa 23.1.0, primarily enumerating landed changes by subsystem and contributor. It functions as a high-level changelog for feature enablement, refactors, API removals, build/CI updates, and bug fixes.

**Important symbols / configuration surfaced**
- AMD pipeline/compiler path: `aco`, `ac/nir/ngg`, `radv`, `radv/amdgpu`, `ac/llvm`.
- Mesh/task evolution:
  - GFX11 mesh shading enablement in `radv`.
  - Removal of `NV_mesh_shader` entrypoints/support.
  - Packet/IO terms: `PRIM_ATTR`, `NUM_INTERP`, per-prim params, attribute ring usage.
- Command submission path:
  - CS chain/unchain extraction and fallback submit rework in `radv/amdgpu`.
  - Limits/control: maximum submitted IBs, queue/IP constraints, split submissions.
  - Debug/config mention: `RADV_DEBUG=noibs`, added `shadowregs` debug variable.
- Vulkan feature/config surface in Venus/HasVK/Zink:
  - Venus protocol and async roundtrip/ring monitoring requirements.
  - Added support notes for `VK_EXT_load_store_op_none`, `VK_EXT_rasterization_order_attachment_access`.
  - HasVK float-control and layout/clear behavior adjustments.
- Build/CI toggles:
  - Android `libbacktrace` optional again, NDK 25b + ABI 33 CI path.
  - Multiple CI xfail cleanup entries.

**Dependencies and coupling indicated by the notes**
- Tight coupling across AMD layers: NIR lowering, ACO codegen, RADV shader IO, and AMDGPU winsys submit logic.
- Venus changes depend on virtio/renderer protocol synchronization and ring status semantics.
- Zink work depends on NIR passthrough GS generation and SPIR-V translation behavior.
- Loader/EGL/GLX PRIME path changes affect fd lifecycle across display/render GPU handling.

**Integration role in repo**
This section documents cross-cutting integration work rather than isolated fixes:
- Major AMD modernization (mesh/task path cleanup + winsys submit restructuring).
- Vulkan frontends/backends (RADV, Venus, HasVK, Zink) aligning behavior/features.
- Platform/build hygiene (Android, Haiku, CI expectations).

**Risk areas to watch**
- Behavioral regressions around mesh/task shader IO after `NV_mesh_shader` removal and GFX11 enablement changes.
- Submission stability/perf risks from CS chaining fallback rewrite and IB splitting logic.
- Feature-compat risk from Venus requiring experimental/protocol features.
- PRIME/display fd lifetime changes can introduce subtle resource leaks or invalid-fd usage if incomplete.

**Study notes**
- Treat this chunk as “release delta index”; use symbol grep to drill down:
  - `radv_amdgpu_cs_submit`, `chain`, `fallback submit`, `continue preamble`, `postamble`.
  - `reusable_nondeferred_variable`, mesh attribute ring handling in `ac/nir/ngg`.
  - `RADV_DEBUG` parsing for `noibs` and `shadowregs`.
  - Venus ring/async roundtrip paths and protocol enum updates.
- Since this is chunk `2/2`, global release context (intro/highlights/known issues) is likely in earlier bytes of the same file.
