# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srt/gstsrtelements.h

Source group: `group-024335-b518ecb2bd00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstsrt-enums.h`
- **Purpose**: Defines public enum types used by SRT elements for connection mode and crypto key length.
- **Important symbols/config**:
  - `GstSRTConnectionMode`: `NONE`, `CALLER`, `LISTENER`, `RENDEZVOUS`.
  - `GstSRTKeyLength`: `NO_KEY/0`, `16`, `24`, `32` (values are byte counts; comments also mention bit sizes).
- **Dependencies**: `gst/gst.h`; consumed by generated enum GTypes (`gstsrt-enumtypes`).
- **Integration role**: Shared ABI/API surface for `srtsrc`/`srtsink` properties (`mode`, `pbkeylen`).
- **Risks**: Comment wording (“bits” vs byte-valued enum constants) can mislead users.
- **Study notes**: Check generated `gstsrt-enumtypes.*` in build output to confirm nick strings accepted from URI query.

## `gstsrt.c`
- **Purpose**: Registers deprecated alias element types (`srtclientsrc`, `srtserversrc`, `srtclientsink`, `srtserversink`) as thin subclasses of modern `GstSRTSrc`/`GstSRTSink`.
- **Important symbols/config**:
  - Guarded by `#ifndef GST_REMOVE_DEPRECATED`.
  - Uses `G_DEFINE_TYPE` + `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(..., srt_element_init(plugin))`.
- **Dependencies**: `gstsrtelements.h`, `gstsrtsrc.h`, `gstsrtsink.h`.
- **Integration role**: Backward compatibility layer; no behavior overrides (empty init/class_init).
- **Risks**: Deprecated elements still shipped unless compile flag removes them; can keep legacy pipelines alive but also prolong API debt.
- **Study notes**: Runtime behavior should match modern elements exactly since classes are aliases with no custom logic.

## `gstsrtelement.c`
- **Purpose**: One-time SRT library integration setup and logging bridge into GStreamer debug system.
- **Important symbols/config**:
  - `srt_element_init(GstPlugin*)` with `g_once_init_enter/leave`.
  - Registers debug categories: `srtobject`, `srtlib`.
  - Installs `srt_setloghandler` and log formatting/level flags (when debug enabled).
- **Dependencies**: `srt/srt.h`, GStreamer debug internals.
- **Integration role**: Central init hook called during element registration (`GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`).
- **Risks**: Log level mapping is lossy (SRT levels collapsed into GST levels); global SRT log handler affects all SRT usage in-process.
- **Study notes**: Useful place to inspect if SRT runtime logs are missing/noisy.

## `gstsrtelements.h`
- **Purpose**: Shared declarations for plugin-wide element registration and init helper.
- **Important symbols/config**:
  - `void srt_element_init (GstPlugin *plugin);`
  - `GST_ELEMENT_REGISTER_DECLARE(...)` for all SRT elements, including deprecated ones.
- **Dependencies**: `gst/gst.h`, optional `config.h`.
- **Integration role**: Common include for plugin init and element compilation units.
- **Risks**: Header guard typo in closing comment (`__GST_SRT_ELEMENT_H__`) is cosmetic only.
- **Study notes**: Registration macros coordinate with corresponding `GST_ELEMENT_REGISTER_DEFINE...` in source files.

## `gstsrtobject.c`
- **Purpose**: Core transport engine shared by `srtsrc`/`srtsink`; manages socket lifecycle, URI parsing, options, I/O, listener callers, auth callbacks, reconnect, and stats.
- **Important symbols/config**:
  - Property IDs (`PROP_URI`, `PROP_MODE`, `PROP_*`) and helper set/get/install functions.
  - `SRTCaller` list model for listener-mode multi-client sink behavior.
  - Constant socket opts (`SRTO_SNDSYN/RCVSYN` nonblocking, `SRTO_TSBPDMODE` enabled, etc.).
  - Dynamic URI/socket option mapping via `srt_options[]`.
  - Connection paths: `gst_srt_object_wait_connect` (listener), `gst_srt_object_connect` (caller/rendezvous).
  - I/O paths: `gst_srt_object_read`, `gst_srt_object_write`, header pre-send, per-caller writes.
  - Recoverability: `auto_reconnect` for caller-mode failures except auth errors.
  - Stats: `gst_srt_object_get_stats()` + per-caller structures.
- **Dependencies**: libsrt API, GIO networking/resolver/cancellable, GStreamer core/base types.
- **Integration role**: Functional heart of plugin; elements delegate almost all network behavior here.
- **Risks**:
  - Concurrency complexity (`GST_OBJECT_LOCK` + `sock_lock` + thread + cancellable) risks race/deadlock regressions.
  - Listener thread does accept/poll loop; error handling can turn into EOS/warnings depending on mode.
  - Uses deprecated `GValueArray` (warnings suppressed), technical debt.
  - URI query parsing is permissive; unknown/invalid values may silently no-op.
  - Stats structure repeats keys like `"send-duration-us"`/`"negotiated-latency-ms"` (later values overwrite earlier).
- **Study notes**:
  - Read this file first for behavior debugging; `srtsrc/sink` are thin wrappers.
  - Pay attention to mode defaults: host present => caller, host absent => listener.
  - Authentication hook path: SRT listen callback emits `caller-connecting`; reject path emits `caller-rejected`.

## `gstsrtobject.h`
- **Purpose**: Public-internal interface and defaults for `GstSRTObject`.
- **Important symbols/config**:
  - Defaults: URI scheme/host/port, mode, `poll-timeout`, latency, msg size, wait-for-connection, auto-reconnect.
  - `struct _GstSRTObject` fields: socket/poll/thread/caller list/synchronization and flags.
  - API: lifecycle (`new/open/close/destroy`), properties, URI, read/write, unlock, stats.
- **Dependencies**: `gstsrt-enums.h`, generated `gstsrt-enumtypes.h`, `gio`, `srt`.
- **Integration role**: Shared contract between core logic and element wrappers.
- **Risks**: Struct is fully exposed in header; tighter coupling across C units can make refactors risky.
- **Study notes**: `listener_task` exists in struct but is unused in shown implementation (potential leftover).

## `gstsrtplugin.c`
- **Purpose**: GStreamer plugin entrypoint; registers SRT elements.
- **Important symbols/config**:
  - `plugin_init`: registers `srtsrc` and `srtsink`, plus deprecated aliases when enabled.
  - `GST_PLUGIN_DEFINE(..., "srt", "transfer data via SRT", ...)`.
- **Dependencies**: `gstsrtelements.h` and registration symbols from element units.
- **Integration role**: Final plugin module glue loaded by GStreamer registry.
- **Risks**: `ret |= ...` pattern means partial registration failures still accumulate truthy result; conventional in gst plugins but can obscure which element failed.
- **Study notes**: Check this first when plugin appears loaded but elements missing.

## `gstsrtsink.c`
- **Purpose**: `srtsink` element implementation (`GstBaseSink`) for sending buffers over SRT.
- **Important symbols/config**:
  - Lifecycle hooks: `start/stop/render/unlock/unlock_stop/set_caps`.
  - Signal API: `caller-added`, `caller-removed`, `caller-rejected`, `caller-connecting`.
  - Default auth policy accepts all; accumulator stops on first FALSE.
  - Streamheader extraction from caps (`streamheader` buffer or array), sent once per connection/caller.
  - URI handler implementation for `srt://`.
- **Dependencies**: `gstsrtobject` for all transport operations; GStreamer base sink APIs.
- **Integration role**: Sink-facing adapter around `GstSRTObject`; handles buffer mapping and flow returns.
- **Risks**:
  - Header dedup logic compares payloads each render when header flag seen; subtle if upstream mutates header buffers.
  - In listener mode, per-caller failures drop that caller silently with warning (expected but operationally important).
  - Authentication callbacks run on accept path; app signal handler correctness matters for security.
- **Study notes**: For sink-side disconnect/reconnect issues, trace `gst_srt_object_write*` plus this file’s `render` error mapping.

## `gstsrtsink.h`
- **Purpose**: Type/class declaration for `GstSRTSink`.
- **Important symbols/config**:
  - Instance fields: `headers`, `headers_sent`, `srtobject`.
  - Class virtuals for caller signals/callbacks.
  - Standard GObject type macros.
- **Dependencies**: GStreamer base sink, GIO socket address, `gstsrtobject.h`.
- **Integration role**: ABI for sink element and subclassing/signal hookup.
- **Risks**: Legacy type macros (`G_TYPE_INSTANCE_GET_CLASS`) reflect older style; not a runtime bug, but modernization debt.
- **Study notes**: Signals’ C signatures here should match `g_signal_new` declarations in `.c`.

## `gstsrtsrc.c`
- **Purpose**: `srtsrc` element implementation (`GstPushSrc`) for receiving SRT packets.
- **Important symbols/config**:
  - Lifecycle hooks: `start/stop/fill/unlock/unlock_stop/query`.
  - `fill` performs read via `gst_srt_object_read`, sets DISCONT by packet-seq gap, computes timestamp from clock minus SRT delay.
  - Supports `keep-listening` property: reconnect listener after disconnect and post `"connection-removed"` element message.
  - Signal API mirrors sink: caller add/remove/reject/connecting.
  - URI handler implementation for `srt://`.
- **Dependencies**: `gstsrtobject`, GStreamer pushsrc/basesrc APIs, libsrt msgctrl fields.
- **Integration role**: Source-facing adapter around core object; converts socket reads into `GstBuffer` flow semantics.
- **Risks**:
  - Timestamp derivation depends on `mctrl.srctime` and clock source; skew or negative delays are clamped, potentially masking timing issues.
  - On zero-length read path, stop/start loop under `keep-listening` can create repeated reconnect churn.
  - Error path in `start` uses `error->message` directly (assumes non-NULL on failure).
- **Study notes**: Latency query response comes from `srtobject->parameters["latency"]`; tune here for pipeline scheduling behavior.

## `gstsrtsrc.h`
- **Purpose**: Type/class declaration for `GstSRTSrc`.
- **Important symbols/config**:
  - Instance fields: optional `caps`, `srtobject`, `next_pktseq`, `keep_listening`.
  - Class virtuals for caller-related signals/callback.
- **Dependencies**: GStreamer pushsrc, GIO, `gstsrtobject.h`.
- **Integration role**: ABI surface for source element behavior extension and signal handlers.
- **Risks**: `caps` field exists but is not exercised in shown source, suggesting unused state.
- **Study notes**: Packet continuity logic state (`next_pktseq`) lives here, not in shared object.

## `meson.build`
- **Purpose**: Build definition for SRT plugin in `gst-plugins-bad`.
- **Important symbols/config**:
  - Source/header lists and doc source aggregation for plugin metadata.
  - Feature option gate: `get_option('srt')`.
  - Dependency resolution: `dependency('srt', version: '>=1.3.0')`, fallback `find_library('srt')` when header symbol exists.
  - Enum codegen: `gnome.mkenums_simple('gstsrt-enumtypes', sources: ['gstsrt-enums.h'])`.
  - Builds shared plugin library `gstsrt` with deps `[gstbase_dep, gio_dep, srt_dep]`.
- **Dependencies**: Meson, GNOME mkenums, libsrt, gstbase, gio.
- **Integration role**: Controls whether SRT plugin is compiled/installed and ensures enum GType glue exists.
- **Risks**:
  - Fallback `find_library('srt')` may bypass strict pkg-config metadata (possible ABI/config mismatch).
  - If `srt` option enabled and dep missing, hard error stops build (intended).
- **Study notes**: Generated `gstsrt-enumtypes` is critical for property enum parsing and should be present in compile outputs.

