# Research: sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/vulkaninfo.entitlements

Source group: `group-021979-b189c0ac8337`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AppDelegate.h`
- **Purpose**: Declares app-level delegate type for UIKit startup/lifecycle.
- **Important symbols**: `@interface AppDelegate : UIResponder <UIApplicationDelegate>`.
- **Dependencies**: `UIKit`.
- **Integration role**: Entry-point delegate class referenced from `main.mm` via `UIApplicationMain`.
- **Risks**: No custom properties/state; all behavior must live in implementation or scene delegates.
- **Study notes**: This is template-level scaffolding, not Vulkan-specific logic.

### `AppDelegate.m`
- **Purpose**: Implements minimal application lifecycle hooks.
- **Important symbols/config**:
  - `application:didFinishLaunchingWithOptions:` returns `YES`.
  - `application:configurationForConnectingSceneSession:options:` returns `"Default Configuration"`.
  - `application:didDiscardSceneSessions:` stub.
- **Dependencies**: UIKit scene APIs (`UISceneConfiguration`, `UISceneSession`).
- **Integration role**: Binds runtime scene creation to Info.plist scene config name.
- **Risks**: If Info.plist scene config name changes, this method can drift and cause launch/scene issues.
- **Study notes**: Mostly generated lifecycle boilerplate; no persistence/resource management implemented.

### `Info.plist`
- **Purpose**: iOS app metadata + runtime configuration (bundle IDs, scenes, storyboard, orientations).
- **Important configuration**:
  - Scene manifest uses `"Default Configuration"` + `SceneDelegate` + `Main` storyboard.
  - `UIFileSharingEnabled=true` exposes Documents via file sharing (useful for generated outputs like `vulkaninfo.html`).
  - `UIRequiredDeviceCapabilities` includes `armv7`.
  - Full orientation support for iPhone/iPad.
- **Dependencies**: Storyboards (`Main`, `LaunchScreen`), `SceneDelegate` class, Xcode build settings substitutions.
- **Integration role**: Connects lifecycle code (`AppDelegate`/`SceneDelegate`) and UI resources.
- **Risks**:
  - `armv7` is legacy; may conflict with modern 64-bit-only deployment expectations.
  - `LSRequiresIPhoneOS=false` is atypical for iOS-only apps; verify target intent (iOS vs Catalyst).
- **Study notes**: Validate plist keys against current deployment target and App Store rules.

### `SceneDelegate.h`
- **Purpose**: Declares scene-level delegate for window-based lifecycle.
- **Important symbols**: `SceneDelegate : UIResponder <UIWindowSceneDelegate>`, `@property UIWindow *window`.
- **Dependencies**: UIKit scene system.
- **Integration role**: Referenced by Info.plist scene manifest for per-scene UI management.
- **Risks**: None intrinsic; behavior depends on `.m` implementation.
- **Study notes**: Standard iOS 13+ scene delegate shape.

### `SceneDelegate.m`
- **Purpose**: Implements scene lifecycle callbacks with default stubs.
- **Important symbols**: `scene:willConnectToSession:options:` and background/active transition callbacks.
- **Dependencies**: UIKit `UIScene` lifecycle.
- **Integration role**: Receives foreground/background lifecycle events for the app’s UI scene.
- **Risks**: No state save/restore logic; app may lose transient UI/session state on background/termination.
- **Study notes**: Pure template code; no Vulkan/reporting behavior handled here.

### `ViewController.h`
- **Purpose**: Declares main view controller with embedded web view.
- **Important symbols**: `@property IBOutlet WKWebView *webView`.
- **Dependencies**: `UIKit`, `WebKit/WKWebView.h`.
- **Integration role**: UI endpoint for displaying generated `vulkaninfo` HTML report.
- **Risks**: `IBOutlet` is `weak`; if storyboard wiring breaks, it becomes `nil` and content won’t load.
- **Study notes**: Assumes storyboard contains a connected WKWebView.

### `ViewController.m`
- **Purpose**: Loads generated `vulkaninfo.html` from app Documents directory into WKWebView.
- **Important symbols/flow**:
  - `viewDidLoad` builds path via `NSSearchPathForDirectoriesInDomains`.
  - Uses `loadFileURL:allowingReadAccessToURL:`.
- **Dependencies**: Foundation file path APIs + WebKit file loading.
- **Integration role**: UI bridge from CLI-style `vulkanInfoMain --html` output to readable in-app report.
- **Risks**:
  - No existence/error check for `vulkaninfo.html`; blank/failed load if generation failed.
  - No user-facing failure message/logging.
- **Study notes**: Core UX depends on startup generation in `main.mm`; this file assumes output already exists.

### `main.mm`
- **Purpose**: Custom app entrypoint that runs Vulkan info generation before launching UIKit UI.
- **Important symbols/flow**:
  - Declares `int vulkanInfoMain(int argc, char **argv);`.
  - `chdir` to Documents directory.
  - Invokes `vulkanInfoMain` with `--html`, `--json`, `--portability`.
  - Starts app via `UIApplicationMain`.
- **Dependencies**: UIKit startup, POSIX `chdir`, external `vulkanInfoMain` implementation.
- **Integration role**: Orchestrator between Vulkan command-line engine and iOS presentation layer.
- **Risks**:
  - Startup is synchronous; expensive runs can delay first UI frame.
  - No return-code/error handling for generation calls.
  - Global `chdir` side effect may impact later relative-path behavior.
- **Study notes**: Key architectural adaptation: reuse desktop-style CLI logic in mobile app bootstrap.

### `metal_iosview.h`
- **Purpose**: C-style bridge declarations for creating/using a Metal-backed native view.
- **Important symbols**:
  - `CreateMetalView(uint32_t width, uint32_t height)`
  - `DestroyMetalView(void* view)`
  - `GetCAMetalLayerFromMetalView(void* view)`
- **Dependencies**: Intended bridge between C/C++ Vulkan portability path and Objective-C UIKit/Metal layer types.
- **Integration role**: Likely used by Vulkan portability/surface creation code requiring `CAMetalLayer`.
- **Risks**:
  - Header exposes `void*` ABI with no ownership contract.
  - `DestroyMetalView` declared but not implemented in `.m`.
- **Study notes**: Review call sites to confirm lifetime management and whether destruction is intentionally deferred to ARC/autorelease pools.

### `metal_iosview.m`
- **Purpose**: Implements `NativeMetalView` (`UIView` subclass) whose backing layer is `CAMetalLayer`.
- **Important symbols/flow**:
  - `+layerClass` returns `[CAMetalLayer class]`.
  - `CreateMetalView` alloc/init with frame.
  - `GetCAMetalLayerFromMetalView` casts `view.layer`.
  - `DestroyMetalView` implementation is commented out.
- **Dependencies**: UIKit view system, QuartzCore/Metal layer class availability (`CAMetalLayer`).
- **Integration role**: Supplies renderable Metal layer object for Vulkan-on-Metal interop.
- **Risks**:
  - Missing active destroy function vs header contract can leak/ambiguate ownership.
  - `CAMetalLayer` usage relies on proper framework linkage/imports elsewhere.
- **Study notes**: Confirm ARC settings and whether caller retains/releases created view correctly.

### `vulkaninfo.entitlements`
- **Purpose**: Declares sandbox/network entitlements.
- **Important config**:
  - `com.apple.security.app-sandbox=true`
  - `com.apple.security.network.client=true`
- **Dependencies**: Code signing/entitlements pipeline in Xcode.
- **Integration role**: Security capability declaration for runtime restrictions/permissions.
- **Risks**:
  - `com.apple.security.*` keys are typically macOS-style; on pure iOS targets these may be irrelevant or misconfigured.
- **Study notes**: Verify target platform matrix (iOS vs Catalyst/macOS) and entitlement applicability to avoid signing/review issues.

