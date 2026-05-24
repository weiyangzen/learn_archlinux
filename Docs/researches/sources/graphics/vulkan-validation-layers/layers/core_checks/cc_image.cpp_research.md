# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_image.cpp

Source group: `group-022014-a850dc40db82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_image.cpp`

- **Purpose:** Central image/image-view validation module in `CoreChecks`. It enforces Vulkan spec VUIDs for `vkCreateImage`, `vkCreateImageView`, clear commands, subresource/layout queries, host image layout transitions, and related destroy/record paths.
- **Important symbols/configuration:**  
  - `PreCallValidateCreateImage`, `ValidateImageFormatFeatures`, `ValidateImageVideo`, `ValidateImageSwapchain`, `ValidateImageExternalMemory`, `PostCallRecordCreateImage`.  
  - `ValidateImageViewCreateInfo`, `ValidateImageViewFormatFeatures`, `ValidateImageViewSlicedCreateInfo`, `ValidateImageViewSampleWeightQCOM`.  
  - Clear/layout paths: `PreCallValidateCmdClearColorImage`, `PreCallValidateCmdClearDepthStencilImage`, `PreCallValidateCmdClearAttachments`, `ValidateImageSubresourceRange`, `ValidateGetImageSubresourceLayout`, `PreCallValidateTransitionImageLayout`, `PostCallRecordTransitionImageLayout`.  
  - Feature/extension gates drive most branches: `enabled_features.*`, `extensions.*`, physical-device limits/caps (`phys_dev_props`, `phys_dev_ext_props`), format helpers (`vkuFormat*`), `pNext` chain extraction and struct lookup.
- **Dependencies:** Strong coupling to state tracker objects (`vvl::Image`, `ImageView`, `CommandBuffer`, `RenderPass`, `Swapchain`, `SamplerYcbcrConversion`), dispatch helpers for physical-device/image format queries, generated VUID/flags helpers, and utility modules for format math and subresource normalization.
- **Integration role:** This file is the image-specific policy layer between raw Vulkan API calls and tracked device state. It validates parameter legality, feature enablement, cross-object compatibility, and usage/layout correctness before execution, then updates tracked layout/state after successful calls.
- **Risks/maintenance hotspots:**  
  - Extension combinatorics are very high (video, DRM modifier, AHB, maintenance9, portability subset, fragment density/shading rate, descriptor capture replay), increasing regression risk.  
  - Multiple code paths query format properties dynamically; subtle mismatches between queried caps and cached state can cause false positives/negatives.  
  - `pNext`-chain-heavy logic is fragile to spec churn and new structs.  
  - Behavior differences around 3D+`2D_ARRAY_COMPATIBLE` (maintenance9) and host layout transitions are easy to mis-handle.
- **Study notes:**  
  - Read by API entry point group: image creation, image view creation, clear commands, layout/subresource queries, host transitions.  
  - Track recurring validation pattern: derive effective flags/usage -> normalize ranges -> feature/extension gate -> format/usage compatibility -> object-state/protection checks -> VUID logging.  
  - For debugging, follow VUID string in each branch; this file is highly VUID-driven and maps closely to spec clauses.

