# Research: sources/multimedia/pipewire/src/modules/module-adapter/adapter.h

Source group: `group-025625-55a0e30862a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [adapter.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/src/modules/module-adapter/adapter.c)

- **Purpose**
  - Builds a PipeWire “adapter” `pw_impl_node` around an existing SPA `follower` node, auto-selecting audio/video adapt factories and wiring metadata/properties.
  - Exposes optional per-adapter user data storage (`sizeof(struct node) + user_data_size`).

- **Important symbols/configuration**
  - `struct node`: adapter private state (`context`, wrapped `node`, `follower`, direction, media type/subtype, properties, listener hook, optional `user_data`).
  - `find_format(...)`: enumerates `SPA_PARAM_EnumFormat` on port `0` (input or output depending on chosen direction), parses media type/subtype.
  - `info_data` + `node_info_events`: collects node/port info (`n_input_ports`, `n_output_ports`, max ports, merged props) via SPA node listener callbacks.
  - `pw_adapter_new(...)`:
    - Detects direction from follower port counts.
    - Copies `PW_KEY_NODE_ID` to `PW_KEY_NODE_SESSION`.
    - Ensures default `PW_KEY_PORT_GROUP=stream.0` if unset.
    - For audio: sets `audio.adapt.follower`, `SPA_KEY_LIBRARY_NAME=audioconvert/libspa-audioconvert`, default media class `Audio/Sink|Source`, factory `SPA_NAME_AUDIO_ADAPT`.
    - For video: analogous video properties/library/factory.
    - Loads SPA node via `pw_spa_node_load(..., PW_SPA_NODE_FLAG_ACTIVATE | PW_SPA_NODE_FLAG_NO_REGISTER, ...)`.
  - `node_free(...)`: removes node listener and frees stored properties.
  - `pw_adapter_get_user_data(...)`: returns optional private tail block.

- **Dependencies**
  - SPA node/param/type APIs: `spa_node_*`, `spa_format_parse`, media type constants, type debug names.
  - PipeWire impl/SPA bridge: `pw_impl_node`, `pw_spa_node_load`, `pw_spa_node_get_user_data`, properties/logging APIs.
  - Adapt plugin names from SPA (`SPA_NAME_AUDIO_ADAPT`, `SPA_NAME_VIDEO_ADAPT`) and convert libraries.

- **Integration role**
  - Acts as a runtime bridge from arbitrary follower SPA nodes to standardized adapt nodes, with automatic media-class and conversion plugin selection.
  - Used where PipeWire needs a managed `pw_impl_node` wrapper while preserving follower linkage via properties.

- **Risks / edge cases**
  - Direction detection is simplistic: chooses output if any output ports exist; nodes with both directions may be misclassified.
  - `find_format` only checks port `0`; multi-port nodes with heterogeneous formats are not handled here.
  - Listener is added then immediately removed after `spa_node_add_listener`; relies on immediate/cached callback behavior for counts/info.
  - Unsupported media types return `-ENOTSUP`; no extensibility path in this file for other media families.
  - Follower pointer is passed via string property (`pointer:%p`), coupling behavior to downstream parser expectations.

- **Study notes**
  - Trace call sites of `pw_adapter_new` to see who supplies/owns `props` and how lifetime is expected.
  - Verify adapt factories’ expected properties (`audio.adapt.follower` / `video.adapt.follower`) in corresponding SPA plugin sources.
  - Check whether any code reads `struct node.media_subtype`; currently captured but not used in this snippet.
  - `struct buffer` is defined here but unused in this excerpt; likely leftover/shared pattern worth confirming.

## [adapter.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/src/modules/module-adapter/adapter.h)

- **Purpose**
  - Public header for adapter creation/access helpers in module-adapter.

- **Important symbols/configuration**
  - `ADAPTER_USAGE`: minimal usage key fragment (`PW_KEY_NODE_NAME=<string>`).
  - API:
    - `pw_adapter_new(struct pw_context*, struct spa_node* follower, struct pw_properties*, size_t user_data_size)`
    - `pw_adapter_get_user_data(struct pw_impl_node*)`
  - C++ compatibility guards (`extern "C"`).

- **Dependencies**
  - `#include <pipewire/impl.h>` for `pw_context`, `pw_impl_node`, `pw_properties`, `spa_node` type visibility (through PipeWire headers).

- **Integration role**
  - Stable interface boundary between adapter implementation and other module/core code that needs to instantiate adapters.

- **Risks / notes**
  - Ownership semantics are implicit in header; implementation frees `properties` on failure and retains for node lifetime on success, so callers must follow implementation contract.
  - `ADAPTER_USAGE` is terse; practical required/optional properties are defined behaviorally in `adapter.c`, not fully documented here.

