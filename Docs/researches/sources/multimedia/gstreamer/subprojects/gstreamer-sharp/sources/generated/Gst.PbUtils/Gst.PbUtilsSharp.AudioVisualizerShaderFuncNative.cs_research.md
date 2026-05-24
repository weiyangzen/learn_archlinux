# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.PbUtils/Gst.PbUtilsSharp.AudioVisualizerShaderFuncNative.cs

Source group: `group-025190-63b4ce7d2756`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AudioVisualizer.cs`
- **Purpose:** Managed wrapper for `GstAudioVisualizer` (`Gst.Element`) with properties and overridable virtual methods bound to native class vfuncs.
- **Important symbols/config:** `ShadeAmount`, `Shader`; read-only struct fields `ReqSpf`, `Vinfo`, `Ainfo`; virtual hooks `OnSetup`, `OnRender`, `OnDecideAllocation`; `class_abi`/`abi_info` field-offset maps.
- **Dependencies:** `gstpbutils-1.0-0.dll`, `Gst`, `Gst.Video`, `Gst.Audio`, `GLib` marshalling and `AbiStruct`.
- **Integration role:** Enables C# subclasses to override visualization lifecycle/render/allocation behavior while still chaining to native parent handlers.
- **Risks:** Heavy unsafe pointer math and ABI offset assumptions; delegate lifetime/marshalling errors can crash process; generated file is overwrite-prone.
- **Study notes:** Understand `Override*` + `DefaultSignalHandler` pattern and `Internal*` chaining; verify ownership semantics for `VideoFrame` pointer allocation/free.

### `AudioVisualizerShader.cs`
- **Purpose:** Enum binding for shader modes used by audio visualizer.
- **Important symbols/config:** `AudioVisualizerShader` values (`None`, `Fade*` variants); enum GType resolver via `gst_audio_visualizer_shader_get_type`.
- **Dependencies:** `gstpbutils` enum GType export, `GLib.GType`.
- **Integration role:** Typed property value for `AudioVisualizer.Shader`.
- **Risks:** Enum-value drift if native adds/reorders values; generated code must match native headers.
- **Study notes:** Confirm numeric parity with upstream GStreamer headers.

### `AudioVisualizerShaderFunc.cs`
- **Purpose:** Managed delegate signature for shader callback.
- **Important symbols/config:** `AudioVisualizerShaderFunc(AudioVisualizer scope, VideoFrame s, VideoFrame d)`.
- **Dependencies:** `Gst.PbUtils.AudioVisualizer`, `Gst.Video.VideoFrame`.
- **Integration role:** Contract used by native wrapper/invoker bridge file.
- **Risks:** By-value `VideoFrame` marshalling cost and lifetime sensitivity.
- **Study notes:** Pair with `Gst.PbUtilsSharp.AudioVisualizerShaderFuncNative.cs` for full callback flow.

### `Constants.cs`
- **Purpose:** Static constants mirrored from pbutils headers.
- **Important symbols/config:** Encoding categories (`capture`, `device`, `file-extension`, etc.); plugins-base version constants (`1.29.1.1` split across fields).
- **Dependencies:** None beyond compile-time constants.
- **Integration role:** Avoids string literals/version probes in client code.
- **Risks:** Can become stale relative to runtime library version.
- **Study notes:** Prefer runtime `Global.PluginsBaseVersion*` if version accuracy matters.

### `DiscoveredHandler.cs`
- **Purpose:** Signal delegate and args class for discoverer “discovered” event.
- **Important symbols/config:** `DiscoveredHandler`; `DiscoveredArgs.Info`, `DiscoveredArgs.Error`.
- **Dependencies:** `GLib.SignalArgs`, `DiscovererInfo`.
- **Integration role:** Event payload wrapper for asynchronous URI discovery results.
- **Risks:** `Error` is raw `IntPtr` (manual interpretation required).
- **Study notes:** Check how higher layers convert `Error` into `GException`/message.

### `Discoverer.cs`
- **Purpose:** Core managed wrapper for `GstDiscoverer` object and signals/APIs.
- **Important symbols/config:** ctor `Discoverer(ulong timeout)`; properties `Timeout`, `UseCache`; signals/events `discovered`, `source-setup`, `finished`, `load-serialized-info`, `starting`; methods `DiscoverUri`, `DiscoverUriAsync`, `Start`, `Stop`.
- **Dependencies:** `gstpbutils` discoverer APIs, `GLib.Object` signal/vfunc machinery, `AbiStruct`.
- **Integration role:** Entry point for sync/async media introspection and serialized-info loading hooks.
- **Risks:** Dual vfunc paths (`load-serialized-info` and `load_serialize_info`) increase confusion; unsafe class ABI pointer patching; sync discover throws via raw error pointer.
- **Study notes:** Map event ordering (`starting` → `discovered`* → `finished`) and difference between sync return/error vs async signal error pointer.

### `DiscovererAudioInfo.cs`
- **Purpose:** Typed stream-info wrapper for discovered audio streams.
- **Important symbols/config:** `Bitrate`, `MaxBitrate`, `Channels`, `ChannelMask`, `Depth`, `SampleRate`, `Language`.
- **Dependencies:** `gst_discoverer_audio_info_*` C API.
- **Integration role:** Fine-grained audio metadata under `DiscovererInfo`.
- **Risks:** Numeric properties reflect stream report, not guaranteed decoder output; language may be null/empty.
- **Study notes:** Validate units and meaning (e.g., bitrate in bps) against GStreamer docs when consuming.

### `DiscovererContainerInfo.cs`
- **Purpose:** Wrapper for container-level discovered stream node.
- **Important symbols/config:** `Streams` array from native list; `Tags` (hides base with `new`).
- **Dependencies:** `DiscovererStreamInfo`, `Gst.TagList`, list marshalling.
- **Integration role:** Represents nested stream topology and container metadata.
- **Risks:** Ownership flags in list conversion can be subtle; hidden `Tags` may confuse polymorphic access.
- **Study notes:** Inspect `ListPtrToArray` ownership args when debugging leaks/double-frees.

### `DiscovererInfo.cs`
- **Purpose:** Aggregate discovery result object (top-level metadata and stream collections).
- **Important symbols/config:** `Result`, `Duration`, `Live`, `Seekable`, `Uri`; typed collections (`AudioStreams`, `VideoStreams`, `SubtitleStreams`, etc.); conversion APIs `ToVariant`/`FromVariant`.
- **Dependencies:** `gst_discoverer_info_*`, related stream-info classes, `GLib.Variant`.
- **Integration role:** Central result model consumed from sync return and async `discovered` signal.
- **Risks:** Several members marked `[Obsolete]` (`Misc`, `Tags`); mixed ownership (`GetObject(..., true)` vs opaque borrowed) needs care.
- **Study notes:** Prefer newer serialization flags/variant path over obsolete misc/tags access where possible.

### `DiscovererResult.cs`
- **Purpose:** Enum binding for discovery outcome status.
- **Important symbols/config:** `Ok`, `UriInvalid`, `Error`, `Timeout`, `Busy`, `MissingPlugins`.
- **Dependencies:** `gst_discoverer_result_get_type`.
- **Integration role:** Decision branch for post-discovery handling.
- **Risks:** Non-`Ok` still may carry partial metadata depending on upstream behavior.
- **Study notes:** Treat `MissingPlugins` as recoverable flow with plugin-install helpers from `Global`.

### `DiscovererSerializeFlags.cs`
- **Purpose:** Bitflags controlling `DiscovererInfo` serialization content.
- **Important symbols/config:** `Basic`, `Caps`, `Tags`, `Misc`, `All`.
- **Dependencies:** `gst_discoverer_serialize_flags_get_type`.
- **Integration role:** Parameter to `DiscovererInfo.ToVariant`.
- **Risks:** `Misc` may involve deprecated/unstable fields.
- **Study notes:** Use explicit flag sets rather than `All` when long-term compatibility matters.

### `DiscovererStreamInfo.cs`
- **Purpose:** Base class for discovered stream metadata nodes.
- **Important symbols/config:** `Caps`, `Tags`, `Toc`, `StreamId`, `StreamNumber`, `StreamTypeNick`, linked traversal `Next`/`Previous`; static `ListFree`.
- **Dependencies:** `gst_discoverer_stream_info_*`, `Gst.Caps`, `Gst.TagList`, `Gst.Toc`.
- **Integration role:** Common API across audio/video/subtitle/container stream infos.
- **Risks:** Some returned objects are borrowed vs owned; `ListFree` misuse can conflict with auto-marshalled list ownership.
- **Study notes:** Track ownership at call site before manual free operations.

### `DiscovererSubtitleInfo.cs`
- **Purpose:** Subtitle-specific stream info wrapper.
- **Important symbols/config:** `Language`.
- **Dependencies:** `gst_discoverer_subtitle_info_*`.
- **Integration role:** Typed subclass in subtitle stream enumeration.
- **Risks:** Language metadata often absent/inconsistent across containers.
- **Study notes:** Build fallbacks when language is null.

### `DiscovererVideoInfo.cs`
- **Purpose:** Video-specific stream info wrapper.
- **Important symbols/config:** bitrate/depth/framerate (`Num`/`Denom`), dimensions (`Width`/`Height`), PAR (`ParNum`/`ParDenom`), flags (`IsImage`, `IsInterlaced`).
- **Dependencies:** `gst_discoverer_video_info_*`.
- **Integration role:** Provides stream characteristics for UI, transcode planning, and validation.
- **Risks:** Framerate/PAR are rationals and may be zero-denominator edge cases from malformed sources.
- **Study notes:** Normalize/validate rationals before downstream arithmetic.

### `EncodingAudioProfile.cs`
- **Purpose:** Audio-specific encoding profile constructor wrapper.
- **Important symbols/config:** ctor `(Caps format, string preset, Caps restriction, uint presence)` calling `gst_encoding_audio_profile_new`.
- **Dependencies:** `EncodingProfile` base, `Gst.Caps`, `gstpbutils`.
- **Integration role:** Build audio stream profile nodes for targets/container profiles.
- **Risks:** Subclass-constructor path with `CreateNativeObject` does not pass ctor args if derived; easy to misuse inheritance.
- **Study notes:** Prefer direct type instantiation over deriving unless custom GObject type behavior is needed.

### `EncodingContainerProfile.cs`
- **Purpose:** Container encoding profile with child profile collection management.
- **Important symbols/config:** ctor with `name/description/format/preset`; `AddProfile`, `ContainsProfile`, `Profiles`.
- **Dependencies:** `EncodingProfile`, `GLib.List` marshalling.
- **Integration role:** Represents mux/container output profile grouping audio/video/subtitle profiles.
- **Risks:** `AddProfile` passes `OwnedHandle` (transfer semantics sensitive); profile list ownership flags are non-owning in marshaller call.
- **Study notes:** Clarify lifetime expectations of added child profiles before reuse elsewhere.

### `EncodingProfile.cs`
- **Purpose:** Base managed API for encoding profile definition, lookup, conversion, and properties.
- **Important symbols/config:** static factories `Find`, `FromDiscoverer`, `FromString`; clone/equality `Copy`, `IsEqual`; key fields `Format`, `Restriction`, `Preset`, `Presence`, `AllowDynamicOutput`, `SingleSegment`, enablement.
- **Dependencies:** `gst_encoding_profile_*`, `Gst.Caps`, `Gst.Structure`, `DiscovererInfo`.
- **Integration role:** Core model used by encoding target/profile APIs and transcode configuration.
- **Risks:** Mixed property access styles (`GLib.Property` vs direct C API); setters like `Restriction`/`ElementProperties` toggle ownership flags and can surprise.
- **Study notes:** Audit each setter for transfer ownership before sharing mutable `Caps/Structure` instances.

### `EncodingTarget.cs`
- **Purpose:** Wrapper for named encoding target bundles (load/save/manage profile sets).
- **Important symbols/config:** static `Load`, `LoadFromFile`; instance `AddProfile`, `GetProfile`, `Profiles`, `Save`, `SaveToFile`; metadata `Name/Category/Description/Path`.
- **Dependencies:** `gst_encoding_target_*`, error out-params to `GLib.GException`.
- **Integration role:** Persistence/discovery layer for reusable encoding configurations.
- **Risks:** File-path marshalling uses filename encoding APIs; add/save may fail at runtime and throw.
- **Study notes:** Handle exceptions around load/save and verify category strings with `Constants`/`Global.EncodingListAvailableCategories`.

### `EncodingVideoProfile.cs`
- **Purpose:** Video-specific encoding profile wrapper.
- **Important symbols/config:** ctor like audio profile; video-only controls `Pass` and `Variableframerate`.
- **Dependencies:** `EncodingProfile`, `gst_encoding_video_profile_*`.
- **Integration role:** Defines video encoding behavior within container targets.
- **Risks:** `Pass` meaning depends on encoder/pipeline support; no validation in binding.
- **Study notes:** Coordinate `Pass`/`Variableframerate` with selected encoder caps and preset.

### `Global.cs`
- **Purpose:** Large static utility surface for pbutils codec helpers, encoding target listing, missing-plugin messaging, plugin install support, and pbutils init/version.
- **Important symbols/config:** codec-utils families (AAC/H264/H265/H266/VP9/VPX/AV1/Opus/MPEG4), encoding list APIs, missing-plugin message helpers, `PbUtilsInit`, `PluginsBaseVersion*`.
- **Dependencies:** Extensive `gstpbutils` C exports; `Gst.Caps/Buffer/Message/TagList`; GLib string/list marshalling.
- **Integration role:** Convenience entry point for non-object utility calls across discovery, negotiation, install, and codec metadata tasks.
- **Risks:** Very high marshalling surface area (arrays/out params/ownership); API availability depends on runtime pbutils version; mistakes here are process-fatal.
- **Study notes:** Treat as thin P/Invoke layer; add higher-level wrappers/tests around critical calls rather than calling raw methods directly.

### `Gst.PbUtilsSharp.AudioVisualizerShaderFuncNative.cs`
- **Purpose:** Internal managed↔native bridge for `AudioVisualizerShaderFunc` delegate.
- **Important symbols/config:** native delegate type, `Invoker` converting managed callback to native function pointer, `Wrapper` converting native callback to managed delegate with optional GC pinning.
- **Dependencies:** `GLib.DestroyNotify`, `GCHandle`, `VideoFrame` marshalling helpers.
- **Integration role:** Enables callbacks crossing boundary safely-ish for shader function hooks.
- **Risks:** Finalizer-based notify timing is nondeterministic; improper `PersistUntilCalled` use can leak or collect too early.
- **Study notes:** Callback lifetime policy is critical; verify one-shot vs persistent callback registration paths.

### `Gst.PbUtilsSharp.InstallPluginsResultFuncNative.cs`
- **Purpose:** Internal bridge for install-plugin result callback delegates.
- **Important symbols/config:** `InstallPluginsResultFuncNative`, `Invoker`, `Wrapper`, enum int conversion.
- **Dependencies:** `InstallPluginsReturn`, `GLib.DestroyNotify`, GCHandle.
- **Integration role:** Adapts async plugin install completion callbacks from C to managed.
- **Risks:** Same lifecycle/finalizer concerns as other wrapper; unmanaged `user_data` correctness depends on caller.
- **Study notes:** Confirm whether callback can fire multiple times before enabling `PersistUntilCalled`.

### `InstallPluginsContext.cs`
- **Purpose:** Struct binding for plugin installer context options.
- **Important symbols/config:** factory `New()`, setters `ConfirmSearch`, `DesktopId`, `StartupNotificationId`, `Xid`, value conversion operators for `GLib.Value`.
- **Dependencies:** `gst_install_plugins_context_*`, struct marshalling.
- **Integration role:** Carries UI/session context hints to plugin installation backend.
- **Risks:** `Equals` always returns `true` and hash is type-only, so value semantics are effectively broken; setter pattern alloc/free per write is expensive and fragile.
- **Study notes:** Avoid using this struct as dictionary key or for equality checks; treat as mutable native-handle snapshot helper.

### `InstallPluginsResultFunc.cs`
- **Purpose:** Public delegate for plugin install completion.
- **Important symbols/config:** `InstallPluginsResultFunc(InstallPluginsReturn result)`.
- **Dependencies:** `InstallPluginsReturn` enum.
- **Integration role:** User-facing callback contract used by native bridge.
- **Risks:** Async callback threading context unspecified.
- **Study notes:** Marshal callback to app/UI thread explicitly if needed.

### `InstallPluginsReturn.cs`
- **Purpose:** Enum binding for plugin installation outcomes/states.
- **Important symbols/config:** success/failure plus operational states (`StartedOk`, `InstallInProgress`, etc.).
- **Dependencies:** `gst_install_plugins_return_get_type`.
- **Integration role:** Standard status channel for install helpers and callbacks.
- **Risks:** Mixed terminal and non-terminal statuses in one enum can be misinterpreted.
- **Study notes:** Separate handling for immediate-return statuses vs eventual completion statuses.

### `LoadSerializedInfoHandler.cs`
- **Purpose:** Signal delegate/args for discoverer load-serialized-info flow.
- **Important symbols/config:** `LoadSerializedInfoHandler`; args expose `Uri`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Event payload type for loading cached/serialized discoverer info.
- **Risks:** Args only expose URI, so result/error path must come from paired return/vfunc logic.
- **Study notes:** Cross-reference with `Discoverer.OnLoadSerializedInfo`.

### `PbUtilsCapsDescriptionFlags.cs`
- **Purpose:** Flags describing media-category facets represented by caps.
- **Important symbols/config:** `Container`, `Audio`, `Video`, `Image`, `Subtitle`, `Tag`, `Generic`, `Metadata`.
- **Dependencies:** `gst_pb_utils_caps_description_flags_get_type`.
- **Integration role:** Used with `Global.PbUtilsGetCapsDescriptionFlags` for classification.
- **Risks:** Multiple flags can be set; consumers must avoid single-value assumptions.
- **Study notes:** Useful for UI labeling and codec-description routing.

### `SourceSetupHandler.cs`
- **Purpose:** Signal delegate/args for discoverer source setup event.
- **Important symbols/config:** `SourceSetupHandler`; `SourceSetupArgs.Source` (`Gst.Element`).
- **Dependencies:** `GLib.SignalArgs`, `Gst.Element`.
- **Integration role:** Allows caller customization of source element before discovery processing.
- **Risks:** Mutating source incorrectly can break discovery pipeline behavior.
- **Study notes:** Ideal hook for URI source property tuning (timeouts, headers, auth) before use.

