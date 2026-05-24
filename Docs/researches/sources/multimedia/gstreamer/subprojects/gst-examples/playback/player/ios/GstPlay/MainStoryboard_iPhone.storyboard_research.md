# Research: sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/MainStoryboard_iPhone.storyboard

Source group: `group-024029-8a99917233f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/AppDelegate.h`
- **Purpose**: Declares app delegate for iOS app lifecycle entry.
- **Important symbols/config**: `AppDelegate : UIResponder <UIApplicationDelegate>`, `@property UIWindow *window`.
- **Dependencies**: `UIKit`.
- **Integration role**: Target passed to `UIApplicationMain` in `main.m`; lifecycle hooks implemented in `.m`.
- **Risks**: None in header; minimal boilerplate.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/AppDelegate.m`
- **Purpose**: Implements iOS lifecycle callbacks.
- **Important symbols/config**: `application:didFinishLaunchingWithOptions:` returns `YES`; other lifecycle methods are stubs.
- **Dependencies**: `AppDelegate.h`, UIKit lifecycle.
- **Integration role**: Hosts app-level lifecycle, but currently no GStreamer/session logic here.
- **Risks**: Playback/resource management is not coordinated with background/foreground transitions (all methods empty).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/EaglUIVIew.h`
- **Purpose**: Declares custom `UIView` subclass used for GL-backed rendering surface.
- **Important symbols/config**: `@interface EaglUIView : UIView`.
- **Dependencies**: `Foundation`, `QuartzCore`, OpenGL ES2 headers.
- **Integration role**: Used by storyboard as `customClass="EaglUIView"` for video surface.
- **Risks**: Filename/class spelling is unusual (`UIVIew`), easy to mistype or break includes.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/EaglUIVIew.m`
- **Purpose**: Makes backing layer `CAEAGLLayer`.
- **Important symbols/config**: `+ (Class)layerClass { return [CAEAGLLayer class]; }`.
- **Dependencies**: QuartzCore (`CAEAGLLayer`).
- **Integration role**: Ensures `video_view` can be used by GStreamer overlay renderer on an OpenGL-compatible layer.
- **Risks**: No additional layer configuration (opaque/drawable props), so defaults may affect performance/format.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/GstPlay-Info.plist`
- **Purpose**: App metadata and runtime capabilities/permissions.
- **Important symbols/config**:
  - Main storyboards: `MainStoryboard_iPhone` and `MainStoryboard_iPad`.
  - `NSPhotoLibraryUsageDescription` present.
  - `UIRequiredDeviceCapabilities` includes `armv7`.
  - Supported orientations differ iPhone vs iPad.
- **Dependencies**: iOS bundle/runtime loader.
- **Integration role**: Wires startup UI and platform constraints.
- **Risks**:
  - `armv7` is legacy and can block modern-only architectures.
  - Photo permission text exists even when library feature is compile-disabled in code.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/GstPlay-Prefix.pch`
- **Purpose**: Precompiled prefix header for all Obj-C sources.
- **Important symbols/config**: Imports `Availability.h`, warns if `< iOS 3.0`, conditionally imports `UIKit`/`Foundation`.
- **Dependencies**: Old Xcode/iOS build style using `.pch`.
- **Integration role**: Centralizes common includes for this legacy project.
- **Risks**: Legacy SDK assumptions; modern build systems often avoid `.pch`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/LibraryViewController.h`
- **Purpose**: Table controller for selecting playable media URIs.
- **Important symbols/config**: Arrays `libraryEntries`, `mediaEntries`, `onlineEntries`; `-refresh:` action.
- **Dependencies**: UIKit table controller.
- **Integration role**: Source-selection screen before navigating to playback screen.
- **Risks**: Uses ivars instead of stronger typed modern properties/generics.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/LibraryViewController.m`
- **Purpose**: Builds media list sections and passes selected URI to player VC.
- **Important symbols/config**:
  - `ENABLE_IOS_LIBRARY false` compile-time gate.
  - 3 sections: Photo library / iTunes sharing / Online files.
  - Cell labels use `tag` 10 (title) and 11 (subtitle/URI).
  - Segue id: `playVideo`; sets `destViewController.uri`.
- **Dependencies**: `VideoViewController`, `AssetsLibrary` (legacy), `OnlineMedia.plist`.
- **Integration role**: Populates list UI and bridges selected item into playback.
- **Risks**:
  - With `ENABLE_IOS_LIBRARY false`, `libraryEntries`/`mediaEntries` are never assigned; row counts rely on nil-count behavior (works but implicit).
  - `AssetsLibrary` API is deprecated.
  - `NSSearchPathForDirectoriesInDomains(..., NSAllDomainsMask, ...)` may be broader than intended.
  - No validation of URI strings loaded from plist.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/MainStoryboard_iPad.storyboard`
- **Purpose**: iPad UI graph for library + playback flow.
- **Important symbols/config**:
  - Root navigation controller -> `LibraryViewController`.
  - Push segue `playVideo` to `VideoViewController`.
  - `VideoViewController` outlets: play/pause/time/slider/video container/size constraints.
  - Video view custom class `EaglUIView`.
- **Dependencies**: UIKit storyboard runtime, matching IBOutlet/action names in controllers.
- **Integration role**: Declarative wiring of controls/events used by `VideoViewController` and `LibraryViewController`.
- **Risks**:
  - Heavy reliance on outlet/tag consistency; rename drift breaks runtime behavior.
  - Some elements marked `ambiguous/misplaced` in storyboard XML, suggesting Auto Layout warnings.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/MainStoryboard_iPhone.storyboard`
- **Purpose**: iPhone-specific UI graph for same flow.
- **Important symbols/config**:
  - Root nav controller -> `LibraryViewController`.
  - Push segue `playVideo` to `VideoViewController`.
  - Slider sits outside toolbar on iPhone layout; iPad embeds slider in toolbar.
  - Uses `EaglUIView` for video surface and same action/outlet names.
- **Dependencies**: UIKit storyboard runtime + controller method signatures.
- **Integration role**: Device-specific layout while preserving shared controller logic.
- **Risks**: UI behavior divergence between iPhone/iPad due to different control structure can create inconsistent UX/state handling edge cases.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/OnlineMedia.plist`
- **Purpose**: Static demo list of remote media/audio URLs.
- **Important symbols/config**:
  - Mix of HLS (`.m3u8`), MP4/MKV/MOV/OGG/WEBM, radio streams.
  - Includes intentionally broken URLs for error-path testing.
- **Dependencies**: Consumed by `LibraryViewController` via `arrayWithContentsOfURL`.
- **Integration role**: Primary data source when local-library feature is disabled.
- **Risks**:
  - Mostly `http://` (cleartext) endpoints; modern iOS ATS may block unless exceptions are configured.
  - External hosts may disappear, causing flaky demo behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/VideoViewController.h`
- **Purpose**: Declares playback controller interface and UI outlets/actions.
- **Important symbols/config**:
  - Outlets for playback buttons, video view/container, constraints, toolbar, time widgets.
  - `@property (retain, nonatomic) NSString *uri`.
  - Actions for play/pause/slider interaction.
- **Dependencies**: UIKit; storyboard outlet/action bindings.
- **Integration role**: Receives selected URI and controls GStreamer player lifecycle via implementation.
- **Risks**: Uses `retain` (non-ARC-era style); potential modernization debt.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/VideoViewController.m`
- **Purpose**: Core playback logic using `GstPlayer` + UI sync.
- **Important symbols/config**:
  - Creates player with `gst_player_video_overlay_video_renderer_new((__bridge gpointer)(video_view))`.
  - Sets `"uri"` from selected media.
  - Connects signals: `position-updated`, `duration-changed`, `video-dimensions-changed`.
  - Uses `dragging_slider`, `is_local_media`, `is_playing_desired` to manage seek/play semantics.
  - Converts ms<->ns for seek (`value * 1000000`).
  - Resizes video preserving aspect ratio via width/height constraints.
- **Dependencies**: GStreamer player API, UIKit main-thread dispatch.
- **Integration role**: Playback engine/controller between UI controls and GStreamer backend.
- **Risks**:
  - `gst_debug_set_threshold_for_name(..., GST_LEVEL_TRACE)` can be noisy/heavy in production.
  - `viewDidDisappear` unrefs player but does not nil it; repeated lifecycle calls could be fragile.
  - Signal disconnecting not explicit; assumes unref cleanup safety.
  - Integer/time conversions use `int`/`NSInteger`; long media durations can stress range assumptions.
  - Deprecated `Boolean` type use.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/fonts.conf`
- **Purpose**: Fontconfig runtime config bundled for GStreamer/font-dependent elements.
- **Important symbols/config**:
  - XDG-based `<dir>`/`<cachedir>`.
  - Family alias normalizations (`mono` -> `monospace`, `sans` variants).
  - `<blank>` Unicode list and `<rescan>` interval 30s.
- **Dependencies**: Fontconfig + env setup in `gst_ios_init`.
- **Integration role**: Supports text rendering paths (subtitles/overlays/plugins using Fontconfig).
- **Risks**: Font availability depends on packaged resources; missing fonts can cause rendering fallbacks/issues.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/gst_ios_init.h`
- **Purpose**: Build-time plugin selection and iOS GStreamer init API.
- **Important symbols/config**:
  - Declares `gst_ios_init(void)`.
  - Macro groups enabling plugin categories (`CORE`, `CODECS`, `NET`, `PLAYBACK`, etc.).
  - Enables restricted/GPL groups by default here.
  - `GST_IOS_GIO_MODULE_OPENSSL` enabled.
- **Dependencies**: GStreamer core headers/macros.
- **Integration role**: Central switchboard for static plugin footprint and capabilities.
- **Risks**:
  - Enabling broad plugin sets increases binary size/startup cost.
  - GPL/restricted plugin toggles carry licensing/compliance implications.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/gst_ios_init.m`
- **Purpose**: Runtime bootstrap for GStreamer on iOS, including environment and static plugin registration.
- **Important symbols/config**:
  - Massive `GST_PLUGIN_STATIC_DECLARE/REGISTER` matrix gated by macros from header.
  - Sets env vars: `TMP*`, `XDG_*`, `HOME`, `FONTCONFIG_PATH`, `CA_CERTIFICATES`.
  - Loads GIO OpenSSL module and sets default TLS database from bundled cert file.
  - Calls `gst_init(NULL, NULL)`.
  - Lowers `filesrc`/`giosrc` ranks so `iosavassetsrc` is preferred for `file://`.
- **Dependencies**: GStreamer, GLib/GIO TLS APIs, Foundation path APIs, NSBundle resources.
- **Integration role**: Critical bridge making desktop-oriented GStreamer expectations work inside iOS app sandbox/resources.
- **Risks**:
  - Requires bundled `ssl/certs/ca-certificates.crt`; missing asset weakens TLS behavior.
  - Large static plugin set impacts app size and cold start.
  - Rank manipulation can change source selection in non-obvious ways.
  - Environment overrides may affect other libraries relying on XDG/HOME semantics.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay/main.m`
- **Purpose**: Process entry point.
- **Important symbols/config**: Calls `gst_ios_init()` before `UIApplicationMain(...)`.
- **Dependencies**: UIKit app bootstrap, `AppDelegate`, GStreamer init unit.
- **Integration role**: Guarantees plugin/env initialization happens before any playback controller usage.
- **Risks**: If `gst_ios_init` fails silently, app still launches but playback may fail later; no explicit error path here.

### Cross-file study notes
- Playback path is: storyboard selection -> `LibraryViewController` passes URI -> `VideoViewController` builds `GstPlayer`.
- iOS local library ingestion is intentionally disabled at compile time; current demo effectively depends on `OnlineMedia.plist`.
- Networking and ATS/TLS setup span both app plist policy and `gst_ios_init` cert/env handling; verify both when debugging remote stream failures.
- The project is legacy-style Objective-C/iOS (deprecated APIs, `.pch`, older constraints), so modernization work should prioritize API deprecations and security defaults.

