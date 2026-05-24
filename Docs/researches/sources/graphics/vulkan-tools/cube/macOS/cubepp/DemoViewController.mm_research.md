# Research: sources/graphics/vulkan-tools/cube/macOS/cubepp/DemoViewController.mm

Source group: `group-021966-1406cbe84f9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-tools/cube/macOS/cubepp/AppDelegate.h`
- **Purpose:** Declares the macOS app delegate class for the `vkcubepp` Cocoa app lifecycle.
- **Important symbols/configuration:** `@interface AppDelegate : NSObject<NSApplicationDelegate>`.
- **Dependencies:** Cocoa (`<Cocoa/Cocoa.h>`), `NSApplicationDelegate` protocol.
- **Integration role:** Serves as the lifecycle hook point used by `NSApplicationMain` and storyboard wiring.
- **Risks:** Header is minimal; behavior risks come from implementation, not declaration.
- **Study notes:** Confirms this app uses standard Cocoa delegate architecture rather than custom bootstrap code.

## `sources/graphics/vulkan-tools/cube/macOS/cubepp/AppDelegate.mm`
- **Purpose:** Implements app lifecycle callbacks, including shutdown handling for Vulkan demo cleanup.
- **Important symbols/configuration:**  
  - `applicationDidFinishLaunching:` currently no-op.  
  - `applicationWillTerminate:` scans app windows, finds `DemoViewController`, calls `quit`.  
  - `applicationShouldTerminateAfterLastWindowClosed:` returns `YES` (quit when window closes).
- **Dependencies:** `AppDelegate.h`, `DemoViewController.h`, Cocoa window/controller APIs.
- **Integration role:** Bridges Cocoa termination events to demo-specific resource teardown (`DemoViewController::quit`).
- **Risks:**  
  - Teardown assumes `contentViewController` is `DemoViewController` for at least one window.  
  - Early `break` means only first matching window is handled.
- **Study notes:** This file enforces graceful exit path by delegating cleanup into rendering controller.

## `sources/graphics/vulkan-tools/cube/macOS/cubepp/CMakeLists.txt`
- **Purpose:** Defines build/package rules for macOS bundle target `vkcubepp`.
- **Important symbols/configuration:**  
  - `add_executable(vkcubepp MACOSX_BUNDLE)`.  
  - Source list includes Objective-C++ files plus embedded shader includes (`cube.vert.inc`, `cube.frag.inc`).  
  - Conditional resource handling for `APPLE_USE_SYSTEM_ICD` and `XCODE`.  
  - `target_link_libraries(vkcubepp Vulkan::Loader "-framework Cocoa -framework QuartzCore")`.  
  - `MACOSX_BUNDLE_INFO_PLIST` set to local `Info.plist`.
- **Dependencies:** CMake, Vulkan loader target, Cocoa/QuartzCore frameworks, optional MoltenVK artifacts, `ibtool` for non-Xcode storyboard compilation.
- **Integration role:** Central integration point between Vulkan demo core, macOS UI sources, storyboard, icon, ICD JSON, and optional bundled `libMoltenVK.dylib`.
- **Risks:**  
  - Build portability depends on correct `MOLTENVK_DIR` and `IBTOOL`.  
  - Different Xcode/non-Xcode paths may drift.  
  - Bundled ICD/dylib placement is fragile if bundle layout changes.
- **Study notes:** Key to understanding runtime Vulkan driver resolution on macOS (`Resources/vulkan/icd.d/MoltenVK_icd.json`).

## `sources/graphics/vulkan-tools/cube/macOS/cubepp/DemoViewController.h`
- **Purpose:** Declares controller/view types for storyboard-driven demo rendering surface.
- **Important symbols/configuration:**  
  - `DemoViewController : NSViewController` with `- (void)quit`.  
  - `DemoView : NSView` custom class for Metal-compatible backing layer.
- **Dependencies:** AppKit.
- **Integration role:** Public interface consumed by app delegate and storyboard class bindings.
- **Risks:** Interface does not expose lifecycle guarantees; caller must avoid misuse of `quit` timing.
- **Study notes:** Separation of controller and custom view class signals rendering layer customization is view-level, not controller-level.

## `sources/graphics/vulkan-tools/cube/macOS/cubepp/DemoViewController.mm`
- **Purpose:** Hosts Vulkan demo runtime inside Cocoa view lifecycle and display loop.
- **Important symbols/configuration:**  
  - Includes `cube.cpp` directly; uses `struct Demo demo`.  
  - Initializes Vulkan via `demo_main(demo, self.view.layer, args.count, argv)`.  
  - Frame loop via `CVDisplayLink` callback calling `demo->run<WsiPlatform::metal>()`.  
  - Poll timer (`0.2s`) closes window when `demo.quit` is set.  
  - `DemoView` overrides `+layerClass` to `CAMetalLayer`, returns scaled backing layer.
- **Dependencies:** `DemoViewController.h`, QuartzCore/CAMetalLayer, CoreVideo (`CVDisplayLink*` APIs), symbols from included `cube.cpp`.
- **Integration role:** Critical bridge from Cocoa/AppKit to Vulkan demo engine and Metal-backed WSI path.
- **Risks:**  
  - `CVDisplayLinkRelease(_displayLink)` and `demo.cleanup()` are called in `quit` without visible null/once guards; repeated calls could be unsafe depending on upstream semantics.  
  - Direct inclusion of `cube.cpp` increases compile coupling and potential ODR/build-time complexity.  
  - Timer-based quit polling is coarse and may race with teardown paths.
- **Study notes:** This is the most important runtime file; understanding `Demo` in `cube.cpp` is required for full lifecycle and thread-safety analysis.

## `sources/graphics/vulkan-tools/cube/macOS/cubepp/Info.plist`
- **Purpose:** Defines macOS bundle metadata and storyboard entrypoint.
- **Important symbols/configuration:**  
  - Bundle ID: `com.lunarg.cubepp`.  
  - Main storyboard: `Main`.  
  - Principal class: `NSApplication`.  
  - Icon: `VulkanIcon.icns`.  
  - Executable placeholder: `${MACOSX_BUNDLE_EXECUTABLE_NAME}`.
- **Dependencies:** Consumed by macOS app loader and CMake bundle generation.
- **Integration role:** Enables launch-time wiring from app bundle to storyboard/UI delegate setup.
- **Risks:** Static version fields (`1.0`) may become stale; legacy `CFBundleGetInfoString`/signature fields are mostly historical.
- **Study notes:** Confirms storyboard-based app startup path (not nib/manual window creation).

## `sources/graphics/vulkan-tools/cube/macOS/cubepp/main.mm`
- **Purpose:** Minimal process entrypoint forwarding control to Cocoa runtime.
- **Important symbols/configuration:** `int main(...) { return NSApplicationMain(argc, argv); }`.
- **Dependencies:** Cocoa.
- **Integration role:** Starts `NSApplication`, which then loads plist/storyboard and delegate/controller graph.
- **Risks:** None beyond standard Cocoa startup assumptions.
- **Study notes:** No custom pre-init logic; all meaningful setup is deferred to Cocoa lifecycle callbacks.

