### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clb197.h` (chunk `chunk-0739ac68d0d5-00002-of-00002`)

**Purpose**
- Defines NVB197 (Maxwell-B class) GPU method IDs and bitfield enums for the latter half of the class register space.
- Serves as a hardware interface contract for command stream emission (pushbuffer methods), not executable logic.

**Important symbols/configuration in this chunk**
- Raster/depth/stencil/MSAA state: `SET_ZCULL_*`, `SET_DEPTH_BIAS*`, `SET_ANTI_ALIAS*`, `SET_BACK_STENCIL_*`, `SET_LOGIC_OP*`, `SET_COLOR_COMPRESSION(i)`, `SET_CT_WRITE(i)`.
- Draw control and topology: `BEGIN/END`, `SET_PRIMITIVE_TOPOLOGY*`, `DRAW_INLINE_INDEX*`, `SET_DA_PRIMITIVE_RESTART*`, `SET_PRIMITIVE_TOPOLOGY_CONTROL`.
- Indexed draw path: `SET_INDEX_BUFFER_[A-F]`, `DRAW_INDEX_BUFFER*` variants for 8/16/32-bit indices and first/subsequent instance forms.
- Vertex input setup: `SET_VERTEX_STREAM_[A/B]_*`, stream limits, instancing flags, global base offset.
- Shader/pipeline binding: `SET_PIPELINE_SHADER(j)`, `SET_PIPELINE_PROGRAM(j)`, register count/binding group, constant buffer selector/load/bind-group methods.
- Synchronization/reporting: `SET_REPORT_SEMAPHORE_[A-D]` with acquire/release/report/reduction and pipeline-location controls.
- Diagnostics/perf/microcode hooks: shader performance counters (`SET_SHADER_PERFORMANCE_COUNTER_*`, `START/STOP_*`), MME macro calls (`CALL_MME_*`), `PIPE_NOP`.
- Compatibility enums: many fields provide both OGL and D3D encodings for equivalent operations.

**Dependencies**
- Pure C preprocessor header; depends on inclusion by Nouveau/Mesa command submission code that writes these method/value pairs.
- Implicit dependency on GPU class NVB197 firmware/hardware behavior and correct method ordering in caller code.

**Integration role**
- Central constant source for translating high-level GL/Vulkan/Nouveau state into exact NV command packets.
- Enables consistent encoding of per-stage pipeline state, draw commands, memory/report semaphores, and perf instrumentation.

**Risks**
- Wrong enum family (OGL vs D3D value) can silently program incorrect behavior.
- Reserved/spare fields (`RESERVED_*`, `SPARE*`, `FALCON*`) are easy footguns if touched without hardware guidance.
- Method ordering/synchronization hazards around `SET_REPORT_SEMAPHORE_D`, `ZCULL_SYNC`, invalidate calls, and conditional render controls.
- Macro-indexed arrays (`(i)`, `(j)`) require strict bounds discipline in call sites; header does not enforce limits.

**Study notes**
- Treat this file as generated register metadata; verify semantics in emitting code, not here.
- For debugging, group by address bands: ~`0x15xx` draw/raster state, `0x17xx` index drawing, `0x1cxx-1fxx` vertex+blend arrays, `0x2000+` pipeline shader slots, `0x33xx+` perf counters.
- Pay special attention to interactions between `BEGIN` topology, `SET_PRIMITIVE_TOPOLOGY`, and topology override mode.
