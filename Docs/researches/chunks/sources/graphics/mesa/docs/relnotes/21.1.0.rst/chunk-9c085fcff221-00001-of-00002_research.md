### Chunk Notes: `sources/graphics/mesa/docs/relnotes/21.1.0.rst` (partial view, bytes 0-262144)

**Purpose**
- Human-facing release notes for Mesa 21.1.0 (dated 2021-05-05), covering release status, API level claims, checksum, new features, bug fixes, and a very large per-author change log.
- Acts as historical/release documentation, not runtime code.

**Important symbols / configuration details**
- API/version reporting caveats are explicit:
  - OpenGL 4.6 support depends on driver and context type.
  - Vulkan 1.2 support depends on per-driver `apiVersion`.
  - OpenGL 4.6 is only exposed when requested at context creation.
- Integrity field: SHA256 for `mesa-21.1.0.tar.xz`.
- Feature flags/extensions called out include examples like:
  - `VK_KHR_workgroup_memory_explicit_layout`
  - `VK_KHR_zero_initialize_workgroup_memory`
  - `VK_KHR_copy_commands2`
  - `GL_EXT_depth_bounds_test`
  - `GL_ARB_post_depth_coverage`
- The bug list and commit titles also reference many operational knobs/env flags (for example `LIBGL_ALWAYS_SOFTWARE`, `INTEL_DEBUG`, `RADV_DEBUG`), useful for triage context.

**Dependencies and ecosystem touchpoints**
- Cross-cuts many Mesa components and drivers: RADV, ANV, lavapipe, zink, panfrost, freedreno, iris, i965, turnip, radeonsi, nouveau, etc.
- Touches both API layers (OpenGL/Vulkan/OpenCL/video frontends) and build/CI/tooling (Meson, Windows/macOS/Linux paths, CI runners, trace tooling).
- Relies on Khronos extension/version nomenclature and DRM/kernel capability boundaries referenced in changes.

**Integration role in repository**
- Canonical release artifact under docs/relnotes: summarizes what shipped in the 21.1.0 cycle.
- Likely consumed by docs/release workflows and downstream packagers/users for compatibility and regression tracking.
- Serves as a map from user-visible issues/features to underlying driver/compiler subsystems.

**Risks / caveats**
- This is a development release; file itself warns stability-sensitive users to prefer older/stable point releases.
- Extremely long bug/change lists can hide priority; duplicates and near-duplicates appear in the text.
- Chunk is partial: ends mid-entry (`aco: fix opqu...`), so contributor/change inventory is incomplete in this view.

**Study notes**
- Read this file as three layers:
  1. Contract-level claims (API versions + caveats).
  2. User-facing deltas (new features + bug fixes).
  3. Engineering provenance (per-author change log).
- For architecture research, use this as an index into subsystems: extension names and bug titles quickly identify hot paths (descriptor handling, memory/layout/compression, CI infra, shader compiler backends).

