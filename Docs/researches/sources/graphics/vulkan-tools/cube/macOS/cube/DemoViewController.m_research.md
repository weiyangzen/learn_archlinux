# Research: sources/graphics/vulkan-tools/cube/macOS/cube/DemoViewController.m

Source group: `group-021964-637f24cea02c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-tools/cube/macOS/cube/AppDelegate.h`
- **Purpose**: Declares macOS app delegate type for the `vkcube` Cocoa app.
- **Important symbols/config**: `@interface AppDelegate : NSObject<NSApplicationDelegate>`.
- **Dependencies**: `Cocoa/Cocoa.h` (`NSApplicationDelegate` protocol).
- **Integration role**: Entry-point lifecycle hook carrier for app launch/termination behavior implemented in `.m`.
- **Risks**: Header is minimal; lifecycle correctness depends entirely on implementation.
- **Study notes**: Verify storyboard/App wiring sets this class as app delegate.

### `sources/graphics/vulkan-tools/cube/macOS/cube/AppDelegate.m`
- **Purpose**: Implements app lifecycle hooks; ensures cube demo shutdown on app termination.
- **Important symbols/config**:
  - `applicationDidFinishLaunching:` currently no-op.
  - `applicationWillTerminate:` iterates app windows, finds `DemoViewController`, calls `quit`.
  - `applicationShouldTerminateAfterLastWindowClosed:` returns `YES` (single-window app behavior).
- **Dependencies**: `DemoViewController` class contract (`-quit`), Cocoa app/window/view-controller APIs.
- **Integration role**: Bridges Cocoa termination flow to Vulkan demo cleanup path.
- **Risks**:
  - Cleanup only targets first matching window controller.
  - Assumes `contentViewController` is `DemoViewController` in at least one window.
- **Study notes**: Check whether cleanup can be invoked twice (delegate termination + controller dealloc path).

### `sources/graphics/vulkan-tools/cube/macOS/cube/CMakeLists.txt`
- **Purpose**: Build recipe for macOS bundle target `vkcube`.
- **Important symbols/config**:
  - `add_executable(vkcube MACOSX_BUNDLE)`.
  - Source list includes ObjC files + embedded shader includes (`cube.vert.inc`, `cube.frag.inc`).
  - Resource handling for icon/storyboard and optional `MoltenVK_icd.json`.
  - Non-Xcode storyboard compilation via `ibtool` post-build command.
  - Links `Vulkan::Loader` plus Cocoa/QuartzCore frameworks.
  - Bundle plist set via `MACOSX_BUNDLE_INFO_PLIST`.
  - Optional post-build copy of `libMoltenVK.dylib` into app bundle.
- **Dependencies**: CMake Apple bundle features, `IBTOOL`, Vulkan loader target, MoltenVK packaging layout, `APPLE_USE_SYSTEM_ICD`, `MOLTENVK_DIR`, `XCODE`.
- **Integration role**: Encodes platform packaging/runtime-discovery behavior (ICD JSON + dylib placement) needed for Vulkan-on-macOS execution.
- **Risks**:
  - Hardcoded MoltenVK dylib path may break with packaging/layout changes.
  - Build behavior diverges across `XCODE` vs non-`XCODE`.
  - Runtime ICD behavior depends on whether system ICD is used.
- **Study notes**: Validate produced `.app` contains expected `Resources/vulkan/icd.d` and `Frameworks/libMoltenVK.dylib` for non-system ICD builds.

### `sources/graphics/vulkan-tools/cube/macOS/cube/DemoViewController.h`
- **Purpose**: Declares main demo controller and custom view class for Metal-compatible layer backing.
- **Important symbols/config**:
  - `DemoViewController : NSViewController` with `-quit`.
  - `DemoView : NSView` custom subclass.
- **Dependencies**: `AppKit/AppKit.h`.
- **Integration role**: Public interface used by app delegate and storyboard class bindings.
- **Risks**: `-quit` ownership/cleanup semantics are critical but not documented in header.
- **Study notes**: Confirm storyboard sets main view class to `DemoView` (needed for `CAMetalLayer` backing).

### `sources/graphics/vulkan-tools/cube/macOS/cube/DemoViewController.m`
- **Purpose**: Hosts Vulkan cube runtime inside Cocoa view lifecycle and display loop.
- **Important symbols/config**:
  - `#include "cube.c"` directly imports C demo implementation into ObjC TU.
  - Instance state: `CVDisplayLinkRef _displayLink`, `struct demo demo`, `NSTimer* _timer`.
  - `viewDidLoad`:
    - Enables layer-backed view.
    - Converts `NSProcessInfo` args to C `argv`.
    - Calls `demo_main(&demo, self.view.layer, argc, argv)`.
    - Starts timer polling `demo.quit`.
    - Creates/starts `CVDisplayLink` callback to `demo_run`.
  - `quit` releases display link and calls `demo_cleanup`.
  - `DisplayLinkCallback` runs frame loop and stops display link when `quit` set.
  - `DemoView` overrides layer behavior and returns `CAMetalLayer`.
- **Dependencies**: QuartzCore (`CAMetalLayer`), CoreVideo display link APIs, C demo symbols (`demo_main`, `demo_run`, `demo_cleanup`, `struct demo`).
- **Integration role**: Core platform adaptation layer that connects Cocoa windowing + Metal layer + Vulkan C demo engine.
- **Risks**:
  - `quit` lacks guards/idempotency; repeated calls could double-release or double-cleanup.
  - `_timer` is not explicitly invalidated on quit/dealloc.
  - Rendering callback and UI timer use shared `demo.quit`; potential threading assumptions in `cube.c`.
  - Including `cube.c` directly increases compile-unit coupling and can hide symbol-boundary issues.
- **Study notes**: Audit `cube.c` for thread-safety and cleanup idempotency; verify display link callback thread expectations vs Vulkan calls.

### `sources/graphics/vulkan-tools/cube/macOS/cube/Info.plist`
- **Purpose**: macOS app bundle metadata for `vkcube`.
- **Important symbols/config**:
  - Bundle ID: `com.lunarg.vkcube`.
  - Storyboard entry: `NSMainStoryboardFile = Main`.
  - Principal class: `NSApplication`.
  - Icon: `VulkanIcon.icns`.
  - Static version strings (`1.0`) and copyright.
- **Dependencies**: Cocoa app launch uses storyboard + delegate wiring from bundle metadata.
- **Integration role**: Defines executable identity and launch resources for packaged `.app`.
- **Risks**: Static versioning can drift from project release/version pipeline.
- **Study notes**: Check whether signing/notarization pipeline requires additional keys in current macOS targets.

### `sources/graphics/vulkan-tools/cube/macOS/cube/main.m`
- **Purpose**: Minimal Cocoa entry point.
- **Important symbols/config**: `main` calls `NSApplicationMain(argc, argv)`.
- **Dependencies**: `Cocoa/Cocoa.h`, Info.plist storyboard/delegate configuration.
- **Integration role**: Hands control to AppKit runtime; all real initialization is declarative (plist/storyboard) and delegate/controller-driven.
- **Risks**: None in file; startup failures would come from bundle/storyboard/delegate misconfiguration.
- **Study notes**: If launch issues occur, debug AppKit app bootstrap (plist keys, storyboard objects, class bindings).

