# Research: sources/multimedia/sof/tools/testbench/testbench_xcc_sections.txt

Source group: `group-026173-365254443474`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/testbench/CMakeLists.txt`
- **Purpose:** Builds testbench executable (`sof-testbench3` or `sof-testbench4`) and wires in SOF static library + topology parser as external sub-builds.
- **Important symbols/config:** IPC variant is auto-selected by reading `src/arch/host/configs/library_defconfig` and matching `CONFIG_IPC_MAJOR_4=y`; compile flags include `-DCONFIG_LIBRARY`, `-DCONFIG_LIBRARY_STATIC`, and `-imacros${config_h}` from external SOF build output.
- **Dependencies:** `ExternalProject` for SOF core (`libsof.a`) and tplg parser (`libsof_tplg_parser.a`), ALSA `asoc.h` copied from system include, math lib (`-lm`).
- **Integration role:** Testbench is not standalone; it consumes generated config/header/lib artifacts from a nested SOF build and parser build, then links both.
- **Risks:** Hard-codes host path `/usr/include/alsa/sound/uapi/asoc.h`; `BUILD_ALWAYS 1` on external projects can slow incremental builds and hide reproducibility issues; direct defconfig-file probing couples behavior to repo layout.
- **Study notes:** The build script is effectively the IPC3/IPC4 switchboard and dependency orchestrator for all runtime behavior.

## FILE: `sources/multimedia/sof/tools/testbench/README.md`
- **Purpose:** Operator guide for building/running/profiling SOF testbench across native and Xtensa flows, IPC4 and IPC3, plus control scripting and quality checks.
- **Important symbols/config:** Core CLI knobs (`-t/-p/-i/-o/-b/-r/-c/-s`, helper scripts, valgrind/xt-run modes); IPC version toggled by editing `library_defconfig`.
- **Dependencies:** `sox`, `aplay`, `octave` (+ signal/io), `valgrind`, Cadence Xtensa toolchain for simulation/profiling.
- **Integration role:** Connects repo scripts (`build-tools.sh`, `rebuild-testbench.sh`, `sof-testbench-helper.sh`) with testbench binary usage and topology artifacts.
- **Risks:** Instructions assume specific topology/output paths and host packages; IPC3 mode requires manual config patching; some examples are environment-fragile (toolchain vars, distro packages).
- **Study notes:** Best high-level map of expected user workflow and expected outputs (audio render, MCPS, profiler reports, control sequencing).

## FILE: `sources/multimedia/sof/tools/testbench/file.c`
- **Purpose:** Implements file-based pseudo I/O component used in place of host/DAI in testbench pipelines; handles sample read/write, format conversion helpers, component lifecycle.
- **Important symbols/config:** `struct file_comp_data`, `FILE_READ/FILE_WRITE`, `FILE_RAW/FILE_TEXT`, `file_s16/s24/s32`, `file_process`, IPC3/IPC4-specific DAI shim (`file_init_set_dai_data`).
- **Dependencies:** SOF module adapter/component APIs, audio stream ring-buffer helpers, copier private data (`copier_data`), IPC config structs (`ipc_comp_file` / `ipc4_file_module_cfg`).
- **Integration role:** Runtime data ingress/egress for all testbench execution and stats (`n`, `copy_count`, `cycles_count`, EOF/timeout/write-failed flags).
- **Risks:** `mask_sink_s24()` and `sign_extend_source_s24()` decrement `bytes` using total `samples` instead of chunk `samples_avail` (wrap-path underflow/infinite-loop risk); `file_reset()` casts module private data as `file_comp_data*` (likely wrong indirection vs copier wrapper); duplex mode explicitly unsupported.
- **Study notes:** This is the critical “virtual host/DAI” implementation; many pipeline stop conditions rely on its internal state flags.

## FILE: `sources/multimedia/sof/tools/testbench/testbench.c`
- **Purpose:** Main executable entrypoint: parse CLI, initialize environment, load/setup/run/reset/free pipelines, optionally apply timed control scripts, print run stats.
- **Important symbols/config:** `struct testbench_prm`, parser helpers (`parse_input_files`, `parse_output_files`, `parse_pipelines`), main loop `pipline_test()`, stats in `test_pipeline_stats()`.
- **Dependencies:** topology/parser/control/runtime helpers from `utils.*`, SOF init via `tb_setup()`, file component states discovered by `tb_find_file_components()`.
- **Integration role:** Coordinates full lifecycle across IPC3/IPC4 backend-specific utility layers and topology loaders.
- **Risks:** Heavy use of `atoi`/string parsing without robust validation; `pipeline_mcps` divides by `frames_out` (possible zero divide on malformed/no-output runs); parse functions use `strdup` without rollback on all partial-failure paths.
- **Study notes:** Central control-plane; backend differences are abstracted behind shared `tb_*` API calls.

## FILE: `sources/multimedia/sof/tools/testbench/testbench_xcc_sections.txt`
- **Purpose:** Xtensa linker placement hints for section mapping in XCC builds.
- **Important symbols/config:** Active rules place `.static_uuids` and `.trace_ctx` into `.bss`; IRAM placement lines are mostly commented.
- **Dependencies:** Xtensa/XCC linker script consumption conventions.
- **Integration role:** Affects memory layout/debug symbol placement for Xtensa testbench builds.
- **Risks:** Mostly commented config suggests manual tuning history; misplaced sections can affect footprint/perf/trace behavior in simulator targets.
- **Study notes:** Small but relevant when investigating Xtensa-only layout or startup issues.

## FILE: `sources/multimedia/sof/tools/testbench/topology_ipc3.c`
- **Purpose:** IPC3 topology parser/loader that instantiates widgets, buffers, pipelines, file endpoints, and graph connections from `.tplg`.
- **Important symbols/config:** `tb_parse_topology()`, widget handlers (`tb_register_*`), file endpoint remapping for AIF/DAI widgets, `tb_insert_comp()` mapping table.
- **Dependencies:** IPC3 APIs (`ipc_comp_new`, `ipc_buffer_new`, `ipc_pipeline_new`, `ipc_comp_connect`), tplg parser/token parsing, file UUID injection (`tb_file_uuid`).
- **Integration role:** Converts topology blobs into runnable IPC3 component graph and binds testbench file I/O to pipeline ends.
- **Risks:** Some allocation/error paths can leak (`tb_register_fileread/filewrite` early-return cases); unsupported widgets are silently skipped except debug mode; fixed `MAX_TPLG_OBJECT_SIZE` assumptions.
- **Study notes:** IPC3 path is component-ID/table-centric and synchronous; simpler than IPC4 but more static.

## FILE: `sources/multimedia/sof/tools/testbench/topology_ipc4.c`
- **Purpose:** IPC4 topology parsing plus runtime IPC message orchestration for module init, route bind/unbind, pipeline lifecycle, controls, and format/basecfg setup.
- **Important symbols/config:** IPC send path (`tb_mq_cmd_tx_rx`, `tb_ipc_message`), setup flows (`tb_set_up_widget_ipc`, `tb_set_up_route`, `tb_set_up_pipeline`), control handlers (`tb_send_bytes_data`, `tb_send_volume_control`, `tb_send_alsa_control`), gain conversion utilities.
- **Dependencies:** IPC4 headers/protocol structs, tplg parser with token/callback control parsing, route/pipeline/widget list structures.
- **Integration role:** Core of IPC4 behavior: translates tplg/widget metadata to IPC4 module instances and pipeline graph runtime state machine.
- **Risks:** `tb_new_buffer()` passes `sizeof(copier)` (pointer size) to `tplg_new_buffer` instead of struct size; queue IDs for bind/unbind are hardcoded `0` (`FIXME`) and may fail multi-pin modules; some error paths leak partial allocations; one path uses `ret = ENOMEM` (positive) instead of `-ENOMEM`.
- **Study notes:** Most complex file in this group; combines parser, allocator, IPC protocol marshal, and control-plane logic.

## FILE: `sources/multimedia/sof/tools/testbench/utils.c`
- **Purpose:** Shared runtime helpers: topology load wrapper, file-component discovery/state checks, scheduler stepping, teardown, tracing/time/cycle helpers, control-script parsing.
- **Important symbols/config:** `tb_load_topology`, `tb_find_file_components`, `tb_schedule_pipeline_check_state`, `tb_free`, `tb_read_controls` (`sleep`, `amixer`, `sof-ctl` parsers).
- **Dependencies:** SOF scheduler + IPC notification pool/notifier APIs, list walking, file component internals, control setters delegated to IPC-specific utility files.
- **Integration role:** Glue between high-level testbench loop and low-level pipeline/control runtime.
- **Risks:** `tb_parse_sleep()` uses `strtok(line, "sleep ")` (delimiter-set behavior is fragile); control-script parsing is strict-string-based and easy to break with format changes; teardown assumes ownership/order across global SOF objects.
- **Study notes:** Good place to trace why runs stop (EOF/timeout/write failure) and how scripted control timing maps to processed sample count.

## FILE: `sources/multimedia/sof/tools/testbench/utils_ipc3.c`
- **Purpose:** IPC3-specific setup and pipeline control implementation behind common `tb_*` APIs.
- **Important symbols/config:** `tb_setup`, `tb_pipeline_params/start/stop/reset`, `tb_set_up_all_pipelines`, `tb_free_all_pipelines`; IPC3 control setters are stubs returning success.
- **Dependencies:** IPC3 component registry init (`sys_comp_module_*_init`), pipeline/scheduler APIs, IPC component lookup/free APIs.
- **Integration role:** Provides executable backend for IPC3 mode selected at build time.
- **Risks:** IPC3 control APIs are effectively no-op (`tb_set_enum_control`, `tb_set_mixer_control`, `tb_set_bytes_control` return `0`), so script-driven control behavior differs from IPC4; component private-data chain assumptions in test-limit helper are brittle.
- **Study notes:** Confirms feature asymmetry vs IPC4 (notably control handling and heap usage collection).

## FILE: `sources/multimedia/sof/tools/testbench/utils_ipc4.c`
- **Purpose:** IPC4-specific runtime orchestration: SOF component registration, pipeline graph traversal/setup/free, control message application, heap usage collection.
- **Important symbols/config:** `tb_setup` (builds one active config string like `48k2c32b`), recursive graph prep/setup/free (`tb_prepare_widgets_*`, `tb_set_up_widgets_*`, `tb_free_widgets_*`), control setters mapping to IPC4 messages.
- **Dependencies:** IPC4 topology structures built by `topology_ipc4.c`, scheduler/IPC infrastructure, module adapter heap-usage API, route/widget/pcm linked lists.
- **Integration role:** Executes parsed IPC4 topology in correct direction order (playback/capture), then applies state transitions and cleanup.
- **Risks:** Assumes single active PCM (`tp->pcm_id = 0`) and stores one `tp->pcm_info`; recursive route traversal can be sensitive to malformed/branch-heavy graphs; ignores return values in some teardown calls.
- **Study notes:** Main runtime backend for IPC4; together with `topology_ipc4.c`, defines most modern testbench behavior.

