# Research: sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_samplecache.c

Source group: `group-020052-1ab78565cdb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_defsfont.c`

- **Purpose**: Core default SoundFont loader/runtime bridge. Translates parsed `SFData` into FluidSynth runtime objects (`fluid_sfont_t`, `fluid_preset_t`, `fluid_sample_t`), handles note-on zone resolution, and manages eager vs dynamic sample loading.
- **Important symbols/config**:
  - `EMU_ATTENUATION_FACTOR (0.4f)`: compatibility quirk for preset/instrument attenuation.
  - Loader entrypoints: `new_fluid_defsfloader`, `fluid_defsfloader_load`.
  - Lifecycle: `new_fluid_defsfont`, `delete_fluid_defsfont`.
  - Sample loading: `fluid_defsfont_load_sampledata`, `fluid_defsfont_load_all_sampledata`.
  - Dynamic loading hooks: `dynamic_samples_preset_notify`, `dynamic_samples_sample_notify`, `pin/unpin/load/unload_preset_samples`.
  - Voice creation path: `fluid_defpreset_noteon`, `fluid_defpreset_noteon_add_mod_to_voice`.
- **Dependencies**: `fluid_sffile` (parse/read source), `fluid_samplecache` (shared sample buffers), synth/voice/channel APIs (`fluid_synth.h`, `fluid_chan.h`), list/mod/gen utilities.
- **Integration role**: This is the SF2/SF3 “materializer” used by the generic `fluid_sfloader_t` abstraction; it is the point where parsed file structures become playable voices.
- **Risks**:
  - Complex ownership/refcount paths (`sample->refcount`, `preset_count`, cache refs) can leak or unload too early if callbacks/order change.
  - Dynamic sample load/unload may run in timing-sensitive contexts; notify path must stay lightweight.
  - OpenMP tasks mutate shared flags (`sample_parsing_result`, `invalid_loops_were_sanitized`) via critical sections; correctness depends on that synchronization.
  - Silent spec-recovery behavior (discarding/normalizing bad loops/modulators) can hide malformed content differences.
- **Study notes**: Follow the end-to-end path: `fluid_defsfloader_load` -> `fluid_defsfont_load` -> preset import -> `fluid_defpreset_noteon`; then separately trace dynamic sample lifecycle (`PRESET_SELECTED/UNSELECTED`, `SAMPLE_DONE`).

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_defsfont.h`

- **Purpose**: Private header defining default SoundFont runtime structures and import APIs for defsfont/preset/zone/instrument/sample layers.
- **Important symbols/config**:
  - Limits/constants: `SF_MIN_SAMPLERATE`, `SF_MAX_SAMPLERATE`, `SF_MIN_SAMPLE_LENGTH`.
  - Core structs: `_fluid_defsfont_t`, `_fluid_defpreset_t`, `_fluid_preset_zone_t`, `_fluid_inst_t`, `_fluid_inst_zone_t`, `_fluid_voice_zone_t`, `_fluid_zone_range_t`.
  - Dynamic loading state fields: `mlock`, `dynamic_samples`, `pinned`, `preset_count`.
  - Publicly exposed internal functions for load/import/iteration.
- **Dependencies**: Pulls in `fluid_sffile.h`, `fluid_mod.h`, `fluid_gen.h`, list and public/private FluidSynth headers.
- **Integration role**: Contract between parser/import code and playback-side zone/note logic; central type schema for defsfont implementation.
- **Risks**:
  - Tight coupling to many internals (`GEN_LAST`, SFData layout, sample flags) raises breakage risk when adjacent modules evolve.
  - Struct fields are mutable and shared across phases; incorrect initialization/order can produce subtle playback bugs.
- **Study notes**: Use this file as a map before reading `.c`; it defines ownership boundaries and which stage owns which lists.

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_instpatch.h`

- **Purpose**: Minimal interface for optional libInstPatch-backed loader support.
- **Important symbols/config**:
  - `fluid_instpatch_init/deinit`
  - `new_fluid_instpatch_loader`
  - `fluid_instpatch_supports_multi_init`
- **Dependencies**: `fluid_sfont.h`, `fluid_settings.h`.
- **Integration role**: Alternative loader path beside defsfont, likely selected by build/runtime capability.
- **Risks**: Header-only view; behavior/thread-safety and initialization ordering depend on unseen implementation.
- **Study notes**: Check build flags (`LIBINSTPATCH_SUPPORT`) and where loader registration chooses between defsfont vs instpatch.

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_samplecache.c`

- **Purpose**: Process-wide sample-data cache around `fluid_sffile_read_sample_data`, deduplicating identical sample loads across synth instances.
- **Important symbols/config**:
  - Cache key fields include filename, file mtime, sample chunk positions/sizes, range, sample type.
  - API: `fluid_samplecache_load`, `fluid_samplecache_unload`, test helper `fluid_samplecache_count_entries`.
  - Global state: `samplecache_list`, `samplecache_mutex`.
  - Optional RAM pinning: `fluid_mlock`/`fluid_munlock`.
- **Dependencies**: `SFData` read API, file stat via `fluid_stat`, list/mutex/system utilities.
- **Integration role**: Shared memory/perf layer used by defsfont eager and dynamic loading paths.
- **Risks**:
  - Locking gap: cache entry is created outside mutex then inserted; duplicate concurrent inserts are possible.
  - `num_references` increment occurs outside mutex in current flow, which is race-prone.
  - Global cache lifetime/process scope can retain memory longer than per-synth expectations.
- **Study notes**: Audit concurrency semantics first; this file is a hotspot for multi-instance/threaded correctness.

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_samplecache.h`

- **Purpose**: Public interface for sample cache operations.
- **Important symbols/config**:
  - `fluid_samplecache_load(...)`
  - `fluid_samplecache_unload(...)`
  - `fluid_samplecache_count_entries()` (tests)
- **Dependencies**: `fluid_sfont.h`, `fluid_sffile.h`.
- **Integration role**: Narrow API boundary so loader code can stay agnostic of cache internals.
- **Risks**: API exposes raw pointers and reference semantics implicitly; misuse can desync cache refs.
- **Study notes**: Pair this header with unload call sites to validate balanced load/unload behavior.

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_sffile.c`

- **Purpose**: RIFF/SF2/SF3 parser and sample-reader backend. Validates and parses INFO/SDTA/PDTA chunks, builds `SFData` lists, and reads/decompresses sample payloads.
- **Important symbols/config**:
  - RIFF/SF chunk IDs and parsing macros (`READCHUNK`, `READW`, `FSKIP`, etc.).
  - Public API: `fluid_is_soundfont`, `fluid_sffile_open`, `fluid_sffile_parse_presets`, `fluid_sffile_read_sample_data`, `fluid_sffile_close`.
  - Generator filters: `valid_inst_genid`, `valid_preset_genid`, plus discard rules in `load_pgen/load_igen`.
  - SF3 path: `fluid_sffile_read_vorbis` (via libsndfile virtual IO).
- **Dependencies**: file callbacks from `fluid_sfont`, list utilities, optional `libsndfile`/`libinstpatch`, synth generator enums.
- **Integration role**: Canonical file-format ingestion layer feeding defsfont import; all higher-level runtime logic depends on its normalized `SFData`.
- **Risks**:
  - Many malformed-file recovery paths discard data; compatibility behavior can differ from other synths.
  - Heavy reliance on chunk sizes/indices; integer/offset validation must stay strict for safety.
  - Conditional build features (`LIBSNDFILE_SUPPORT`) alter SF3 support behavior.
  - Virtual IO decompression path is synchronization-sensitive (`sf->mtx`) and easy to regress.
- **Study notes**: Read in phases: header parse -> PDTA object graph construction -> generator/modulator sanitization -> sample read APIs.

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_sffile.h`

- **Purpose**: Type definitions for parsed SoundFont data model and sffile parser API.
- **Important symbols/config**:
  - Parsed structs: `SFData`, `SFPreset`, `SFInst`, `SFSample`, `SFZone`, `SFGen`, `SFMod`.
  - `SFData` stores file offsets (`samplepos`, `hydrapos`, etc.), callback table, recursive mutex for thread-safe file reads.
  - Public parser APIs and test-exposed internals (`load_igen`, `load_pgen`).
- **Dependencies**: `fluid_gen`, `fluid_mod`, list/system/fluidsynth base headers.
- **Integration role**: Shared schema contract between parser (`fluid_sffile.c`) and importer/runtime (`fluid_defsfont.c`).
- **Risks**: Exposed internal structs invite tight coupling; changing field semantics can ripple broadly.
- **Study notes**: Track which fields are “raw file semantics” vs adjusted runtime semantics (notably sample pointer conventions).

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_sfont.c`

- **Purpose**: Generic SoundFont abstraction plumbing: loader object, callback-based file IO abstraction, virtual sfont/preset/sample object constructors and helpers.
- **Important symbols/config**:
  - Default file callbacks: `default_fopen`, `safe_fread`, `safe_fseek`, `default_ftell`, `default_fclose`.
  - Constructors/destructors: `new/delete_fluid_sfloader`, `new/delete_fluid_sfont`, `new/delete_fluid_preset`, `new/delete_fluid_sample`.
  - Data attachment getters/setters for loader/sfont/preset.
  - Sample utilities: `fluid_sample_set_sound_data`, `fluid_sample_validate`, `fluid_sample_sanitize_loop`.
- **Dependencies**: logging/system macros, core type definitions from `fluid_sfont.h`.
- **Integration role**: Foundational object model used by defsfont and other loaders; centralizes callback indirection and sample validation behavior.
- **Risks**:
  - Callback contract is strict; nonstandard callback implementations can break parser assumptions.
  - Sample validation/sanitization policy directly affects compatibility and audible output.
- **Study notes**: Useful to understand abstractions first, then read defsfont/sffile as concrete implementations.

## `sources/gaming/wine/libs/fluidsynth/src/sfloader/fluid_sfont.h`

- **Purpose**: Private core header for SoundFont loader/sfont/preset/sample internal structs and utility macros.
- **Important symbols/config**:
  - Lifecycle and dispatch macros: `fluid_sfloader_load`, `fluid_sfont_delete_internal`, `fluid_preset_noteon`, `fluid_preset_notify`.
  - Refcount macro behavior: `fluid_sample_incr_ref`, `fluid_sample_decr_ref` triggers sample notify on zero.
  - Struct contracts: `_fluid_file_callbacks_t`, `_fluid_sfloader_t`, `_fluid_sfont_t`, `_fluid_preset_t`, `_fluid_sample_t`.
  - Dynamic loading-relevant fields: sample `source_*`, runtime `start/end/loop*`, `refcount`, `preset_count`, `notify`.
- **Dependencies**: public `fluidsynth.h` plus C linkage guards.
- **Integration role**: Core ABI-like private contract across all sfloader components.
- **Risks**:
  - Macro-based side effects (especially `fluid_sample_decr_ref`) can obscure control flow.
  - Mixing “source” and mutable runtime sample pointers is subtle and easy to misuse.
- **Study notes**: Keep this open while tracing runtime sample lifecycle; it encodes key invariants not obvious in call sites.

