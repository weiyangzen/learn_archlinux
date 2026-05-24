## CHUNK Notes — `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (`chunk-ecfafc66fb74-00009-of-00015`)

### Purpose
This chunk is GIR metadata (not implementation) defining a large part of GStreamer core API surface for introspection/bindings.  
It focuses on stream graph wiring and runtime control: `GstPad`, `GstPadTemplate`, parsing (`GstParseContext`), `GstPipeline`, plugin system (`GstPlugin` / `GstPluginFeature`), polling (`GstPoll`), and presets (`GstPreset`).

### Important Symbols / Configuration
- `GstPad`:
  - Lifecycle and linkage: `unlink`, `set_unlink_function_full`, `linked/unlinked` signals.
  - Streaming/task controls: `start_task`, `stop_task` (deadlock warning if called from task callback).
  - Capability/event behavior: `use_fixed_caps`, `store_sticky_event`, `sticky_events_foreach`.
  - Rich callback contracts: activate, chain, event, query, getrange, internal-link iterator.
  - Flags/enums: `PadFlags`, `PadLinkCheck`, `PadLinkReturn`, `PadMode`, `PadDirection`, `PadPresence`.
- Probing:
  - `PadProbeInfo` plus typed accessors/mutators (`get_*`, `set_*`, many `Since: 1.28`).
  - `PadProbeType` and `PadProbeReturn` define blocking/data/query/event probe behavior.
- `GstPadTemplate`:
  - Constructors (`new`, `new_with_gtype`, static-template conversion).
  - Capability/documentation caps APIs and `pad-created` signal.
  - Construct-only properties: `caps`, `direction`, `presence`, `name-template`, optional `gtype`.
- Parsing:
  - `GstParseContext`, `ParseError`, `ParseFlags` (including fatal mode and bin placement behavior).
- `GstPipeline`:
  - Clock policy (`auto_clock`, `use_clock`, `set_clock`), bus handling (`get_bus`, `auto-flush-bus`), delay/latency controls.
  - Newer runtime introspection (`is_live`, `get_configured_latency` in newer versions).
- Plugins:
  - Dynamic/static registration (`register_static`, `register_static_full`), loading (`load`, `load_file`, `load_by_name`).
  - Dependency tracking (`add_dependency*`) and status message APIs (`add_status_*`, `get_status_*`).
  - Descriptor and errors: `PluginDesc`, `PluginError`, `PluginDependencyFlags`, `PluginFlags`.
- Plugin features:
  - Ranking (`set_rank`, `rank_compare_func`) and version checks (`check_version` behavior note changed since 1.24).
- Polling:
  - `GstPoll` / `GstPollFD` for FD monitoring, controllable waits, timer poll objects, read/write control channel.
- Presets:
  - `GstPreset` interface CRUD + metadata + property-level APIs (including alternatives in keys, `Since: 1.30`).

### Dependencies
- Heavy reliance on GLib/GObject introspection model:
  - `GType`, `GParamSpec`, `GValue`, `GDestroyNotify`, `GQuark`, `GList`, `GRecMutex`, `GPollFD`, etc.
- Cross-links to core Gst types:
  - `GstBuffer`, `GstBufferList`, `GstEvent`, `GstQuery`, `GstCaps`, `GstClock`, `GstBus`, `GstElement`, `GstBin`, `GstStructure`, `GstIterator`.

### Integration Role
- Serves as canonical ABI/introspection contract for bindings (Python/JS/Rust GI-style consumers) and tooling/docs generation.
- Encodes ownership (`transfer-ownership`), nullability, callback scope/closure, signal signatures, and version gating needed for safe FFI.
- Connects low-level pad dataflow mechanics with top-level pipeline and plugin management APIs.

### Risks / Pitfalls
- Concurrency/locking:
  - Pad unlink callbacks run under pad lock; calling unsafe pad APIs there can deadlock/re-enter badly.
  - `gst_pad_stop_task()` warning about deadlock from within task function.
  - `GstPoll.wait()` single-thread restriction for non-timer poll objects.
- Ownership/refcount correctness:
  - Many APIs transfer full ownership (`Buffer`, `Event`, `Structure`, arrays); misuse can leak or UAF.
- Behavior flags misuse:
  - Disabling pad link checks can hide hierarchy/caps incompatibilities.
  - Wrong `PadFlags`/probe return usage can stall or silently drop flow.
- Pipeline runtime tuning:
  - Incorrect fixed latency/delay may break playback.
  - Disabling auto bus flush requires strict message draining to avoid leaks.
- Plugin registration/loading:
  - License/version/name/dependency mismatches produce load/registry failures.
- Platform caveats:
  - Some `GstPoll` PRI paths are not implemented on Windows.

### Study Notes
- Treat this chunk as interface contract; verify semantics in referenced C sources (`gstpad.c/.h`, `gstpipeline.c/.h`, etc.) when implementing behavior.
- Build a quick matrix by domain:
  - Pad dataflow callbacks + ownership
  - Pipeline clock/bus/latency policy
  - Plugin lifecycle + dependency re-scan triggers
  - Poll threading constraints
  - Preset storage precedence and property alternative keys
- Watch `version=` markers (`1.6`, `1.14`, `1.18`, `1.24`, `1.28`, `1.30`) for compatibility-sensitive code paths.
