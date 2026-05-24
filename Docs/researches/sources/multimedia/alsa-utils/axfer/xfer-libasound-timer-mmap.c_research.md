# Research: sources/multimedia/alsa-utils/axfer/xfer-libasound-timer-mmap.c

Source group: `group-023226-caae4aceeb0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-utils/axfer/Makefile.am`
- **Purpose:** Automake build manifest for `axfer` binary, manpages, headers, and unit-test subdir.
- **Important symbols/config:** `bin_PROGRAMS=axfer`, `man_MANS`, `AM_CPPFLAGS` include top-level headers, `SUBDIRS=test`, `LDADD` with `$(LIBINTL)` and `@LIBRT@`.
- **Dependencies:** Always links gettext/libintl and librt; conditionally links `-lffado` when `HAVE_FFADO`.
- **Integration role:** Declares full source composition (container/mapper/xfer/waiter modules) and installable docs.
- **Risks / study notes:** `noinst_HEADERS` appears to miss a line-continuation before `waiter.h` in this snippet; verify generated `Makefile.in` to ensure header list is correct.

## FILE: `sources/multimedia/alsa-utils/axfer/axfer-list.1`
- **Purpose:** Manpage for `axfer list` subcommand (`capture|playback` + `device|pcm`).
- **Important symbols/config:** Defines compatibility mapping from `-l/-L` and long forms to list operations.
- **Dependencies:** User-facing behavior tied to libasound backend.
- **Integration role:** Documents enumeration functions implemented in `subcmd-list.c`.
- **Risks / study notes:** Text says “tranfer” once (typo); behavior scope explicitly narrow (“helpful just for libasound backend”).

## FILE: `sources/multimedia/alsa-utils/axfer/axfer-transfer.1`
- **Purpose:** Full CLI contract for `axfer transfer`.
- **Important symbols/config:** Common opts (`-f/-c/-r/-d/-s/-t/-I`), backend opts (libasound/libffado), scheduling model (`irq|timer`), waiter types, signal behavior, aplay compatibility matrix.
- **Dependencies:** ALSA PCM semantics, optional FFADO API, POSIX signals.
- **Integration role:** Mirrors runtime orchestration in `subcmd-transfer.c`, `xfer-*`, `mapper-*`, `container-*`.
- **Risks / study notes:** Critical for understanding intended behavior vs code; several explicitly unsupported aplay options are design decisions, not bugs.

## FILE: `sources/multimedia/alsa-utils/axfer/axfer.1`
- **Purpose:** Top-level manpage for subcommand entrypoint (`transfer|list|version|help`).
- **Important symbols/config:** Compatibility mode via symlink/argv[0] (`aplay`/`arecord`), list-option auto-routing.
- **Dependencies:** Uses behavior of `main.c` dispatch logic and subcommands.
- **Integration role:** Defines UX-level command model that wraps all internal modules.
- **Risks / study notes:** Spelling “SYNOPSYS” typo; useful as authoritative reference for compatibility semantics.

## FILE: `sources/multimedia/alsa-utils/axfer/container-au.c`
- **Purpose:** Parser/builder for Sun AU container.
- **Important symbols/config:** `format_maps` maps AU `code_id` to ALSA formats; `container_header`; parser/builder state structs.
- **Dependencies:** `container_*` I/O helpers, ALSA format width helpers, endian conversion (`<endian.h>`).
- **Integration role:** Registered as `container_parser_au` / `container_builder_au` and used via generic container interface.
- **Risks / study notes:** Non-portable endian header; AU `data_size` limited to 32-bit field, unknown-size handling is minimal.

## FILE: `sources/multimedia/alsa-utils/axfer/container-raw.c`
- **Purpose:** Raw stream parser/builder (no header metadata).
- **Important symbols/config:** `raw_parser_pre_process`, `raw_builder_pre_process`, `UINT64_MAX` as “unbounded/unknown” size.
- **Dependencies:** `fstat` for regular-file size detection; stdio special-cased.
- **Integration role:** Fallback when format detection fails; also explicit `raw` type.
- **Risks / study notes:** Raw mode requires external format/channels/rate; zero-size files are treated as unbounded stream.

## FILE: `sources/multimedia/alsa-utils/axfer/container-riff-wave.c`
- **Purpose:** RIFF/WAVE parser/builder supporting PCM, IEEE float, A-law, mu-law.
- **Important symbols/config:** RIFF/FMT/DATA chunk structs; `format_maps`; endianness-aware parse/build; `container_parser_riff_wave`.
- **Dependencies:** ALSA format API, endian conversion, container recursive I/O.
- **Integration role:** Primary formatted container path for `.wav`.
- **Risks / study notes:** Chunk-padding and nonstandard subchunk edge cases need close review; parser only validates a subset of RIFF ecosystem.

## FILE: `sources/multimedia/alsa-utils/axfer/container-voc.c`
- **Purpose:** Parser/builder for Creative VOC v1.10/v1.20 with block-oriented metadata.
- **Important symbols/config:** block enums/structs, time-constant conversion tables/functions, version/extension state machine.
- **Dependencies:** endian conversions, dynamic block caching, ALSA format mapping.
- **Integration role:** Enables `.voc` read/write with limited codec set.
- **Risks / study notes:** Parser intentionally handles the primary data block only (`byte_count` from one block); multi-block/continuation semantics are only partially covered.

## FILE: `sources/multimedia/alsa-utils/axfer/container.c`
- **Purpose:** Generic container context lifecycle + frame I/O abstraction.
- **Important symbols/config:** `container_context` init/pre/process/post/destroy, parser detection by first 4 bytes, suffix/format helpers.
- **Dependencies:** POSIX I/O (`read/write/lseek/fcntl/fsync`), ALSA format helpers, specific parsers/builders.
- **Integration role:** Central boundary between file descriptors and mapper/xfer frame processing.
- **Risks / study notes:** Several arithmetic/details deserve audit (`container_format_from_path` suffix math, `max_size` normalization, handled-byte accounting in truncation paths).

## FILE: `sources/multimedia/alsa-utils/axfer/container.h`
- **Purpose:** Public/internal API contract for container module.
- **Important symbols/config:** `enum container_type/format`, `container_context`, parser/builder ops/types, external parser/builder symbols.
- **Dependencies:** ALSA types and OS compatibility headers.
- **Integration role:** Shared interface consumed by mapper and transfer backends.
- **Risks / study notes:** `builder` struct includes `suffix` field but runtime path selection is handled elsewhere; worth checking for dead/unused interface parts.

## FILE: `sources/multimedia/alsa-utils/axfer/frame-cache.c`
- **Purpose:** In-memory frame cache with interleaved/non-interleaved alignment helpers.
- **Important symbols/config:** `align_frames_in_i`, `align_frames_in_n`, `frame_cache_init/destroy`.
- **Dependencies:** ALSA access mode enums; heap allocation and `memmove`.
- **Integration role:** Used by libasound RW backend and libffado backend to smooth partial read/write operations.
- **Risks / study notes:** Frequent `memmove` on large buffers can be CPU-heavy; ring-buffer approach could reduce copy cost.

## FILE: `sources/multimedia/alsa-utils/axfer/frame-cache.h`
- **Purpose:** Frame cache struct + inline counters/reduction API.
- **Important symbols/config:** `frame_cache` fields (`buf`, `buf_ptr`, `remained_count`, format/layout params), inline accessor helpers.
- **Dependencies:** ALSA access type.
- **Integration role:** Shared utility for backend transfer loops.
- **Risks / study notes:** Caller must maintain coherent `remained_count` and pointer advancement; no internal bounds checks in inline helpers.

## FILE: `sources/multimedia/alsa-utils/axfer/main.c`
- **Purpose:** Program entrypoint and subcommand/direction dispatch.
- **Important symbols/config:** compatibility detection (`aplay`/`arecord`), `decide_*` and `detect_*` functions, helper parsers for numeric/string args.
- **Dependencies:** `subcmd_transfer`, `subcmd_list`, ALSA stream enums, package version macro.
- **Integration role:** Bridges CLI grammar with subcommand executors.
- **Risks / study notes:** Mixed legacy/new CLI parsing paths increase complexity; ensure edge-case option combinations map consistently.

## FILE: `sources/multimedia/alsa-utils/axfer/mapper-multiple.c`
- **Purpose:** Mux/demux between PCM buffers and multiple container streams (typically per-channel files).
- **Important symbols/config:** `multiple_state`, `align_to_i` / `align_from_i`, shared `process_containers`.
- **Dependencies:** container context processing, ALSA access mode.
- **Integration role:** Implements `mapper_*_multiple` backends selected when `cntr_count > 1`.
- **Risks / study notes:** Uses first channel per container in interleaving conversions; verify assumptions against multi-channel container inputs.

## FILE: `sources/multimedia/alsa-utils/axfer/mapper-single.c`
- **Purpose:** Mux/demux for one container stream.
- **Important symbols/config:** `single_state`, vector<->interleaved transforms for non-interleaved PCM access.
- **Dependencies:** container context and ALSA access modes.
- **Integration role:** Fast-path mapper for common single-file use.
- **Risks / study notes:** Intermediate buffer allocation size is period-based; validate large-period memory impact.

## FILE: `sources/multimedia/alsa-utils/axfer/mapper.c`
- **Purpose:** Mapper front controller selecting single vs multiple implementation.
- **Important symbols/config:** `mapper_context_init/pre_process/process/post/destroy`, target/type labels.
- **Dependencies:** mapper backend tables and ALSA access constraints.
- **Integration role:** Standardized mapper lifecycle used by transfer loop.
- **Risks / study notes:** Enforces `samples_per_frame == cntr_count` for multiple target; this is a strict contract worth testing against edge inputs.

## FILE: `sources/multimedia/alsa-utils/axfer/mapper.h`
- **Purpose:** Mapper API and internal ops contract.
- **Important symbols/config:** `mapper_context`, `mapper_ops`, `mapper_data`, enum types.
- **Dependencies:** container module types and ALSA PCM types.
- **Integration role:** Stable interface between transfer backend and mapping implementations.
- **Risks / study notes:** `private_size` in context is not actively used; confirm it is intentional or removable.

## FILE: `sources/multimedia/alsa-utils/axfer/misc.h`
- **Purpose:** Small shared utility header.
- **Important symbols/config:** `ARRAY_SIZE`, arg parsing/duplication function declarations.
- **Dependencies:** gettext include.
- **Integration role:** Common helpers across CLI and backend modules.
- **Risks / study notes:** Minimal; main value is consistency of argument parsing error semantics.

## FILE: `sources/multimedia/alsa-utils/axfer/subcmd-list.c`
- **Purpose:** Implements `axfer list` operations for hardware devices and PCM nodes.
- **Important symbols/config:** `list_devices`, `list_pcms`, compatibility option parser (`-l/-L`).
- **Dependencies:** ALSA control/device hint APIs, getopt.
- **Integration role:** User discovery path for choosing playback/capture targets.
- **Risks / study notes:** String-hint memory handling in `list_pcms` deserves audit (pointer mutation/leak risk after `DESC` traversal).

## FILE: `sources/multimedia/alsa-utils/axfer/subcmd-transfer.c`
- **Purpose:** End-to-end orchestration for `transfer`: signals, backend init, container setup, mapper setup, processing loop, teardown.
- **Important symbols/config:** `context` struct, signal handlers (`SIGINT/SIGTERM/SIGTSTP`), capture/playback pre-process split.
- **Dependencies:** xfer/mapper/container modules, POSIX signal APIs, file I/O.
- **Integration role:** Operational core connecting all subsystems.
- **Risks / study notes:** Uses global static context pointer for signal handlers; non-reentrant and requires careful lifecycle discipline.

## FILE: `sources/multimedia/alsa-utils/axfer/subcmd.h`
- **Purpose:** Subcommand function declarations.
- **Important symbols/config:** `subcmd_list`, `subcmd_transfer`.
- **Dependencies:** ALSA stream type.
- **Integration role:** Thin interface between `main.c` and command implementations.
- **Risks / study notes:** None significant.

## FILE: `sources/multimedia/alsa-utils/axfer/waiter-epoll.c`
- **Purpose:** Epoll-based waiter implementation.
- **Important symbols/config:** `epoll_state`, prepare/wait/release ops, `waiter_epoll`.
- **Dependencies:** Linux `epoll(7)` APIs.
- **Integration role:** Optional event backend for libasound nonblocking/mmap flows.
- **Risks / study notes:** Revents reconstruction loop indexes appear inconsistent (`i` vs `j`), likely causing incorrect fd-event mapping.

## FILE: `sources/multimedia/alsa-utils/axfer/waiter-poll.c`
- **Purpose:** Poll-based waiter implementation.
- **Important symbols/config:** trivial prepare/release; `poll_wait_event`.
- **Dependencies:** `poll(2)`.
- **Integration role:** Portable waiter alternative.
- **Risks / study notes:** Simple and low-risk; behavior largely delegated to kernel poll semantics.

## FILE: `sources/multimedia/alsa-utils/axfer/waiter-select.c`
- **Purpose:** Select-based waiter implementation.
- **Important symbols/config:** POLL<->FD_SET mapping macros, `select_wait_event`.
- **Dependencies:** `select(2)` and poll flags.
- **Integration role:** Another optional waiter backend.
- **Risks / study notes:** Timeout conversion sets `tv_sec=0` and `tv_usec=timeout*1000`; values >1000ms need review for correctness.

## FILE: `sources/multimedia/alsa-utils/axfer/waiter.c`
- **Purpose:** Waiter abstraction layer and backend dispatch.
- **Important symbols/config:** label mapping, context init/prepare/wait/release/destroy.
- **Dependencies:** waiter backend tables (`poll/select/epoll`), dynamic allocation.
- **Integration role:** Used by libasound backend when explicit waiter type is enabled.
- **Risks / study notes:** `waiter_type_from_label` falls back to `DEFAULT`, but `waiter_context_init` supports only non-default backends by design.

## FILE: `sources/multimedia/alsa-utils/axfer/waiter.h`
- **Purpose:** Waiter API definitions and internal ops structs.
- **Important symbols/config:** `enum waiter_type`, `waiter_context`, ops/data structs, extern backend declarations.
- **Dependencies:** ALSA includes plus `poll.h`.
- **Integration role:** Shared contract for event waiting implementations.
- **Risks / study notes:** `WAITER_TYPE_DEFAULT` is semantic (uses `snd_pcm_wait`) rather than a concrete backend object.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer-libasound-irq-mmap.c`
- **Purpose:** IRQ-based mmap transfer loops for libasound (capture/playback variants).
- **Important symbols/config:** `map_layout`, pre/process/post ops, explicit `snd_pcm_status` and mmap begin/commit flow.
- **Dependencies:** ALSA mmap/status APIs, mapper/container processing, optional waiter.
- **Integration role:** Selected when period wakeup enabled + mmap access.
- **Risks / study notes:** Complex hw/sw synchronization logic; error and timeout handling paths are important test targets.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer-libasound-irq-rw.c`
- **Purpose:** IRQ-based read/write transfer loops (interleaved or non-interleaved).
- **Important symbols/config:** `rw_closure`, blocking/nonblocking capture/playback functions, frame cache integration.
- **Dependencies:** ALSA `readi/readn/writei/writen`, waiter abstraction, frame cache.
- **Integration role:** Selected when period wakeup enabled + RW access.
- **Risks / study notes:** Behavior under nonblocking + no waiter can spin; XRUN recovery path is delegated upstream and should be validated.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer-libasound-timer-mmap.c`
- **Purpose:** Timer-based mmap transfer loops (no-period-wakeup model).
- **Important symbols/config:** `map_layout`, explicit timeout-based pacing, forward/rewind appl_ptr helpers.
- **Dependencies:** ALSA mmap/status/hwptr helpers, waiter path, mapper/container processing.
- **Integration role:** Selected when period wakeup disabled (`--sched-model=timer`).
- **Risks / study notes:** Uses heuristic/randomized planned frame counts and coarse timeout math; latency/jitter behavior is an intentional but sensitive tradeoff.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer-libasound.c`
- **Purpose:** Main libasound backend: option parsing/validation, hw/sw params, operation selection, lifecycle.
- **Important symbols/config:** backend opts tables, `xfer_libasound_validate_opts`, waiter setup, scheduling model selection, XRUN policy.
- **Dependencies:** ALSA PCM API, waiter module, per-mode ops (`irq-rw`, `irq-mmap`, `timer-mmap`).
- **Integration role:** Default transfer backend and largest runtime control surface.
- **Risks / study notes:** Option compatibility matrix is complex; verify interactions (`mmap`, `nonblock`, `waiter`, `timer`, `test-nowait`) with focused tests.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer-libasound.h`
- **Purpose:** Internal types/contracts for libasound backend.
- **Important symbols/config:** `libasound_state`, `sched_model`, `xfer_libasound_ops`, `logging` macro.
- **Dependencies:** xfer core and waiter interfaces, ALSA types.
- **Integration role:** Shared definition layer across libasound backend source files.
- **Risks / study notes:** Dense state bitfields require careful init/reset discipline across lifecycle.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer-libffado.c`
- **Purpose:** Optional FFADO backend for IEEE-1394 audio streaming.
- **Important symbols/config:** `libffado_state`, FFADO-specific options (`port/node/guid`, periods, modes, RT priority), frame-cache transfer loops.
- **Dependencies:** `libffado`, scheduler APIs, mapper/container modules.
- **Integration role:** Alternative backend activated when compiled with FFADO and selected by option.
- **Risks / study notes:** Option parser has branches that may return uninitialized `err`; playback buffer registration offsets merit close code audit.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer-options.c`
- **Purpose:** Common CLI option parsing/validation plus path-generation/fixup logic.
- **Important symbols/config:** generic opts (`-d/-s/-f/-c/-r/-t/-I`), format validation (`cd/cdr/dat`), path suffix generation, duplicate path checks.
- **Dependencies:** getopt, ALSA format helpers, container suffix/format helpers, backend-specific option tables.
- **Integration role:** Front-end parser used by `xfer_context_init` before backend pre-process.
- **Risks / study notes:** Long-option array allocation expression appears mathematically wrong (product vs sum); path transformation logic is critical for multi-channel capture outputs.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer.c`
- **Purpose:** Backend-agnostic transfer facade and lifecycle manager.
- **Important symbols/config:** backend table (`libasound`, optional `libffado`), context init/pre/process/post/destroy, option/backend handshake.
- **Dependencies:** xfer backend implementations, xfer-options parser, mapper/container coordination.
- **Integration role:** Core abstraction boundary consumed by `subcmd-transfer.c`.
- **Risks / study notes:** Playback enforces option-vs-container parameter consistency; this is a common failure source and worth scenario testing.

## FILE: `sources/multimedia/alsa-utils/axfer/xfer.h`
- **Purpose:** Public/internal transfer API and backend ops contracts.
- **Important symbols/config:** `xfer_context`, `xfer_ops`, `xfer_data`, backend enum/type labels.
- **Dependencies:** ALSA stream/format types, mapper/container types, getopt.
- **Integration role:** Central interface binding CLI options, backend implementations, and processing loop.
- **Risks / study notes:** Feature gating via `WITH_FFADO` changes enum surface and backend availability; callers must respect compile-time variability.

