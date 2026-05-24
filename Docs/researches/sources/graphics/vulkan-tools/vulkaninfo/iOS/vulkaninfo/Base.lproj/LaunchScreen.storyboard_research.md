# Research: sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Base.lproj/LaunchScreen.storyboard

Source group: `group-021989-ae937d630c6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Base.lproj/LaunchScreen.storyboard`

**Purpose**
- Defines the iOS launch screen UI for the `vulkaninfo` app target.
- Uses a minimal blank view so app startup shows a system-background screen while the real UI initializes.

**Important symbols / configuration**
- `<document ... launchScreen="YES" initialViewController="01J-lp-oVM">`: marks this storyboard as launch screen entry point.
- Single `viewController` with one root `view` (`id="Ze5-6b-2t3"`), no custom class, no dynamic content.
- `useAutolayout="YES"`, `useSafeAreas="YES"` with `viewLayoutGuide` safe area (`id="6Tk-OE-BBY"`).
- Background color uses system color (`systemBackgroundColor` / fallback `whiteColor`), keeping light/dark compatibility basic.

**Dependencies**
- Interface Builder CocoaTouch plugin (`IBCocoaTouchPlugin`).
- Xcode capabilities: safe area guides and Xcode 8 document format compatibility.

**Integration role**
- Startup-only resource loaded by iOS before app code executes.
- No outlets/actions; independent of Vulkan logic and runtime probing.

**Risks / caveats**
- Intentionally static: launch screen cannot contain runtime-rendered status, so branding/loading feedback is limited.
- Very old tool/version metadata may cause Xcode re-save churn in mixed-version teams.

**Study notes**
- This file is mostly platform boilerplate; low behavioral risk.
- If startup UX changes are needed, they must remain static per iOS launch screen constraints.

---

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Base.lproj/Main.storyboard`

**Purpose**
- Defines the main app UI scene for iOS `vulkaninfo`.
- Hosts a `WKWebView` likely used by `ViewController` to display generated Vulkan info/output.

**Important symbols / configuration**
- `<document ... initialViewController="BYZ-38-t0r">`: app main scene entry.
- `viewController id="BYZ-38-t0r" customClass="ViewController"`: binds storyboard scene to app code class.
- `wkWebView id="mvS-oO-lQz"` inside root view:
  - Outlet connection: `webView` -> `mvS-oO-lQz` (`id="Hyq-NC-6lo"`), critical for controller access.
  - `wkWebViewConfiguration` with `mediaTypesRequiringUserActionForPlayback none="YES"`.
- Layout flags include `translatesAutoresizingMaskIntoConstraints="NO"` but view also has `fixedFrame="YES"` and autoresizing mask metadata, suggesting legacy/manual layout encoding rather than explicit constraints.

**Dependencies**
- WebKit (`WKWebView`) framework at runtime.
- Custom `ViewController` implementation (not shown here) must define compatible `webView` outlet and lifecycle setup.
- Interface Builder/Xcode plugin and system-color resource (`systemBackgroundColor`).

**Integration role**
- UI bridge layer between native iOS shell and rendered content (likely HTML/text report from Vulkan info collection).
- Central presentation surface for whatever data pipeline `ViewController` builds from Vulkan tooling.

**Risks / caveats**
- Layout configuration is mixed/legacy (`fixedFrame` + disabled autoresizing translation + no visible constraints), which can be fragile across devices/orientations/safe areas.
- If `ViewController.webView` outlet signature changes or disconnects, app will crash on storyboard load (`NSUnknownKeyException`-style issues).
- Web content display introduces sandbox/policy constraints (navigation, local file access) controlled in code, not here.

**Study notes**
- Verify `ViewController` code for how content is loaded into `webView` (local HTML vs remote URL).
- Confirm responsive behavior on newer device sizes and notch/safe-area handling due to minimal constraint structure.

