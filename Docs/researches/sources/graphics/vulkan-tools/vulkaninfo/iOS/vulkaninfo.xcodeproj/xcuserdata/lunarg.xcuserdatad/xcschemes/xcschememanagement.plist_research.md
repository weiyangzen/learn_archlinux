# Research: sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/xcuserdata/lunarg.xcuserdatad/xcschemes/xcschememanagement.plist

Source group: `group-021985-d00c481a2eea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/xcuserdata/lunarg.xcuserdatad/xcschemes/xcschememanagement.plist`

**Purpose**
- Xcode user-level scheme management plist for the `lunarg` user data directory.
- Stores per-user scheme UI metadata (not build logic).

**Important Symbols / Configuration**
- Root key: `SchemeUserState`
- Entry: `vulkaninfo.xcscheme_^#shared#^_`
  - Marks the `vulkaninfo.xcscheme` shared scheme in Xcode’s user state map.
- `orderHint = 0`
  - Controls display/sorting hint for scheme ordering in Xcode UI.

**Dependencies**
- Apple Property List format (`plist` v1.0).
- Consumed by Xcode scheme management subsystem.
- Tied to sibling scheme file naming (`vulkaninfo.xcscheme`) and project structure under `vulkaninfo.xcodeproj`.

**Integration Role**
- Developer-environment metadata only.
- Helps Xcode present/select schemes consistently for this user profile.
- Does not directly affect runtime behavior or compiled Vulkan tooling output.

**Risks / Maintenance Concerns**
- `xcuserdata` is user-specific and commonly noisy in VCS; can cause unnecessary diffs/conflicts.
- Machine/user portability is low; values may differ across developers.
- Deleting/regenerating usually safe, but may reset local scheme ordering preferences.

**Study Notes**
- Treat as IDE state, not source-of-truth build config.
- For reproducible team setup, prioritize shared scheme files over `xcuserdata` metadata.
- In audits, classify this as low-impact configuration artifact.

