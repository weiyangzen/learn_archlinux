# Research: sources/multimedia/alsa-lib/src/pcm/pcm_ext_parm.h

Source group: `group-022900-039598c681b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-lib/src/pcm/pcm_dshare.c`
- **Purpose:** Direct playback-channel sharing plugin (`dshare`) that lets multiple clients write into shared playback channels backed by a shared-memory + semaphore + optional server model.
- **Important symbols/config:** `STATE_RUN_PENDING`; data movers `share_areas()`/`snd_pcm_dshare_sync_area()`; pointer sync `snd_pcm_dshare_sync_ptr0()`/`snd_pcm_dshare_sync_ptr()`; lifecycle `snd_pcm_dshare_open()` and `_snd_pcm_dshare_open()`; channel ownership mask `shmptr->u.dshare.chn_mask`; config knobs `ipc_*`, `bindings`, `slowptr`, `hw_ptr_alignment`, `tstamp_type`.
- **Dependencies:** heavy reuse of `pcm_direct.*` helpers (IPC, timer queue, slave setup, xrun checks), mmap area helpers, timer API, shared-memory/semaphore syscalls.
- **Integration role:** playback-side sibling of `dmix/dsnoop`; wraps a `hw` slave PCM, exports ALSA ops tables, and enforces per-channel binding exclusivity across clients.
- **Risks:** channel-mask conflicts across clients; subtle state transitions (`RUN_PENDING` vs RUNNING/SETUP/XRUN); possible silence insertion side effects on drop/xrun; boundary math correctness is critical.
- **Study notes:** compare with `dsnoop` for mirrored capture logic; focus on `mmap_commit` + delayed-start behavior and semaphore up/down error paths.

## `sources/multimedia/alsa-lib/src/pcm/pcm_dsnoop.c`
- **Purpose:** Direct capture snooping plugin (`dsnoop`) that fans out one capture stream to multiple clients via shared memory.
- **Important symbols/config:** timestamp stabilizer `snoop_timestamp()`; copier `snoop_areas()`/`snd_pcm_dsnoop_sync_area()`; pointer+xrun handling `snd_pcm_dsnoop_sync_ptr()`; constructors `snd_pcm_dsnoop_open()` / `_snd_pcm_dsnoop_open()`; same config family as dshare (`ipc_*`, `bindings`, `slowptr`, `hw_ptr_alignment`).
- **Dependencies:** `pcm_direct.*` infrastructure, mmap capture helpers, timer, shared IPC primitives, underlying `hw` PCM.
- **Integration role:** capture complement to `dshare/dmix`; provides standard PCM ops while keeping client-local appl/hw pointers synced from shared capture ring.
- **Risks:** overrun detection depends on timely sync; timestamp/hwptr loop can be sensitive under fast-moving hardware pointers; retry path (`-EBADFD` -> first instance) must remain correct.
- **Study notes:** inspect how `avail_max`, `trigger_tstamp`, and `drain` semantics differ from playback plugins.

## `sources/multimedia/alsa-lib/src/pcm/pcm_empty.c`
- **Purpose:** Minimal passthrough plugin (`empty`) that resolves a `slave` config and opens it; no signal/data transformation.
- **Important symbols/config:** `_snd_pcm_empty_open()`; only accepted non-generic field is `slave`.
- **Dependencies:** config parser helpers (`snd_pcm_slave_conf`, `snd_pcm_open_named_slave`).
- **Integration role:** alias/indirection layer in PCM graph construction.
- **Risks:** low; mostly config-validation surface.
- **Study notes:** useful baseline for understanding plugin-open boilerplate.

## `sources/multimedia/alsa-lib/src/pcm/pcm_ext_parm.h`
- **Purpose:** Internal parameter-constraint structure/API for extplug hw-params refinement.
- **Important symbols/config:** `struct snd_ext_parm` (`min/max`, `list`, `active`, `integer`, `keep_link`); `hw_param_mask()` / `hw_param_interval()` helpers; symbol-localization macros (`snd1_*` renames).
- **Dependencies:** ALSA hw-param mask/interval internals.
- **Integration role:** shared private contract between `pcm_extplug.c` internals.
- **Risks:** list ownership/lifetime and ABI visibility if misused outside intended compilation unit.
- **Study notes:** `keep_link` is key for preserving client/slave coupling even with constraints.

## `sources/multimedia/alsa-lib/src/pcm/pcm_extplug.c`
- **Purpose:** External filter-plugin SDK runtime (`snd_pcm_extplug_*`) for third-party conversion plugins.
- **Important symbols/config:** `extplug_priv_t`; constraint APIs (`snd_pcm_extplug_set_param_*`, slave variants, `set_param_link`, `params_reset`); callback bridges (`transfer`, `init`, `hw_params`, `hw_free`, `dump`, chmap callbacks); constructor/destructor `snd_pcm_extplug_create()` / `snd_pcm_extplug_delete()`.
- **Dependencies:** generic PCM plugin framework (`pcm_plugin`), hw-param refine pipeline (`snd_pcm_hw_refine_slave`, `_snd_pcm_hw_params_refine`), internal ext-param refinement helpers from `pcm_ext_parm.h`.
- **Integration role:** stable SDK surface for out-of-tree filter PCM modules loaded as `libasound_module_pcm_*.so`.
- **Risks:** callback contract correctness is on plugin authors; unlinking params can create unsupported conversion matrices if plugin doesn’t implement full format/channel handling.
- **Study notes:** read the documentation block here first when authoring plugins; it defines expected symbol names and lifecycle.

## `sources/multimedia/alsa-lib/src/pcm/pcm_file.c`
- **Purpose:** File PCM plugin that records stream data to file/pipe and can inject capture input from file (`infile`).
- **Important symbols/config:** filename templating (`%r/%c/%b/%f`), `snd_pcm_file_open_output_file()`, WAV header write/fixup (`write_wav_header`, `fixup_wav_header`), ring-buffered staging (`wbuf`/`rbuf`), mmap hooks (`mmap_begin`/`mmap_commit`), parser `_snd_pcm_file_open()`.
- **Dependencies:** generic plugin wrappers (`snd_pcm_generic_*`), file I/O/syscalls, format helpers, mmap area copy helpers.
- **Integration role:** diagnostic/logging and virtual-input tool in ALSA graph; wraps arbitrary slave PCM while duplicating/capturing data side-channel.
- **Risks:** partial writes/pipe failures mapped to `-EIO`; WAV header corruption risk on abrupt termination; mmap capture overwrite guard (`ifmmap_overwritten`) is subtle.
- **Study notes:** verify semantics of `truncate` vs auto-suffixed filename allocation and how rewind/forward update both slave and file buffer state.

## `sources/multimedia/alsa-lib/src/pcm/pcm_generic.c`
- **Purpose:** Shared forwarding implementations for wrapper plugins that delegate most operations to a slave PCM.
- **Important symbols/config:** `snd_pcm_generic_*` family for ops/fast_ops; `snd_pcm_generic_real_htimestamp()`; mmap shadow handling in `snd_pcm_generic_mmap()/munmap()`.
- **Dependencies:** `snd_pcm_generic_t` private struct, core PCM APIs.
- **Integration role:** reduces duplication for plugins like hooks/file/extplug wrappers.
- **Risks:** wrappers relying on mmap shadow must ensure data-safety assumptions hold; forwarding link/unlink only works when slave fast_ops support it.
- **Study notes:** this file defines the “default delegation behavior” many plugins override selectively.

## `sources/multimedia/alsa-lib/src/pcm/pcm_generic.h`
- **Purpose:** declaration header for generic wrapper struct/API plus symbol-localization macros.
- **Important symbols/config:** `snd_pcm_generic_t { slave, close_slave }`; prototypes for all generic ops; `snd1_*` renaming macros.
- **Dependencies:** PCM core types and pollfd declarations.
- **Integration role:** compile-time contract used by multiple plugin implementations.
- **Risks:** mismatch between declared and implemented signatures breaks plugin tables quickly.
- **Study notes:** use with `pcm_generic.c` as canonical template for new wrapper-style plugins.

## `sources/multimedia/alsa-lib/src/pcm/pcm_hooks.c`
- **Purpose:** Hook plugin that executes configured callbacks on PCM lifecycle events (`HW_PARAMS`, `HW_FREE`, `CLOSE`), including dynamically loaded hook installers.
- **Important symbols/config:** hook structures/lists, `snd_pcm_hook_add/remove`, `_snd_pcm_hooks_open()`, `snd_pcm_hook_add_conf()` dynamic loader (`lib`, `install`, `hook_args`), built-in `_snd_pcm_hook_ctl_elems_install()`.
- **Dependencies:** generic wrapper ops, config-definition lookup, dynamic loading (`snd_dlopen/dlsym`), soft-control layer (`snd_sctl_*`), linked-list utilities.
- **Integration role:** policy/side-effect layer around a slave PCM (e.g., auto-set mixer controls while stream active).
- **Risks:** runtime symbol resolution failures; hook ordering and removal constraints; external modules can fail at open-time and abort PCM creation.
- **Study notes:** security/stability posture depends on trusted hook libraries and configuration provenance.

## `sources/multimedia/alsa-lib/src/pcm/pcm_hw.c`
- **Purpose:** Core hardware PCM backend talking directly to kernel ALSA PCM ioctls; handles mmap status/control, sync, hw/sw params, I/O, timers, and chmap controls.
- **Important symbols/config:** `snd_pcm_hw_t`; mmap/sync fallback path via `SNDRV_PCM_IOCTL_SYNC_PTR`; openers `snd_pcm_hw_open_fd()` / `snd_pcm_hw_open()` / `_snd_pcm_hw_open()`; drain behavior (`drain_silence`, `perfect_drain`); dual fast ops (`snd_pcm_hw_fast_ops` + timer variant); old-ioctl compatibility conversions.
- **Dependencies:** kernel PCM ioctl ABI, timer/control subsystems, device-node opens, protocol-version gates.
- **Integration role:** foundational plugin used by higher-level wrappers (`dshare`, `dsnoop`, etc.); authoritative bridge to hardware.
- **Risks:** protocol-version branching complexity; fallback mmap/control sync correctness; nonblock/open-mode interactions; channel-map ctl availability/state constraints.
- **Study notes:** this is the key file for understanding ALSA userspace↔kernel PCM contracts and compatibility handling.

## `sources/multimedia/alsa-lib/src/pcm/pcm_iec958.c`
- **Purpose:** IEC958 subframe conversion plugin between linear PCM and IEC958 32-bit subframes, including HDMI HBR framing mode.
- **Important symbols/config:** `snd_pcm_iec958_t`; parity and subframe composition (`iec958_parity`, `iec958_subframe`); encode/decode paths; hw-refine bridge that constrains format pairings; status/preamble config parsing in `_snd_pcm_iec958_open()`.
- **Dependencies:** plugin conversion framework (`pcm_plugin`), format get/put ops (`plugin_ops.h`), endian helpers, generic wrapper ops.
- **Integration role:** format-conversion stage in PCM chain for S/PDIF/IEC958-capable paths.
- **Risks:** bit-level framing correctness (status/preamble/parity); stream/channel counter behavior in HDMI single-stream mode; potential bug surface in custom forward/rewind counter maintenance.
- **Study notes:** verify counter evolution against 192-frame IEC958 block rules and audit the `forward` path behavior relative to `rewind` implementation.

