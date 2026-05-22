# Research: sources/base-system/bluez/profiles/audio/a2dp.h

## Purpose
Public interface for BlueZ A2DP profile coordination: SEP registration, discovery/selection/configuration flow, stream control, and lock/state helpers used by sink/source/media modules.

## Important symbols and config
- Opaque types: `struct a2dp_sep`, `struct a2dp_setup`.
- Endpoint callback vtable `struct a2dp_endpoint`:
  - Name/path resolution, capability export, config selection, config apply/clear, and delay report hook.
- Async callback typedefs:
  - `a2dp_discover_cb_t`, `a2dp_select_cb_t`, `a2dp_config_cb_t`, `a2dp_stream_cb_t`.
- Core APIs:
  - SEP lifecycle: `a2dp_add_sep`, `a2dp_remove_sep`.
  - Negotiation: `a2dp_discover`, `a2dp_select_capabilities`, `a2dp_config`.
  - Runtime control: `a2dp_resume`, `a2dp_suspend`, `a2dp_cancel`.
  - Locking and introspection: `a2dp_sep_lock/unlock`, `a2dp_sep_get_stream`, `a2dp_setup_get_device`, `a2dp_setup_remote_path`, `a2dp_avdtp_get`.
- Error code enum `a2dp_error_codes` mirrors A2DP media codec/delay/content-protection configuration errors.
- Utility: `a2dp_parse_config_error(const char *error_name)` maps D-Bus error strings to AVDTP error IDs.

## Dependencies
- Depends on BlueZ core + AVDTP types (`struct avdtp`, `struct avdtp_stream`, `struct btd_adapter`, `struct btd_device`) and GLib list/boolean types.
- Implemented mainly by `profiles/audio/a2dp.c`.

## Integration role
Defines the contract between:
- A2DP transport/session orchestration (`a2dp.c`), and
- endpoint providers/consumers (media endpoints, sink/source services, policy).
It is the integration seam for codec endpoint plugins and session control logic.

## Risks and edge cases
- API is strongly async; callers must handle callbacks possibly returning errors from deferred state transitions.
- Lock/unlock behavior directly influences auto-suspend decisions in implementation; misuse can cause streams to persist or be torn down unexpectedly.
- Error code mapping assumes canonical `org.bluez.Error.A2DP.*` naming.

## Study notes
- Read this header together with `a2dp.c` state callbacks to understand when `config_cb` vs `resume_cb`/`suspend_cb` fire.
- `a2dp_setup_remote_path` is useful for UI/policy components correlating setup attempts with remote SEP object paths.
