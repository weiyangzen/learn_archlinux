# Research: sources/graphics/vulkan-headers/registry/profiles/VP_KHR_roadmap.json

Source group: `group-021893-356ad25dac92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/vulkan-headers/registry/profiles/VP_KHR_roadmap.json](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/registry/profiles/VP_KHR_roadmap.json)

**Purpose**
- Defines Khronos Vulkan Roadmap Profiles (`VP_KHR_roadmap_2022`, `2024`, `2026`) as machine-readable capability contracts for conformance/feature targeting across device generations.
- Encodes minimum required Vulkan features/properties/extensions by API era, plus limited optionals.

**Important symbols and configuration**
- Top-level schema: `profiles-0.8.2-328.json` (Khronos profile schema contract).
- Core capability blocks:
  - Baseline version requirements: `vulkan10requirements`, `vulkan11requirements`, `vulkan12requirements`, `vulkan13requirements`.
  - Roadmap deltas: `*_roadmap2022`, `*_roadmap2024`, `*_roadmap2026`.
- Profile composition:
  - `VP_KHR_roadmap_2022` directly lists Vulkan 1.0–1.3 requirement blocks and `vulkan10optionals_roadmap2022`.
  - `VP_KHR_roadmap_2024` and `VP_KHR_roadmap_2026` both inherit `VP_KHR_roadmap_2022` via `profiles`, then add newer capability blocks.
- API targets:
  - 2022: `1.3.204`, 2024: `1.3.276`, 2026: `1.4.328`.
- Notable 2026 additions:
  - New `VkPhysicalDeviceVulkan14Features` requirements.
  - Large extension set for robustness, maintenance, presentation, swapchain maintenance, cooperative matrix, etc.

**Dependencies**
- Depends on Vulkan registry naming/types (`VkPhysicalDevice*Features`, `VkPhysicalDevice*Properties`, `VK_KHR_*` extension identifiers).
- Depends on profile tooling that resolves:
  - profile inheritance (`profiles` field),
  - capability unions (`capabilities` arrays),
  - optional capability handling (`optionals`).

**Integration role**
- Acts as authoritative input for Vulkan profile validation/generation pipelines in `vulkan-headers` registry assets.
- Likely consumed by conformance checks, capability filtering, and build/runtime targeting logic in downstream Vulkan ecosystem tools.

**Risks / gotchas**
- Forward-looking 2026 blocks may outpace runtime/SDK support; consumers must handle unknown structs/extensions gracefully.
- Mixed core-vs-extension modeling across profile years (for similar functionality) can cause duplicate or divergent checks if tooling is naive.
- Very large numeric limits (e.g., many `500000` descriptor-related caps) are profile minima here but can be misinterpreted as practical tuning targets.
- Requires correct inheritance merge semantics; missing inherited 2022 requirements would under-validate 2024/2026 devices.

**Study notes**
- Read this file as layered contracts: baseline Vulkan version requirements + roadmap-era increments.
- Track `history` for semantic shifts; revisions 10–11 (January 2026) are key for Roadmap 2026 introduction and required-feature adjustments.
- For implementation work, map each capability block to concrete `vkGetPhysicalDeviceFeatures2` / properties / extension presence checks, preserving per-profile inheritance order.

