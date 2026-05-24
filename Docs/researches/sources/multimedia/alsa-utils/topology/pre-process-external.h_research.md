# Research: sources/multimedia/alsa-utils/topology/pre-process-external.h

Source group: `group-023253-0d67b2aca8d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-utils/topology/Makefile.am`
- **Purpose:** Automake build spec for the `alsatplg` utility and its manpage.
- **Important symbols/config:** `bin_PROGRAMS=alsatplg`, `alsatplg_SOURCES` (core preprocessor/object builders), `AM_CPPFLAGS` injects `ALSA_TOPOLOGY_PLUGIN_DIR`, `alsatplg_LDADD=$(ALSA_TOPOLOGY_LIBS)`.
- **Dependencies:** ALSA topology libs and headers; optional `rst2man` for manpage generation.
- **Integration role:** Defines compilation/linking inputs for the whole topology toolchain.
- **Risks/study notes:** Build-time behavior changes with `USE_RST2MAN`; plugin directory is compiled in but can later be overridden by env var.

### FILE: `sources/multimedia/alsa-utils/topology/alsatplg.rst`
- **Purpose:** User-facing manual for `alsatplg` CLI.
- **Important symbols/config:** Documents `--compile`, `--decode`, `--normalize`, `--dump`, `--sort`, `--nocheck`, `--dapm-nosort`.
- **Dependencies:** Refers users to ALSA topology files under `/usr/share/alsa/topology` and ALSA parser docs.
- **Integration role:** Contract for expected CLI behavior and topology workflow.
- **Risks/study notes:** Doc appears older than code (code supports pre-process flags `-p/-P` not shown here), so CLI docs may be partially stale.

### FILE: `sources/multimedia/alsa-utils/topology/pre-process-class.c`
- **Purpose:** Class/attribute introspection helpers used by object preprocessing.
- **Important symbols/config:** `tplg_class_lookup`, mandatory/immutable/unique checks, attribute type inference, token refs, tuple-value mapping.
- **Dependencies:** ALSA `snd_config_*` tree API; shared helpers from `pre-processor.h`.
- **Integration role:** Central validator/metadata accessor for object instantiation and data-tuple generation.
- **Risks/study notes:** Mostly fail-soft (`return false/NULL`) on missing metadata, so schema mistakes can propagate until later stages.

### FILE: `sources/multimedia/alsa-utils/topology/pre-process-dai.c`
- **Purpose:** Builders for DAI-related objects (`hw_config`, FE DAI, PCM capabilities linkage).
- **Important symbols/config:** `tplg_build_hw_cfg_object`, `tplg_build_fe_dai_object`, `tplg_build_pcm_caps_object`, `tplg_update_pcm_object`.
- **Dependencies:** Generic builder path (`tplg_build_object_from_template`, `tplg_build_base_object`) plus parent-section update helpers.
- **Integration role:** Connects generated PCM capability objects into parent `pcm.{playback|capture}` references.
- **Risks/study notes:** Strong assumptions on `direction` and parent naming; missing/malformed parent graph leads to hard errors (`-EINVAL`, `-EEXIST`).

### FILE: `sources/multimedia/alsa-utils/topology/pre-process-dapm.c`
- **Purpose:** Builders for DAPM-adjacent objects (scale/ops/channel/text/tlv/control/route).
- **Important symbols/config:** `tplg_build_base_object`, `tplg_build_control`, `tplg_build_dapm_route_object`, `tplg_pp_get_widget_name`.
- **Dependencies:** Class constructor metadata (`attributes.constructor`) and generic template builder utilities.
- **Integration role:** Materializes SectionGraph routes and widget/control references expected by ALSA topology backend.
- **Risks/study notes:** Route endpoint name expansion is syntax-sensitive (`class.arg.arg`), so malformed route strings fail early; ordering/index substitution behavior is critical to reproducibility.

### FILE: `sources/multimedia/alsa-utils/topology/pre-process-external.h`
- **Purpose:** ABI contract/macros for external topology preprocess plugins.
- **Important symbols/config:** `PROCESS_LIB_PREFIX/POSTFIX`, `PROCESS_FUNC_PREFIX/POSTFIX`, `SND_TOPOLOGY_PLUGIN_DEFINE_FUNC`, `plugin_pre_process`.
- **Dependencies:** Shared with runtime loader in `pre-processor.c`.
- **Integration role:** Standardizes symbol naming so `dlopen`/`dlsym` can discover plugin entrypoints.
- **Risks/study notes:** Binary compatibility depends on exact exported symbol naming and expected `(snd_config_t *input, snd_config_t *output)` signature.

### FILE: `sources/multimedia/alsa-utils/topology/pre-process-object.c`
- **Purpose:** Core object instantiation engine: inheritance, validation, templating, section emission, and recursive child processing.
- **Important symbols/config:** `object_build_map`, `tplg_build_object_from_template`, `tplg_object_update` (attribute precedence), `tplg_add_object_data`, constructor/unique-attribute logic.
- **Dependencies:** Heavily depends on class helpers and ALSA config-tree APIs; conditional logic gated by ALSA version macros.
- **Integration role:** Main transformation layer from Topology2-style object declarations into Section* output structure.
- **Risks/study notes:** Complex precedence/merge semantics are high-regression area; notable typo’d template keys (`symmertic_rates`) may reflect compatibility constraints but are easy to misuse; potential leak in `tplg_object_lookup_in_config` on search miss (allocated `config_id` not freed before early return).

### FILE: `sources/multimedia/alsa-utils/topology/pre-processor.c`
- **Purpose:** End-to-end preprocessor pipeline orchestration plus plugin execution and shared config helpers.
- **Important symbols/config:** `pre_process()`, `pre_process_config()`, plugin loader (`Define.PREPROCESS_PLUGINS`, `ALSA_TOPOLOGY_PLUGIN_DIR`), include/array/subtree processors (version-gated).
- **Dependencies:** ALSA config IO/merge/evaluate APIs, `dlopen/dlsym` for plugins, object builder entry `tplg_pre_process_objects`.
- **Integration role:** Converts input text config into normalized output config tree before compile/dump paths consume it.
- **Risks/study notes:** Many transformations are conditional on ALSA version macro; behavior differs significantly across builds. There is an apparent leak path in plugin handling if a plugin run fails before `plugin_string` is freed.

### FILE: `sources/multimedia/alsa-utils/topology/pre-processor.h`
- **Purpose:** Public/internal interface for preprocessor subsystems.
- **Important symbols/config:** `config_template_items`, `build_function_map`, builder/helper prototypes, `MAX_CONFIGS_IN_TEMPLATE`.
- **Dependencies:** Includes `topology.h` and ALSA config types through that chain.
- **Integration role:** Shared contract tying together class/object/DAPM/DAI preprocess modules.
- **Risks/study notes:** API is broad and tightly coupled; changes to struct layout or function signatures ripple across most topology sources.

### FILE: `sources/multimedia/alsa-utils/topology/topology.c`
- **Purpose:** `alsatplg` CLI entrypoint for compile/decode/normalize/dump/preprocess operations.
- **Important symbols/config:** `main()` option parsing, `compile()`, `decode()`, `dump()`, `pre_process_run()`, `-p/-P`, `-D/-I` (version-gated).
- **Dependencies:** ALSA topology library (`snd_tplg_*`), preprocessor subsystem, POSIX file IO.
- **Integration role:** Bridges user CLI to topology parser/compiler and optional Topology2 preprocessor path.
- **Risks/study notes:** Operation combination checks are strict; output temp-file rename strategy protects against partial writes. Long option for `--pre-process` is declared with an argument while short `-p` is flag-like, which is non-obvious and worth testing for UX consistency.

### FILE: `sources/multimedia/alsa-utils/topology/topology.h`
- **Purpose:** Minimal shared definitions for preprocessor context lifecycle.
- **Important symbols/config:** `struct tplg_pre_processor` fields (`input_cfg`, `output_cfg`, define/current object state, include path), init/free/process prototypes.
- **Dependencies:** ALSA config/output types.
- **Integration role:** Common state container passed through all preprocessing stages.
- **Risks/study notes:** State mutation is global to a run; ordering assumptions (e.g., `current_obj_cfg`, merged defines) matter for correctness in recursive/expansion code paths.

