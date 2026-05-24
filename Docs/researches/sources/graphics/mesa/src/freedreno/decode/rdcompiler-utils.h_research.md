# Research: sources/graphics/mesa/src/freedreno/decode/rdcompiler-utils.h

Source group: `group-020919-8b06f8ae9fdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/freedreno/decode/pgmdump2.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/pgmdump2.c)
- **Purpose:** CLI decoder for freedreno “new” `GL_OES_get_program_binary` blobs and `.rd` sections; can also disassemble raw shader words.
- **Key symbols/config:** `struct state`, packed structs (`header`, `shader_info`, `shader_descriptor_block`), decode macros (`X/D/F/R/S/U/O`), block-type enum (`ENTRY_POINT`, `SHADER_CONFIG`, `SHADER`, etc.), flags `--full --dump-offsets --raw --shaderdb`.
- **Dependencies:** `io.h`/`redump.h` for `.rd` section IO/types, `disasm.h` for `disasm_a3xx*`, `util.h` helpers (`tab`, `uif`, `align`).
- **Integration role:** Primary binary/program introspection tool; also emits shaderdb-style stats for perf workflows.
- **Risks:** heavy `assert()` use on malformed input (abort instead of graceful errors); potential unsafe string probing in `dump_unknown()` (`strlen(&state->buf[d])` from guessed offsets); TODO/unimplemented string-table decoding (`T`).
- **Study notes:** `state->shader` makes descriptor offsets local to each shader block; SHADER block is special-cased (disasm consumes full stream, loop exits early).

## [sources/graphics/mesa/src/freedreno/decode/rdcompiler-utils.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/rdcompiler-utils.h)
- **Purpose:** Shared utility header for generated replay programs: packet emission, VA allocation, shader override upload, `.rd` output writing.
- **Key symbols/config:** `struct replay_context`, `struct cmdstream`, `struct wrbuf`; emit helpers `pkt/pkt4/pkt7/pkt_qw`; macros `begin_draw_state/end_draw_state`, `begin_ib/end_ib`; CLI opts `--vastart --vasize`.
- **Dependencies:** PM4/A6xx headers, `ir3_*` compiler/assembler APIs, Mesa containers (`list`, `vma`, hash table), `redump.h` section ids.
- **Integration role:** Runtime substrate for C code emitted by `rddecompiler.c`; writes replayable `.rd` including command streams and optional dump targets.
- **Risks:** `pkt_blob()` advances `cs->cur` by `size` bytes while `cur` is dword-indexed (high corruption risk); `pkt()` allows `cur == total_size` then writes one past end; long-option array has no explicit zero terminator element.
- **Study notes:** `upload_shader()` compiles ASM text and stores override IOVA keyed by original address; `gpu_print()` is sequenced via separate IB to avoid prefetch visibility issues.

## [sources/graphics/mesa/src/freedreno/decode/rddecompiler.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/rddecompiler.c)
- **Purpose:** Decompiles one submit from `.rd` into compilable C that rebuilds equivalent cmdstreams (and optional shader overrides).
- **Key symbols/config:** `decompile_commands()`, `decompile_domain()`, `decompile_register*()`, `decompile_shader()`; CLI `--submit` (required), `--no-reg-bunch`.
- **Dependencies:** `rdutil.h` section parser, `buffers.h` address mapping (`hostptr/hostlen/add_buffer/reset_buffers`), `rnnutil.h` register decode metadata, `fd6_hw.h` packet enums.
- **Integration role:** Front-end generator paired with `rdcompiler-utils.h`; converts captured replay data back to editable C workflows.
- **Risks:** abort-on-missing data (`assert(hostptr)`), complex `CP_COND_REG_EXEC`/`CP_NOP` branch accounting can desync output for unusual streams, option table lacks explicit sentinel terminator.
- **Study notes:** deduplicates shader blobs by GPU address (`decompiled_shaders` set), emits `upload_shader()` once then reuses `emit_shader_iova*()`.

## [sources/graphics/mesa/src/freedreno/decode/rdutil.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/rdutil.h)
- **Purpose:** Small helpers for parsing `.rd` section headers/payloads and common scalar fields.
- **Key symbols/config:** `parse_addr()`, `parse_gpu_id()`, `parse_chip_id()`, `struct rd_parsed_section`, `parse_rd_section()`.
- **Dependencies:** `io.h` read abstraction, `redump.h` section types.
- **Integration role:** Shared parser glue used by `rddecompiler.c` and `replay.c`.
- **Risks:** limited validation of section size/partial reads; ownership model relies on caller handling `section->buf` lifecycle correctly.
- **Study notes:** skips repeated `0xffffffff` sentinels before real section headers; always null-terminates allocated payload buffer.

## [sources/graphics/mesa/src/freedreno/decode/replay.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/replay.c)
- **Purpose:** Replays captured `.rd` command streams on live GPU backends (MSM, KGSL, or WSL/dxg), with optional submit override generation.
- **Key symbols/config:** backend-specific `device_create/device_submit_cmdstreams/buffer_mem_alloc`; core flow `handle_file()`, `upload_buffer()`, `override_cmdstream()`; CLI supports submit range, process filter, override submit, external generator path.
- **Dependencies:** kernel APIs (`drm/msm`, `kgsl`, `dxg`), Mesa `rb_tree/u_vector/vma`, `rdutil.h` section parser, `buffers.h`-style address semantics, `redump.h`.
- **Integration role:** Execution endpoint for decoded/generated streams; also dumps shader/CP logs and named writeback buffers.
- **Risks:** external command execution via `system()` for override generator; path/filename handling for dumped buffers is minimally sanitized; many hard `errx/assert` failure paths; backend behavior diverges significantly (portability/debug complexity).
- **Study notes:** replay is submit-batched and synchronized before freeing BOs; override `.rd` can inject new cmdstream plus log buffers and wrbuffer capture directives.

## [sources/graphics/mesa/src/freedreno/decode/rnnutil.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/rnnutil.c)
- **Purpose:** Thin utility layer over rnndec/rnn DB for register/enum lookup and value decoding across Adreno generations.
- **Key symbols/config:** `rnn_load()` GPU-family mapping, dual-domain handling (`finddom()`), helpers `rnn_reginfo`, `rnn_regname`, `rnn_enumname`, `rnn_regelem`, `rnn_regoff`, `rnn_decodelem`.
- **Dependencies:** `rnn.h`/`rnndec` database parser and decode context.
- **Integration role:** Shared decode backbone for scriptable packet/register interpretation and decompiler annotation.
- **Risks:** `rnn_regname()` uses static buffer (not thread-safe); limited type decode support (`FIXED/UFIXED` unimplemented); no visible teardown path for rnn DB/context here.
- **Study notes:** a7xx/a8xx currently reuse `adreno/a6xx.xml` with variant switches (`A7XX`/`A8XX`).

## [sources/graphics/mesa/src/freedreno/decode/rnnutil.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/rnnutil.h)
- **Purpose:** Public interface for `rnnutil.c`.
- **Key symbols/config:** `struct rnn`, `union rnndecval`, APIs for init/load, reg/enum lookup, element lookup by name/offset, typed decode.
- **Dependencies:** `rnn.h`, `rnndec.h`.
- **Integration role:** Contract used by decode tools and Lua scripting bridge.
- **Risks:** lifetime/ownership expectations are implicit (callers can leak contexts if no external cleanup discipline).
- **Study notes:** central abstraction point if adding generation-specific decode behavior.

## [sources/graphics/mesa/src/freedreno/decode/script.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/script.c)
- **Purpose:** Lua scripting bridge for decode/replay analysis, exposing RNN-decoded registers/enums, packet payload domains, BO access, and lifecycle hooks.
- **Key symbols/config:** global Lua states `L` and `iL`; metatables (`rnnmeta*`) for enum/register/array/struct/domain objects; exported libs `rnn`, `regs`, `bos`, internal `priv`.
- **Dependencies:** Lua C API, `rnnutil`, disasm/cffdump handlers, register state helpers (`reg_*`), BO mapping callbacks (`hostptr/hostlen/gpubaseaddr`).
- **Integration role:** Extensibility layer for user scripts and built-in packet/descriptor handlers (`cffdump_pkt_handler_lua_src`).
- **Risks:** script errors call `exit(1)` (host process termination); global state is non-thread-safe; `__gc` handlers are TODO (resource cleanup gaps); relies on many unchecked Lua type conversions.
- **Study notes:** supports both state-based register reads and packet-domain decode views; `script_show_descriptor()` can gate descriptor variants dynamically.

## [sources/graphics/mesa/src/freedreno/decode/script.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/script.h)
- **Purpose:** API surface for scripting hooks.
- **Key symbols/config:** `ENABLE_SCRIPTING 1`; start/end hooks, packet callbacks, weak symbol declarations for optional overrides.
- **Dependencies:** forward declarations for `rnn`/`rnndomain`, stdint/bool types.
- **Integration role:** compile-time and link-time contract used by decode pipeline components.
- **Risks:** scripting is effectively forced on (`ENABLE_SCRIPTING` hardcoded), weak hooks may hide missing implementations at link/runtime.
- **Study notes:** separates user script lifecycle from internal packet handler lifecycle.

## [sources/graphics/mesa/src/freedreno/decode/snapshot.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/snapshot.h)
- **Purpose:** Defines Qualcomm/KGSL-style snapshot wire format plus helper writers to emit sections from replay/decode state.
- **Key symbols/config:** snapshot headers/section ids, many packed structs (`snapshot_*`), writer helpers (`snapshot_write_*`, `snapshot_*_regs`, `snapshot_ib`, `do_snapshot`), globals `snapshot`, `ptbase`, `reg_buf`, `ibs`.
- **Dependencies:** `util/macros.h`, stdio/stdint/string, external globals like `ringbuffers`.
- **Integration role:** optional artifact generation path for postmortem/debug interoperability.
- **Risks:** global mutable state, fixed-size arrays (`snapshot_contexts[16]`, `ibs[512]`, reg storage) can overflow/assert on large captures; some structures intentionally approximate newer generations (TODOs for 8xx variants).
- **Study notes:** de-duplicates IB records by gpuaddr and keeps max observed size; writes `SNAPSHOT_SECTION_END` terminator.

## [sources/graphics/mesa/src/freedreno/decode/util.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/util.h)
- **Purpose:** Generic dump/format helpers for binary buffers and ASCII cleanup in decode tools.
- **Key symbols/config:** indentation helper `tab()`, dump functions (`dump_hex`, `dump_float`, `dump_ascii`, `dump_hex_ascii`), `clean_ascii`, `ASCII_XOR`.
- **Dependencies:** `util/u_math.h` (`uif`), ctype/std headers.
- **Integration role:** low-level formatting utility included by decoders such as `pgmdump2.c`.
- **Risks:** several dump loops read 4-byte chunks unconditionally (unsafe for non-multiple-of-4 sizes); `tab(lvl)` assumes caller bounds (can underflow pointer if level too large).
- **Study notes:** `ASCII_XOR` supports legacy shader text obfuscation decoding paths.

