# Research: sources/base-system/bluez/profiles/audio/a2dp.c

## Purpose
Primary BlueZ A2DP profile implementation for BR/EDR audio: manages AVDTP sessions/channels, local/remote SEP registration, endpoint negotiation (discover/select/config/open/reconfigure), stream lifecycle (resume/suspend/abort), D-Bus remote endpoint exposure, and plugin/profile integration for sink/source roles.

## Important symbols and config
- Global timing/config constants:
  - `SUSPEND_TIMEOUT` (5s auto-suspend window for unlocked streams).
  - `AVDTP_PSM` 25.
- Main runtime structures:
  - `a2dp_server` (per-adapter state, local SEP pool, channels, SDP record handles).
  - `a2dp_channel` (per-device session + remote SEP cache + authorization/io state).
  - `a2dp_sep` (local endpoint descriptor wrapping registered AVDTP SEP + endpoint callbacks).
  - `a2dp_stream` (session-bound stream state: lock/suspend/start flags/timer).
  - `a2dp_setup` + `a2dp_setup_cb` (async setup transaction and callback fanout).
  - `a2dp_remote_sep` (remote SEP + D-Bus object path + cache provenance flag).
- Error mapping:
  - `config_errors[]` and `a2dp_parse_config_error()` map D-Bus A2DP errors to codec config error codes.
- Core event handlers:
  - AVDTP indication/confirmation tables `endpoint_ind` and `cfm` cover set/get config, open/start/suspend/close/abort/reconfigure/delay_report.
- Remote SEP D-Bus exposure:
  - Registers `org.bluez.MediaEndpoint1` objects per remote SEP with `SetConfiguration` method and properties `UUID`, `Codec`, `Capabilities`, `Device`, `DelayReporting`.
- Cache persistence:
  - Stores remote endpoint capabilities and `LastUsed` SEP pair in adapter storage keyfiles under `cache/<device>`.

## Dependencies
- BlueZ subsystems: adapter/device/profile/service/media/sink/source/SDP/AVDTP/authorization.
- GLib, D-Bus, BTIO, BlueZ shared queue/timeout/util helpers.
- Codec definitions from `a2dp-codecs.h`.

## Integration role
Central coordinator between:
- AVDTP protocol engine (`avdtp.*`),
- media endpoint implementations (`struct a2dp_endpoint` callbacks),
- sink/source service layers,
- and D-Bus representation of remote endpoints.
It owns the sequencing and error handling for setup transactions used by policy and media control paths.

## Risks and edge cases
- High async complexity: many state callbacks mutate shared `a2dp_setup`; misuse of refs or missed finalize path can leak/strand callbacks.
- Remote SEP cache invalidation is heuristic (`from_cache` + config failure). Stale cache can still affect initial selection until invalidation occurs.
- Reconfigure flow closes existing streams and later re-applies config; race windows exist if disconnect/abort arrives mid-transition.
- `a2dp_remove_sep` defers full removal when locked streams exist; callers must unlock to complete cleanup.
- Transport accept path (`confirm_cb`) multiplexes control vs media transport channels and depends on accurate setup/session correlation.

## Study notes
- Trace setup lifecycle via: `a2dp_setup_get` -> setup callbacks -> `finalize_*` helpers.
- For config issues, inspect: `endpoint_match_codec_ind`, `endpoint_setconf_ind`, `setconf_cfm`, `a2dp_config`.
- For auto-suspend or resume anomalies, inspect `start_ind`, `suspend_ind/cfm`, `a2dp_sep_lock/unlock`, and timeout logic.
- For endpoint selection preferences, inspect `a2dp_select_eps` and `LastUsed` cache interactions.
