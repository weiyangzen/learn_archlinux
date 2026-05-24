# Research: sources/multimedia/alsa-lib/src/pcm/pcm_dmix_generic.c

Source group: `group-022899-61934e4a46b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-lib/src/pcm/Makefile.am`
- **Purpose:** Automake recipe for building `libpcm.la` and selecting PCM plugin source files.
- **Key symbols/config:** `BUILD_PCM_PLUGIN_*` conditionals gate plugin compilation; `pcm_direct.c` is included if any of `DMIX/DSHARE/DSNOOP` are enabled.
- **Dependencies:** ALSA top-level include path via `AM_CPPFLAGS=-I$(top_srcdir)/include`; optional `scopes` dist subdir.
- **Integration role:** Central build matrix for PCM core + plugin features in one libtool archive.
- **Risks:** Feature-flag combinations can silently change ABI/behavior; duplicated conditional logic (e.g., `pcm_direct.c`) is easy to desync.
- **Study notes:** Track configure-time options first when debugging “missing plugin” runtime errors.

### `sources/multimedia/alsa-lib/src/pcm/interval.c`
- **Purpose:** Interval arithmetic/refinement engine used by PCM hw-params constraint solving.
- **Key symbols/config:** `snd_interval_refine*`, arithmetic ops (`add/sub/mul/div/muldiv*`), boundary helpers (`boundary_sub`, `boundary_lt`, `boundary_nearer`).
- **Dependencies:** `snd_interval_t` and helpers from `pcm_local.h`/`interval_inline.h`; `snd_output_t` for debug printing.
- **Integration role:** Core propagation logic for narrowing valid parameter ranges across linked constraints.
- **Risks:** Saturation-to-`UINT_MAX` behavior on divide/overflow can hide invalid math; open/closed bound transitions in integer mode are subtle.
- **Study notes:** Follow return contract carefully: `>0 changed`, `0 unchanged`, `<0` error (`-ENOENT`, `-EINVAL`).

### `sources/multimedia/alsa-lib/src/pcm/interval.h`
- **Purpose:** Interval API declarations and local symbol remapping.
- **Key symbols/config:** Inline toggle with `SND_INTERVAL_INLINE`; symbol privatization macros (`snd_interval_* -> snd1_interval_*`).
- **Dependencies:** Includes `interval_inline.h` when inlining is enabled.
- **Integration role:** Public/internal boundary for interval operations used across PCM parameter code.
- **Risks:** Mixed compile units with different inline settings can confuse expectations while still linking.
- **Study notes:** Map remapped names when tracing symbols in objects or backtraces.

### `sources/multimedia/alsa-lib/src/pcm/interval_inline.h`
- **Purpose:** Fast inline primitives for interval state checks and simple transforms.
- **Key symbols/config:** `snd_interval_any/none/checkempty/single/value/setinteger/floor/unfloor`.
- **Dependencies:** Requires struct fields (`min/max/open*/integer/empty`) and `UINT_MAX`.
- **Integration role:** Hot-path helpers used by `interval.c` and parameter refinement logic.
- **Risks:** Off-by-one/open-bound handling is easy to misread; many functions assume non-empty intervals via `assert`.
- **Study notes:** `floor/unfloor` semantics are important when translating integer-only constraints.

### `sources/multimedia/alsa-lib/src/pcm/ladspa.h`
- **Purpose:** Embedded LADSPA 1.1 ABI header for plugin-host interoperability.
- **Key symbols/config:** `LADSPA_Descriptor`, port/property/hint bitmasks, `ladspa_descriptor()` entrypoint.
- **Dependencies:** Standard C types/function pointers; dynamic loading model (`dlopen` ecosystem implied by API).
- **Integration role:** Contract layer for ALSA LADSPA PCM plugin integration.
- **Risks:** ABI is strict; incorrect descriptor fields or callback lifecycle handling breaks host/plugin compatibility.
- **Study notes:** Keep this as a spec file; behavior bugs usually come from implementation around callbacks, not this header.

### `sources/multimedia/alsa-lib/src/pcm/mask.c`
- **Purpose:** Translation unit anchor for mask facilities with inline-enabled definitions.
- **Key symbols/config:** Defines `SND_MASK_C` and `SND_MASK_INLINE` before including local headers.
- **Dependencies:** `config.h`, `pcm_local.h`, system limits/types.
- **Integration role:** Ensures mask code is compiled in the PCM module setup.
- **Risks:** File is mostly glue; real behavior lives in `mask_inline.h`, so it can be overlooked during audits.
- **Study notes:** Debug mask behavior in inline header, not here.

### `sources/multimedia/alsa-lib/src/pcm/mask.h`
- **Purpose:** Bitmask API declarations for discrete hw-params dimensions.
- **Key symbols/config:** `snd_mask_t`, `SND_MASK_MAX 64`, refine/test/count/min/max functions.
- **Dependencies:** Optional include of `mask_inline.h` when `SND_MASK_INLINE` is set.
- **Integration role:** Companion to interval constraints (categorical values vs numeric ranges).
- **Risks:** `SND_MASK_MAX` hard limit impacts assumptions for future parameter-space extensions.
- **Study notes:** Treat mask refine APIs with same changed/error semantics as interval refine.

### `sources/multimedia/alsa-lib/src/pcm/mask_inline.h`
- **Purpose:** Inline implementation of mask ops and refinement.
- **Key symbols/config:** Bit helpers (`MASK_OFS/BIT`), `snd_mask_refine*`, `snd_mask_never_eq`, population/min/max routines.
- **Dependencies:** `ffs`, `memset/memcmp`, `errno` codes, struct `bits[]`.
- **Integration role:** Fast categorical constraint manipulation in hw_params negotiation.
- **Risks:** Range loops are inclusive and assert-bounded; caller-supplied values outside range trigger assertions.
- **Study notes:** `snd_mask_refine_set()` can return `-EINVAL` if requested value was absent in current domain.

### `sources/multimedia/alsa-lib/src/pcm/pcm_adpcm.c`
- **Purpose:** IMA-ADPCM conversion PCM plugin (encode/decode + ALSA plugin wrapper).
- **Key symbols/config:** Codec tables `IndexAdjust`/`StepSize`, per-channel `snd_pcm_adpcm_state_t`, open funcs `snd_pcm_adpcm_open` and `_snd_pcm_adpcm_open`.
- **Dependencies:** `pcm_plugin.h`, `plugin_ops.h` (computed-goto sample get/put paths), hw_params helper APIs.
- **Integration role:** Bridges linear PCM and ADPCM while preserving ALSA plugin graph semantics.
- **Risks:** Stateful codec per channel must be reset correctly; nibble packing and channel-area bit math are sensitive.
- **Study notes:** `hw_params` chooses encode vs decode path by stream direction and slave format.

### `sources/multimedia/alsa-lib/src/pcm/pcm_alaw.c`
- **Purpose:** A-law companding conversion PCM plugin.
- **Key symbols/config:** `s16_to_alaw`, `alaw_to_s16`, plugin wrappers/openers.
- **Dependencies:** Same plugin framework pattern as ADPCM (`pcm_plugin`, `plugin_ops`, hw refine/params flow).
- **Integration role:** Adds telephony-style 8-bit A-law support in PCM chains.
- **Risks:** Lossy companding and clipping are intrinsic; format path selection must match stream direction.
- **Study notes:** Very similar control flow to ADPCM plugin, but stateless conversion.

### `sources/multimedia/alsa-lib/src/pcm/pcm_asym.c`
- **Purpose:** Asymmetric wrapper selecting different slaves for playback vs capture.
- **Key symbols/config:** `_snd_pcm_asym_open` parses `playback`/`capture` nodes and opens only requested direction.
- **Dependencies:** ALSA config tree APIs (`snd_config_*`, `snd_pcm_slave_conf`, `snd_pcm_open_named_slave`).
- **Integration role:** Composes duplex behavior from two independent PCMs.
- **Risks:** Unknown config keys are hard errors; missing direction node yields explicit failure.
- **Study notes:** This is routing/config glue, not DSP or buffer-management logic.

### `sources/multimedia/alsa-lib/src/pcm/pcm_copy.c`
- **Purpose:** Simple copy plugin moving samples between master/slave areas without format conversion.
- **Key symbols/config:** `snd_pcm_copy_read_areas/write_areas`, `snd_pcm_copy_open`, `_snd_pcm_copy_open`.
- **Dependencies:** Generic plugin ops and `snd_pcm_areas_copy`.
- **Integration role:** Baseline transformation plugin; often useful in composed plugin graphs.
- **Risks:** Enforces access constraints (client SHM vs slave MMAP) and disables direct mmap flags on client side.
- **Study notes:** Good reference implementation for minimal PCM plugin lifecycle.

### `sources/multimedia/alsa-lib/src/pcm/pcm_direct.c`
- **Purpose:** Shared direct-IPC backend for `dmix`/`dshare`/`dsnoop`-style plugins.
- **Key symbols/config:** SysV semaphore/shm setup (`snd_pcm_direct_*`), optional socket server/client fd passing, xrun/suspend recovery, hw_refine logic, open-conf parsing.
- **Dependencies:** SysV IPC (`semget/shmget/shmat`), UNIX sockets, timers, ALSA hw/sw params APIs, config parser.
- **Integration role:** Owns cross-process coordination, shared state, slave initialization, poll/timer behavior.
- **Risks:** Concurrency/race complexity is high; resource cleanup across fork/server/client paths is fragile; IPC permissions/security matter.
- **Study notes:** Read in call-order: parse conf -> `_snd_pcm_direct_new` -> shm/sem attach -> slave init -> poll/timer setup.

### `sources/multimedia/alsa-lib/src/pcm/pcm_direct.h`
- **Purpose:** Types, constants, and API surface for direct PCM backend internals.
- **Key symbols/config:** `snd_pcm_direct_t`, shared-memory struct `snd_pcm_direct_share_t`, open options `snd_pcm_direct_open_conf`, semaphore inline helpers.
- **Dependencies:** `pcm_local.h`, timer internals, SysV IPC types.
- **Integration role:** Contract between `pcm_direct.c` and direct-family plugins (`dmix`, etc.).
- **Risks:** Shared struct must remain 32/64-bit compatible; field changes are high impact across processes.
- **Study notes:** Symbol remapping macros (`snd1_*`) indicate internal linkage management pattern.

### `sources/multimedia/alsa-lib/src/pcm/pcm_dmix.c`
- **Purpose:** Direct software mixer plugin implementing multi-client playback mixing.
- **Key symbols/config:** Sum-buffer shm, `mix_areas/remix_areas`, pointer sync (`snd_pcm_dmix_sync_ptr/area`), state machine (`STATE_RUN_PENDING`), open path `snd_pcm_dmix_open`.
- **Dependencies:** `pcm_direct` backend, arch/generic mix callbacks, mmap-based PCM fast ops.
- **Integration role:** Main runtime logic for dmix behavior on top of shared direct infrastructure.
- **Risks:** Pointer arithmetic and boundary wrapping are subtle; xrun recovery and drain/rewind semantics can regress easily.
- **Study notes:** Distinguish `appl_ptr`, `last_appl_ptr`, `slave_appl_ptr`, `slave_hw_ptr` when debugging glitches.

### `sources/multimedia/alsa-lib/src/pcm/pcm_dmix_generic.c`
- **Purpose:** Portable C fallback mixing/remixing kernels for multiple sample formats.
- **Key symbols/config:** `generic_mix_*`, `generic_remix_*`, `generic_mix_select_callbacks`, `generic_dmix_supported_format`.
- **Dependencies:** Endian helper `bswap.h`, direct-plugin callback table.
- **Integration role:** Default mixer implementation and fallback when arch-optimized paths are unavailable/disabled.
- **Risks:** Saturation logic differs per width/format; interleaving assumptions must match caller-provided area/step.
- **Study notes:** Also defines semaphore usage policy (`use_sem=1`) for non-atomic generic path.

### `sources/multimedia/alsa-lib/src/pcm/pcm_dmix_i386.c`
- **Purpose:** i386 runtime selector wiring macro-generated assembly mixers.
- **Key symbols/config:** Multiple generated variants (normal/remix, SMP lock/non-lock, MMX/CMOV); `/proc/cpuinfo` feature probing.
- **Dependencies:** `pcm_dmix_i386.h` macro template + generic fallback.
- **Integration role:** Chooses fastest safe callback set on 32-bit x86.
- **Risks:** CPU feature detection via text parsing is brittle; arch-specific code path divergence from generic behavior.
- **Study notes:** `direct_memory_access` flag is a hard switch between optimized and generic implementations.

### `sources/multimedia/alsa-lib/src/pcm/pcm_dmix_i386.h`
- **Purpose:** Macro-templated inline assembly kernels for i386 mixing/remixing.
- **Key symbols/config:** `MIX_AREAS_16/_MMX/_32/_24/_24_CMOV`, lock-prefix and add/sub opcode substitution.
- **Dependencies:** GCC inline asm conventions; optional `BOUNDED_EBX` workaround for old PIC compilers.
- **Integration role:** Performance-critical DSP inner loops instantiated multiple times by `pcm_dmix_i386.c`.
- **Risks:** High maintenance cost; asm constraints/clobbers are error-prone and architecture-compiler sensitive.
- **Study notes:** Understand by reading one generated variant at a time (macro parameters define semantic mode).

### `sources/multimedia/alsa-lib/src/pcm/pcm_dmix_x86_64.c`
- **Purpose:** x86_64 runtime selector for assembly mix/remix callbacks.
- **Key symbols/config:** Generated variants for SMP/non-SMP and mix/remix; `x86_64_dmix_supported_format`.
- **Dependencies:** `pcm_dmix_x86_64.h`, generic fallback path, `/proc/cpuinfo` SMP detection.
- **Integration role:** Picks optimized kernels for common 64-bit Linux targets.
- **Risks:** Limited optimized format coverage; fallback behavior differences must be kept consistent.
- **Study notes:** Uses `direct_memory_access` and format checks before enabling asm path.

### `sources/multimedia/alsa-lib/src/pcm/pcm_dmix_x86_64.h`
- **Purpose:** Macro-templated x86_64 inline assembly kernels for 16/24/32-bit mix operations.
- **Key symbols/config:** `MIX_AREAS_16/32/24`, lock/add/sub macro controls, optional `BOUNDED_RBX` PIC workaround.
- **Dependencies:** GCC inline asm ABI details; MMX for 16-bit path.
- **Integration role:** Low-level hot loops backing x86_64 dmix optimized mode.
- **Risks:** Register/constraint correctness is critical; portability across toolchains/ABIs can break silently.
- **Study notes:** Pair with caller-side semaphore policy (`use_sem=0` on atomic/SMP variants) to understand concurrency model.

