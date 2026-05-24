# Research: sources/multimedia/alsa-lib/src/pcm/pcm_rate_linear.c

Source group: `group-022903-24b98295845d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-lib/src/pcm/pcm_rate.c`
- **Purpose:** Core ALSA PCM rate-conversion plugin wrapper. Negotiates hw/sw params with a slave PCM, loads a converter backend, manages mmap period commit/grab, and translates pointers/delay/status across different sample rates.
- **Important symbols/configuration:** `snd_pcm_rate_t`; hw refine helpers (`*_cprepare/*_schange`); format selection (`choose_preferred_format`, `get_best_format`); conversion path (`do_convert`, `src_buf`/`dst_buf`, `src_conv_idx`/`dst_conv_idx`); start deferral (`start_pending`, `trigger_tstamp`); plugin loading (`rate_open_func`, `default_rate_plugins`), protocol fallback (`SND_PCM_RATE_PLUGIN_VERSION_OLD`).
- **Dependencies:** `pcm_local.h`, `pcm_plugin.h`, `pcm_rate.h`, `plugin_ops.h`; generic slave helpers (`snd_pcm_hw_refine_slave`, `snd_pcm_hw_params_slave`); dynamic loader cache (`snd_dlobj_cache_get/put`) in PIC builds.
- **Integration role:** Acts as the “policy/transport” layer around converter implementations (`snd_pcm_rate_ops_t`), including the built-in linear converter and optional external modules (e.g., speexrate).
- **Risks:** Pointer/accounting complexity around period boundaries and wrap (`last_commit_ptr`, `last_slave_hw_ptr`); partial commit/rewind paths are subtle; format-sync negotiation can fail depending on backend masks; deferred `start` can create state surprises if callers assume immediate slave start.
- **Study notes:** Track playback flow through `snd_pcm_rate_sync_playback_area` + `snd_pcm_rate_commit_area`; capture flow through `snd_pcm_rate_avail_update_capture` + `snd_pcm_rate_grab_next_period`; startup/config flow through `_snd_pcm_rate_open` and `snd_pcm_rate_open`.

### `sources/multimedia/alsa-lib/src/pcm/pcm_rate_linear.c`
- **Purpose:** Built-in linear interpolation SRC backend used by `pcm_rate`.
- **Important symbols/configuration:** `struct rate_linear`; fixed-point ratio constants `LINEAR_DIV_SHIFT`/`LINEAR_DIV`; frame mapping (`input_frames`, `output_frames`); converters (`linear_expand[_s16]`, `linear_shrink[_s16]`); period-fit tuning (`linear_adjust_pitch`).
- **Dependencies:** Uses `plugin_ops.h` computed-goto get/put helpers for format conversion to/from S16 working domain.
- **Integration role:** Provides `snd_pcm_rate_ops_t linear_ops` and `SND_PCM_RATE_PLUGIN_ENTRY(linear)` for static/dynamic plugin dispatch.
- **Risks:** Fixed-point/rounding behavior can drift if period alignment is poor; `linear_adjust_pitch` can fail with `-EIO` on inconsistent period mapping; interpolation quality is basic (not high-fidelity SRC).
- **Study notes:** Compare generic vs `_s16` fast paths; inspect `pitch`/`pitch_shift` math for large rate ratios.

### `sources/multimedia/alsa-lib/src/pcm/pcm_route.c`
- **Purpose:** Channel routing + per-route gain plugin (matrix mix/downmix/upmix).
- **Important symbols/configuration:** `snd_pcm_route_t`, `snd_pcm_route_params_t`, destination entries `snd_pcm_route_ttable_dst_t`; conversion kernels (`snd_pcm_route_convert1_zero/one/many`); route table loaders (`_snd_pcm_route_determine_ttable`, `_snd_pcm_route_load_ttable`); channel-map parsing/matching (`determine_chmap`, `find_matching_chmap`, `strtochannel`).
- **Dependencies:** `plugin_ops.h` for sample get/put/convert paths, optional float accumulation via `SND_PCM_PLUGIN_ROUTE_FLOAT`, chmap APIs.
- **Integration role:** PCM plugin layer that preserves timing/rate but rewires channels and applies attenuation before passing to slave.
- **Risks:** Complex config parsing and channel-name resolution can fail late; matrix attenuation/clipping behavior depends on integer-vs-float build path; dynamic allocation of per-destination sources has multiple failure branches to audit.
- **Study notes:** Review how `route_load_ttable` maps client/slave direction by stream type; verify chmap override behavior in `_snd_pcm_route_open`.

### `sources/multimedia/alsa-lib/src/pcm/pcm_share.c`
- **Purpose:** Multi-client channel-sharing PCM over one slave PCM, with exclusive channel bindings (no mixing).
- **Important symbols/configuration:** global slave registry `snd_pcm_share_slaves`; per-slave state `snd_pcm_share_slave_t` (counts, thread, mutex/cond, safety/silence thresholds); per-client state `snd_pcm_share_t`; scheduler/update core (`_snd_pcm_share_missing`, `_snd_pcm_share_slave_forward`, background `snd_pcm_share_thread`).
- **Dependencies:** pthreads, poll/pipe/socketpair signaling, ALSA mmap pointer model.
- **Integration role:** Coordinates multiple logical PCMs on one device instance while preserving per-client buffer semantics and polling readiness.
- **Risks:** High concurrency complexity (global + per-slave locks, thread wakeups); several state transitions (`RUNNING/DRAINING/XRUN`) are fragile; comment notes an “ugly hack” allocation in slave creation, hinting technical debt; rewind/forward behavior is subtle for late joiners.
- **Study notes:** Audit lock ordering (`snd_pcm_share_slaves_mutex` then `slave->mutex`); trace open/close lifecycle and running/prepared counters for imbalance bugs.

### `sources/multimedia/alsa-lib/src/pcm/pcm_shm.c`
- **Purpose:** Shared-memory PCM client talking to `aserver` via socket control channel + shared control/data pointers.
- **Important symbols/configuration:** `snd_pcm_shm_t { socket, ctrl }`; command transport helpers (`snd_pcm_shm_action*`); dynamic rbptr remap (`snd_pcm_shm_new_rbptr` with fd+mmap path); open handshake (`snd_pcm_shm_open`) using `snd_client_open_request/answer`.
- **Dependencies:** SysV SHM (`shmat/shmdt`), Unix sockets/fd passing, `aserver.h` protocol structures, mmap.
- **Integration role:** Remote PCM transport plugin exposing standard PCM ops while forwarding ioctls/commands to server.
- **Risks:** Protocol coupling is strict; many operations return `-EBADFD` on command desync; fd/shm lifetime management is error-prone; `htimestamp` unimplemented (`-EIO`); nonblock behavior is mostly stubbed.
- **Study notes:** Focus on control flow `ctrl->cmd` write/read/ack pattern and rebind logic for changed hw/appl pointers.

### `sources/multimedia/alsa-lib/src/pcm/pcm_simple.c`
- **Purpose:** “Simple PCM” helper API (`snd_spcm_*`) to quickly configure common hw/sw params.
- **Important symbols/configuration:** latency presets (`set_buffer_time`); common hw setup (`set_hw_params`); sw setup (`set_sw_params` with XRUN stop/ignore); duplex init (`snd_spcm_init_duplex`) with strict/liberal compatibility mode.
- **Dependencies:** Core ALSA hw/sw params APIs only.
- **Integration role:** Convenience layer for applications; not a PCM plugin wrapper itself.
- **Risks:** Duplex strict mode fails if negotiated period/buffer differ; uses assertions for input bounds (debug-time only); API comments warn interface may be unstable.
- **Study notes:** Useful for understanding canonical ALSA init sequencing and threshold defaults.

### `sources/multimedia/alsa-lib/src/pcm/pcm_softvol.c`
- **Purpose:** Software volume attenuation plugin with optional user control element creation and dB curve mapping.
- **Important symbols/configuration:** `snd_pcm_softvol_t`; scaling constants (`VOL_SCALE_SHIFT`, preset dB table); sample scaling helpers (`MULTI_DIV_*`); conversion macros for S16/S24/S32; control setup (`softvol_load_control`, `_snd_pcm_parse_control_id`, TLV write).
- **Dependencies:** ALSA control API (`snd_ctl_*`), TLV dB metadata (`sound/tlv.h`), plugin framework (`snd_pcm_plugin_t`).
- **Integration role:** Inserts gain stage in PCM pipeline; can no-op/pass-through if matching hardware control already exists.
- **Risks:** Frequent control reads per transfer (`get_current_volume`) add overhead; supports limited formats only; macro-heavy conversion paths are hard to audit; custom dB table generation unavailable under `HAVE_SOFT_FLOAT` constraints.
- **Study notes:** Check stereo channel mapping assumptions in docs/code (`count=2` behavior across multichannel layouts).

### `sources/multimedia/alsa-lib/src/pcm/pcm_symbols.c`
- **Purpose:** Static-link symbol registry for PCM modules when not building PIC.
- **Important symbols/configuration:** extern `_snd_module_pcm_*` anchors; `snd_pcm_open_objects[]`; `snd_pcm_open_symbols()` accessor.
- **Dependencies:** `pcm_symbols_list.c` include-driven list composition.
- **Integration role:** Enables module discovery/registration in static builds.
- **Risks:** List drift between declared externs and included symbol list can break module availability at runtime.
- **Study notes:** Cross-check with build-time generated `pcm_symbols_list.c` and module source anchors.

### `sources/multimedia/alsa-lib/src/pcm/plugin_ops.h`
- **Purpose:** Central macro/computed-goto operator table for fast PCM sample format conversions, get/put helpers, and float/int normalization paths.
- **Important symbols/configuration:** sign-extension helpers (`sx20/sx24/sx24s`); triple-byte accessors; large label tables (`conv_labels`, `get16_labels`, `put16_labels`, `get32_labels`, `put32_labels`, float variants); endian/sign-toggle conversion kernels.
- **Dependencies:** Compiler support for labels-as-values (GCC extension style), byte-swap helpers, compile-time endianness macros.
- **Integration role:** Shared low-level engine used by multiple plugins (`rate_linear`, `route`, etc.) to avoid per-sample branchy conversion logic.
- **Risks:** Extremely macro-dense and non-portable style; correctness depends on index generation consistency across callers; hard to debug and easy to break with format enum/index changes.
- **Study notes:** Treat as generated-like primitive layer: verify index functions (`snd_pcm_linear_*_index`) against label table ordering before modifying conversion behavior.

