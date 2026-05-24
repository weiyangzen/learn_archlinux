## `sources/desktop/qtbase/src/gui/vulkan/vk.xml` (chunk `ac605a14e146-00007-of-00011`)

- **Purpose:** This chunk is Vulkan registry schema data, not runtime code. It defines API surface metadata used for header/loader/codegen: command signatures, result codes, queue/render-pass constraints, core-version feature promotion, and extension catalog entries.
- **What starts/ends here:** It transitions from late `<commands>` entries into major `<feature>` blocks (`VK_VERSION_1_0` through `VK_VERSION_1_4`, `VKSC_VERSION_1_0`) and then into early `<extensions>` entries (KHR/EXT/AMD/NV/etc., roughly extension numbers 1–61).

- **Important symbols/configuration patterns:**
- `<command ...>` attributes encode behavior contracts: `successcodes`, `errorcodes`, `queues`, `renderpass`, `cmdbufferlevel`, `tasks`, `externsync`, `optional`, `len`.
- Alias bridging is explicit (`name="...KHR" alias="..."`) to map extension names to core commands/types.
- Core version blocks use `<feature ... depends="...">` and many `<require>` groups to promote extension APIs into core versions.
- Promotion metadata is explicit in comments/attributes (`promoted from ...`, `promotedto=...`, `deprecatedby=...`, `obsoletedby=...`).
- Vulkan SC divergence is encoded with `<remove>` blocks in `VKSC_VERSION_1_0`, stripping unsupported Vulkan features/commands/types.
- Extension entries include governance metadata: `number`, `type` (instance/device), `depends`, `platform`, `supported`, `ratified`, `nofeatures`.

- **Notable API families in this chunk:**
- Vendor/platform-specific command definitions: Fuchsia buffer collections, NV CUDA/optical flow/latency, EXT micromap/shader object/map-memory2, VALVE host descriptor mapping, QCOM tile properties, QNX screen buffer, AMDX execution graph, dynamic rendering local-read commands.
- Core promotion coverage in 1.1–1.4 includes synchronization2, dynamic rendering, descriptor indexing, timeline semaphore, buffer device address, maintenance feature waves, and Roadmap 2024 promotions.
- Extension catalog begins with foundational WSI and early ecosystem extensions (`VK_KHR_surface`, `VK_KHR_swapchain`, platform surfaces, debug report/marker, video queue/decode, device group, etc.).

- **Dependencies and integration role:**
- Dependency chains are declarative and strict (`depends="VK_VERSION_1_2"`, `depends="VK_KHR_surface"`, compound dependency expressions).
- This data is a central compatibility map: it tells generators/consumers which symbols exist under which API version/extension/platform and how aliases map between extension/core naming.
- It also encodes feature-structure linkage via `<feature name="..." struct="...">`, connecting capability bits to query structs.

- **Risks / maintenance hazards:**
- High schema complexity: incorrect alias/promoted/remove handling can generate broken headers or wrong capability gating.
- Cross-API variance (`vulkan` vs `vulkansc`) is easy to mishandle; SC removals are extensive and safety-critical.
- Many platform/vendor branches increase chance of accidental symbol collisions or unsupported symbol exposure.
- Command metadata (`externsync`, `len`, `optional`) is critical for validation/generator correctness; mistakes can propagate to bindings and tooling.

- **Study notes:**
- Read this file as a **declarative source of truth** for Vulkan symbol lifecycle, not as implementation logic.
- Track three axes while studying: core version promotion, extension provenance, and API variant/platform gating.
- For downstream debugging, first inspect alias + depends + remove interactions; most incompatibility issues originate there.
