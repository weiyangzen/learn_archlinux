# Research: sources/gaming/wine/include/windows.security.authorization.appcapabilityaccess.idl

Source group: `group-019962-ad5f76531348`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/windows.management.deployment.idl`
- Purpose: WinRT metadata surface for app package deployment (install/update/remove/stage/register/find) in `Windows.Management.Deployment`.
- Important symbols/configuration: `DeploymentOptions`, `RemovalOptions`, `PackageTypes`, `DeploymentProgress`; `IPackageManager`/`IPackageManager2`; `IDeploymentResult`; runtime classes `PackageManager`, `DeploymentResult`, `PackageUserInformation`.
- Dependencies: `windows.foundation.idl`, `windows.applicationmodel.idl`, and many `Windows.Foundation.Collections`/async generic projections.
- Integration role: Defines the ABI contracts Wine must expose for UWP package-management callers, including async progress-based operations.
- Risks/gaps: Newer interfaces (`IPackageManager3+`, `IDeploymentResult2`) are commented out; behavior may be incomplete for apps expecting later contract versions.
- Study notes: Track overload naming, contract-version gates, and flag constants carefully; these are compatibility-sensitive.

### `sources/gaming/wine/include/windows.media.capture.idl`
- Purpose: Minimal capture namespace definition for media categorization.
- Important symbols/configuration: `MediaCategory` enum (includes newer values `FarFieldSpeech`, `UniformSpeech`, `VoiceTyping` at contract 12.0).
- Dependencies: `windows.foundation.idl`.
- Integration role: Shared enum dependency for other media APIs (notably effects/capture manager creation).
- Risks/gaps: File is intentionally narrow; no capture runtime classes/interfaces here.
- Study notes: Contract annotations matter for feature-availability checks.

### `sources/gaming/wine/include/windows.media.closedcaptioning.idl`
- Purpose: WinRT surface for system closed-caption preference querying.
- Important symbols/configuration: caption style enums and `IClosedCaptionPropertiesStatics` getters (`FontColor`, `Computed*Color`, opacity/size/style/effect).
- Dependencies: Foundation/UI base IDLs, especially `windows.ui.idl` for `Windows.UI.Color`.
- Integration role: Exposes static, read-only caption settings via `ClosedCaptionProperties`.
- Risks/gaps: No mutators; implementation must reflect platform/user settings accurately or apps may render captions wrong.
- Study notes: Distinguish raw enum preferences vs computed color outputs.

### `sources/gaming/wine/include/windows.media.core.idl`
- Purpose: Skeleton of `Windows.Media.Core` with only `IMediaSource`.
- Important symbols/configuration: empty `IMediaSource` interface with UUID.
- Dependencies: Broad media/graphics/storage imports, with many commented out.
- Integration role: Type anchor so other namespaces (e.g., transcoding/playback) can reference `IMediaSource`.
- Risks/gaps: Interface has no members here; functional media-core behavior likely deferred elsewhere.
- Study notes: This is mostly scaffolding for cross-namespace type compatibility.

### `sources/gaming/wine/include/windows.media.devices.idl`
- Purpose: Media device discovery/default-device notification API surface.
- Important symbols/configuration: `AudioDeviceRole`; `IMediaDeviceStatics` selectors/default-ID getters and device-changed events; `IDefaultAudioDeviceChangedEventArgs`.
- Dependencies: `windows.foundation.idl`, event token types, typed event handlers.
- Integration role: Bridges media clients to device enumeration strings and default-device change signaling.
- Risks/gaps: Static runtimeclass-heavy design means event wiring fidelity is critical.
- Study notes: Validate event add/remove token behavior and role-specific default ID semantics.

### `sources/gaming/wine/include/windows.media.effects.idl`
- Purpose: Audio effects discovery/monitoring and manager creation APIs.
- Important symbols/configuration: `AudioEffectType`; `IAudioEffectsManagerStatics`; capture/render effect managers with `*EffectsChanged` events; optional provider UI (`IAudioRenderEffectsManager2`).
- Dependencies: `windows.media.idl`, `windows.media.capture.idl`, `windows.media.render.idl`, streams.
- Integration role: Connects device/category/mode to effect lists and provider settings UX hooks.
- Risks/gaps: Contract 12/13 enum members and provider settings APIs may be underimplemented in backend.
- Study notes: Ensure `MediaCategory`/`AudioRenderCategory`/`AudioProcessing` routing consistency across manager factory overloads.

### `sources/gaming/wine/include/windows.media.faceanalysis.idl`
- Purpose: Face detection contracts over `SoftwareBitmap`.
- Important symbols/configuration: `FaceDetector` static create/support checks, `DetectFacesAsync` overloads, `DetectedFace.FaceBox`.
- Dependencies: graphics imaging, media base, WinRT async/vector generics.
- Integration role: Computer-vision entry point for apps using on-device face box detection.
- Risks/gaps: Pixel-format support and detect-size constraints are compatibility hotspots.
- Study notes: `IFaceDetectorStatics.IsSupported` and format checks should gate calls to avoid runtime failures.

### `sources/gaming/wine/include/windows.media.idl`
- Purpose: Core media control metadata, especially System Media Transport Controls (SMTC) and display properties.
- Important symbols/configuration: enums (`AudioProcessing`, playback/status/button enums), `ISystemMediaTransportControls`/`2`, display updater/timeline/property-change event args, media marker and display property interfaces.
- Dependencies: foundation, storage, stream references, collection/event generics.
- Integration role: Central control plane used by playback stacks for OS media controls and metadata publishing.
- Risks/gaps: Several newer interfaces commented out; deprecation and versioned behavior must be respected.
- Study notes: Large event/property surface; lifecycle and thread model mismatches can break app media-key integration.

### `sources/gaming/wine/include/windows.media.mediaproperties.idl`
- Purpose: Encoding property model for audio/video/container plus profile composition.
- Important symbols/configuration: `IMediaEncodingProperties`, `IAudioEncodingProperties`, `IVideoEncodingProperties`, `IMediaEncodingProfile`, `MediaPropertySet`, `MediaRatio`.
- Dependencies: media core, storage/streams, foundation collections/maps.
- Integration role: Shared schema used by capture/transcoding/playback pipelines.
- Risks/gaps: Many static factory/helper interfaces are commented out; apps relying on convenience creators may fail.
- Study notes: Focus on inheritance via `requires IMediaEncodingProperties` and binary format-user-data APIs.

### `sources/gaming/wine/include/windows.media.playback.idl`
- Purpose: `MediaPlayer`/background-player WinRT playback contract definitions.
- Important symbols/configuration: `IMediaPlayer` and `IMediaPlayer2`; playback events; marker sequence types; deprecated `BackgroundMediaPlayer`; enums for state/error/audio category/device type.
- Dependencies: media core/properties, devices/enumeration/composition/storage/foundation imports.
- Integration role: Main high-level playback API surface consumed by UWP media apps.
- Risks/gaps: Many `IMediaPlayer*` extensions commented out; runtimeclass currently omits exposed `IMediaPlayer2` despite interface definition.
- Study notes: Deprecation annotations are extensive; compatibility requires both legacy and newer session-based behavior mapping.

### `sources/gaming/wine/include/windows.media.render.idl`
- Purpose: Defines render-intent categories for audio output.
- Important symbols/configuration: `AudioRenderCategory` enum.
- Dependencies: `windows.foundation.idl`.
- Integration role: Used by effects/playback APIs to express output scenario intent.
- Risks/gaps: Enum-only file; behavior depends on consumers honoring category selection.
- Study notes: Keep values aligned with related enums (`MediaPlayerAudioCategory`, `MediaCategory`) to avoid mapping drift.

### `sources/gaming/wine/include/windows.media.speechrecognition.idl`
- Purpose: Broad speech recognition API surface (constraints, sessions, recognizer, results, events).
- Important symbols/configuration: recognizer state/result/audio-problem enums; `ISpeechRecognizer`/`2`; continuous session APIs; constraint interfaces/factory; rich result and semantic interpretation types.
- Dependencies: globalization, foundation async/events/collections, windows contracts.
- Integration role: End-to-end speech input contract for one-shot and continuous recognition workflows.
- Risks/gaps: Large surface with many async/event paths; correctness of state transitions and contract-version features (e.g., statics2 at 5.0) is high risk.
- Study notes: Track `IClosable`, constraint compilation flow, and deprecated phone voice-command set branch separately.

### `sources/gaming/wine/include/windows.media.speechsynthesis.idl`
- Purpose: Text/SSML-to-audio synthesis contract plus voice inventory and synthesis options.
- Important symbols/configuration: `ISpeechSynthesizer`, `ISpeechSynthesizer2`, `ISpeechSynthesisStream`, `IVoiceInformation`, option interfaces v1/v2/v3, silence enums, `VoiceGender`.
- Dependencies: media base (`IMediaMarker`), storage streams, foundation async/collections.
- Integration role: TTS API surface for generating playable streams with optional boundary metadata and voice tuning.
- Risks/gaps: `IInstalledVoicesStatic2` is declared but not implemented; option-level contracts (4.0/5.0/6.0) need strict gating.
- Study notes: Stream type requires multiple inherited stream interfaces; ABI conformance here is important.

### `sources/gaming/wine/include/windows.media.transcoding.idl`
- Purpose: Media transcode preparation/execution contracts.
- Important symbols/configuration: `IMediaTranscoder`/`2`, `IPrepareTranscodeResult`, `TranscodeFailureReason`, `MediaVideoProcessingAlgorithm`, async-with-progress patterns.
- Dependencies: media core (`IMediaSource`), mediaproperties, storage/streams.
- Integration role: Bridge from source/profile to executable transcode operations with progress reporting.
- Risks/gaps: Effect injection APIs and hardware acceleration flags require backend support to be meaningful.
- Study notes: `Prepare*Async` returns capability/failure reasoning before `TranscodeAsync`; this preflight flow is central.

### `sources/gaming/wine/include/windows.networking.connectivity.idl`
- Purpose: Comprehensive network profile/connectivity/cost/usage metadata APIs.
- Important symbols/configuration: many enums (`NetworkConnectivityLevel`, `NetworkCostType`, etc.), `NetworkUsageStates` struct, `NetworkInformation` statics, profile/detail interfaces, WWAN-specific contract.
- Dependencies: `windows.networking.idl`, foundation collections/async, streams, `Uri`.
- Integration role: System network state abstraction used by higher-level network-aware apps.
- Risks/gaps: Very broad surface and multiple async/vector projections; partial backend data could yield inconsistent policy decisions in apps.
- Study notes: Pay attention to `WwanContract` scoping and event `NetworkStatusChanged` token semantics.

### `sources/gaming/wine/include/windows.networking.idl`
- Purpose: Core host/endpoint modeling (`HostName`, `EndpointPair`) and related enums.
- Important symbols/configuration: `DomainNameType`, `HostNameSortOptions`, `HostNameType`; interfaces/factories/statics for host names and endpoint pairs.
- Dependencies: imports `windows.networking.connectivity.idl` (and references `IPInformation`).
- Integration role: Foundational types reused by connectivity and sockets-adjacent APIs.
- Risks/gaps: Circular dependency with connectivity import requires clean build ordering and metadata generation discipline.
- Study notes: Verify constructor/factory activation behavior and `HostName.Compare` deterministic ordering.

### `sources/gaming/wine/include/windows.networking.sockets.idl`
- Purpose: Socket protection/TLS mode enum surface.
- Important symbols/configuration: `SocketProtectionLevel` including legacy SSL/TLS values and `Tls13` at contract 16.0.
- Dependencies: `windowscontracts.idl`.
- Integration role: Security-level type used by socket APIs elsewhere.
- Risks/gaps: Enum includes weak/deprecated modes; backend must map safely and accurately.
- Study notes: Contract-version gating of `Unspecified` and `Tls13` is important for compatibility.

### `sources/gaming/wine/include/windows.perception.idl`
- Purpose: Base perception timestamp contract.
- Important symbols/configuration: `IPerceptionTimestamp` with `TargetTime` and `PredictionAmount`.
- Dependencies: foundation and contract imports.
- Integration role: Time reference primitive for perception/spatial pipelines.
- Risks/gaps: Minimal API; precision/timebase consistency matters.
- Study notes: Contract starts at UniversalApiContract 2.0.

### `sources/gaming/wine/include/windows.perception.spatial.idl`
- Purpose: Spatial coordinate/anchor/bounding volume contracts for AR/MR scenarios.
- Important symbols/configuration: bounding structs, `SpatialPerceptionAccessStatus`, anchor export purpose, `ISpatialCoordinateSystem`, `ISpatialAnchor`, `ISpatialAnchorExporter` (+statics), volume factory statics.
- Dependencies: numerics, streams, foundation async/events; some related imports commented out.
- Integration role: Core spatial graph and anchor lifecycle abstraction.
- Risks/gaps: Many advanced APIs are contract 7.0; implementation complexity around transforms, anchor adjustment events, and async export sufficiency.
- Study notes: Study separation between `CoordinateSystem` and `RawCoordinateSystem` and event-driven adjustment path.

### `sources/gaming/wine/include/windows.perception.spatial.surfaces.idl`
- Purpose: Spatial mapping/surface observation and mesh retrieval contracts.
- Important symbols/configuration: `ISpatialSurfaceObserver`, `ISpatialSurfaceInfo`, `ISpatialSurfaceMesh`, mesh buffer/options/statics, observer support/access statics.
- Dependencies: spatial core, numerics, DirectX pixel formats, streams, async collections/events.
- Integration role: Provides environment mesh data stream for MR applications.
- Risks/gaps: High data-volume and format-compatibility surface; correct `IBuffer` mesh payload layout is critical.
- Study notes: Watch version split (`ISpatialSurfaceObserverStatics2` at contract 4.0) and options-supported-format statics.

### `sources/gaming/wine/include/windows.security.authentication.onlineid.idl`
- Purpose: Online ID service ticket request/authentication APIs, including per-user authenticator.
- Important symbols/configuration: `OnlineIdSystemTicketStatus`; ticket request factory; authenticator statics/default/get-for-user; identity/ticket result objects.
- Dependencies: `windows.system.idl`, foundation async/collections.
- Integration role: Account-token acquisition contract for Microsoft online identity flows.
- Risks/gaps: `OnlineIdServiceTicket` interface is defined but not forward-declared at top (potential metadata consistency issue to verify).
- Study notes: Contract mix is notable (request/ticket at 1.0, system authenticator at 4.0).

### `sources/gaming/wine/include/windows.security.authorization.appcapabilityaccess.idl`
- Purpose: Runtime app capability access checking/requesting APIs.
- Important symbols/configuration: `AppCapabilityAccessStatus`; `IAppCapability` request/check/events; static batch request/create APIs; `IAppCapability2.DisplayMessage` (contract 15.0).
- Dependencies: `windows.system.idl`, foundation async/map/event generics.
- Integration role: Permission-state broker surface for per-capability and per-user flows.
- Risks/gaps: Access-changed event semantics and capability-name mapping must be accurate to avoid permission regressions.
- Study notes: Static batch APIs return map views keyed by capability name; important for multi-permission UX.

### `sources/gaming/wine/include/windows.security.credentials.idl`
- Purpose: Key credential (Windows Hello-style) creation/open/use and attestation contracts.
- Important symbols/configuration: status enums; `IKeyCredential` sign/public-key/attestation; `IKeyCredentialManagerStatics` lifecycle APIs; operation/retrieval result wrappers.
- Dependencies: `windows.security.cryptography.core.idl`, streams, system, foundation async.
- Integration role: App-facing asymmetric key credential management surface.
- Risks/gaps: Security-sensitive behavior; status/error mapping must be exact, and async operations need robust failure handling.
- Study notes: Blob-type overload for public key retrieval links directly to crypto-core enum compatibility.

### `sources/gaming/wine/include/windows.security.credentials.ui.idl`
- Purpose: User consent verifier (biometric/PIN presence check and prompt) contracts.
- Important symbols/configuration: `UserConsentVerificationResult`, `UserConsentVerifierAvailability`, `IUserConsentVerifierStatics`.
- Dependencies: foundation async, streams import (not directly used in shown interfaces).
- Integration role: Simple static API for secure user-verification prompts.
- Risks/gaps: Availability vs verification-result distinctions must be preserved for app fallback logic.
- Study notes: Very small but high-impact API for auth UX flows.

### `sources/gaming/wine/include/windows.security.cryptography.core.idl`
- Purpose: Crypto-core enum definition currently limited to public-key blob typing.
- Important symbols/configuration: `CryptographicPublicKeyBlobType`.
- Dependencies: foundation/streams base imports; certificates import commented out.
- Integration role: Shared type dependency for credentials and crypto APIs.
- Risks/gaps: Surface is minimal relative to full Windows namespace; consumers needing broader crypto-core APIs will miss functionality.
- Study notes: Ensure enum values match Windows exactly, as serialization formats depend on them.

### `sources/gaming/wine/include/windows.security.cryptography.idl`
- Purpose: `CryptographicBuffer` utility statics for random data, byte arrays, hex/base64, string/binary conversion.
- Important symbols/configuration: `BinaryStringEncoding`; `ICryptographicBufferStatics` methods.
- Dependencies: streams + foundation contracts.
- Integration role: Common helper API likely reused across security and app code for buffer transformations.
- Risks/gaps: Memory ownership in `size_is` array outputs and encoding correctness are key interoperability risks.
- Study notes: Focus tests on round-trip conversions and cross-endian UTF-16 variants.

### `sources/gaming/wine/include/windows.security.enterprisedata.idl`
- Purpose: Enterprise protection-policy decision enum surface.
- Important symbols/configuration: `ProtectionPolicyEvaluationResult` and async generic declarations using it.
- Dependencies: foundation async/contracts.
- Integration role: Type scaffold for enterprise data-protection workflows in related APIs.
- Risks/gaps: No runtime classes/interfaces defined here; integration depends on other namespaces implementing calls returning this enum.
- Study notes: Treat as foundational type-only file.

### `sources/gaming/wine/include/windows.security.exchangeactivesyncprovisioning.idl`
- Purpose: Device information contract for Exchange ActiveSync provisioning.
- Important symbols/configuration: `IEasClientDeviceInformation` properties (`Id`, OS/manufacturer/product/SKU, friendly name); activatable `EasClientDeviceInformation`.
- Dependencies: foundation + inspectable/event token imports.
- Integration role: Supplies device identity metadata for enterprise/email policy scenarios.
- Risks/gaps: Platform metadata accuracy matters; no explicit marshaling annotation on runtimeclass (verify defaults).
- Study notes: Small API but often used by policy/compliance checks.

### `sources/gaming/wine/include/windows.security.isolation.idl`
- Purpose: Isolated Windows Environment host readiness/error reporting API.
- Important symbols/configuration: custom `IsolatedWindowsEnvironmentContract`; `IsolatedWindowsEnvironmentHostError`; `IIsolatedWindowsEnvironmentHostStatics` (`IsReady`, `HostErrors`).
- Dependencies: foundation contracts/collections.
- Integration role: Exposes system capability status for isolation/sandbox host availability.
- Risks/gaps: Non-Universal custom contract handling must be correct in metadata and availability checks.
- Study notes: `HostErrors` vector view is key diagnostic output for callers.

### `sources/gaming/wine/include/windows.storage.fileproperties.idl`
- Purpose: Basic file property contract (size and timestamps).
- Important symbols/configuration: `IBasicProperties` with `Size`, `DateModified`, `ItemDate`; runtimeclass `BasicProperties`.
- Dependencies: foundation, streams, geolocation import present but unused in shown excerpt.
- Integration role: Core storage metadata type commonly returned by storage item APIs.
- Risks/gaps: `BasicProperties` lacks extended interfaces here (commented out), so advanced metadata flows may be absent.
- Study notes: Timestamp semantics (`DateModified` vs `ItemDate`) should be validated against Windows behavior.

