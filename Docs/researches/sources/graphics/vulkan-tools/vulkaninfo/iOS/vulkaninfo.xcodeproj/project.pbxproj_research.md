# Research: sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/project.pbxproj

Source group: `group-021980-68d0699da513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/project.pbxproj`

### Purpose
Xcode project definition for the iOS/macCatalyst `vulkaninfo` app target. It wires shared Vulkan CLI code (`../vulkaninfo.cpp`) into an Apple app wrapper with UIKit app lifecycle files, resources, frameworks, and target-level build settings.

### Important Symbols / Configuration
- **Primary target**: `PBXNativeTarget "vulkaninfo"` producing `vulkaninfo.app`.
- **Source composition**:
  - Shared core: `vulkaninfo.cpp` (from parent directory).
  - iOS glue/UI: `main.mm`, `AppDelegate.m`, `SceneDelegate.m`, `ViewController.m`, `metal_iosview.m`.
- **Key preprocessor defines**:
  - `VK_USE_PLATFORM_IOS_MVK`
  - `VK_ENABLE_BETA_EXTENSIONS`
- **Header search paths**:
  - `../../build/Vulkan-Headers/include`
  - `../generated`
  - `..`
  - `vulkaninfo`
- **Platform/build flags**:
  - `IPHONEOS_DEPLOYMENT_TARGET = 14.1`
  - `CLANG_CXX_LANGUAGE_STANDARD = gnu++14`
  - `SUPPORTS_MACCATALYST = YES`
  - `TARGETED_DEVICE_FAMILY = "1,2"` (iPhone+iPad)
- **Signing/identity**:
  - Automatic signing
  - `DEVELOPMENT_TEAM = 4777T3625D`
  - Entitlements file: `vulkaninfo/vulkaninfo.entitlements`
  - Bundle ID: `com.lunarg.vulkaninfo`

### Dependencies
- **Runtime/Link**:
  - `MoltenVK.xcframework` (local relative path under `../../../../VulkanSDK/...`)
  - `WebKit.framework` (SDK framework)
- **Resources**:
  - `Main.storyboard`, `LaunchScreen.storyboard`, `Assets.xcassets`
- **Tooling expectation**:
  - Vulkan headers generated/built at expected relative locations before Xcode build.

### Integration Role
Acts as the Apple-platform integration layer for Vulkan Tools’ `vulkaninfo`: reuses shared engine code while adding iOS/macCatalyst app packaging, UI entrypoints, signing, and framework linkage needed to run Vulkan via MoltenVK on Apple platforms.

### Risks
- **Path fragility**: hardcoded relative path to `MoltenVK.xcframework` and Vulkan headers can break in different checkout/build layouts.
- **Portability/signing**: fixed team ID and bundle ID can block external contributors until overridden.
- **Feature stability**: enabling `VK_ENABLE_BETA_EXTENSIONS` may expose non-final Vulkan extension behavior.
- **Aging toolchain baseline**: project compatibility (`Xcode 9.3`, created on Xcode 12.1) may need modernization in newer Xcode environments.

### Study Notes
- Inspect `main.mm` + `metal_iosview.*` next to understand how Vulkan output is bridged into iOS rendering surfaces.
- Confirm whether `WebKit.framework` is actually used; if not, it is removable technical debt.
- Track where `../generated` is produced to map full build pipeline dependencies for this target.

