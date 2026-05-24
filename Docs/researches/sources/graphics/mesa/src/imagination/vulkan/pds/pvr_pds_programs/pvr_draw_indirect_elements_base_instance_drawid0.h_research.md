# Research: sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance_drawid0.h

Source group: `group-021450-bf23294baea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays0.h`
- **Purpose:** Auto-generated PDS program for non-indexed indirect draw (`ARB_draw_indirect_arrays`), baseline variant 0.
- **Important symbols/config:** `pvr_draw_indirect_arrays0_code[15]`, `pvr_draw_indirect_arrays0_program` (`4` const mappings, data/code/temp sizes `11/15/10` dwords raw), macros writing DI pointer, VDM write/flush addresses, `num_views`, immediates.
- **Dependencies:** `struct pvr_psc_program_output`, `memcpy`, `PVR_PDS_PRINT_DATA`, `ENABLE_SLC_MCU_CACHE_CONTROLS(device)`.
- **Integration role:** Caller fills a packed PDS data segment (`buffer + {0,2,3,4,6,8,10}`) then submits this code/data to firmware for indirect parameter fetch + VDM kick.
- **Risks/study notes:** Bitfield literals (`0x400...`, `0x300...`, `0x194...`) and buffer offsets are contract-critical; wrong variant/offset silently corrupts draw setup.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays1.h`
- **Purpose:** Same pipeline stage as `arrays0`, variant 1 (register mapping shifted).
- **Important symbols/config:** Same shape (`code[15]`, 4 mappings), but microcode uses `temp[2]` path and `write_vdm` literal `0x430000000000`.
- **Dependencies:** Same runtime helpers/macros as variant 0.
- **Integration role:** Selected by higher-level draw-state permutation logic; writes DI/VDM/flush words to identical logical slots.
- **Risks/study notes:** Variant mismatch with expected temp layout is high-risk; `di_data` literal differs (`0x600...` vs variant0 `0x400...`).

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays2.h`
- **Purpose:** Non-indexed indirect draw variant 2.
- **Important symbols/config:** `code[15]` with `temp[3]` path; `write_vdm` uses `0x830000000000`.
- **Dependencies:** Same shared PDS runtime symbols and `memcpy` packing model.
- **Integration role:** Another fixed permutation for indirect array draws, likely tied to state layout differences.
- **Risks/study notes:** Very similar source makes copy/paste review hard; verify literal triplet (`di_data`/`write_vdm`/`flush_vdm`) together.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays3.h`
- **Purpose:** Non-indexed indirect draw variant 3.
- **Important symbols/config:** `temp[4]`-based arithmetic; `write_vdm` literal `0xc30000000000`.
- **Dependencies:** Same as other `arrays*` headers.
- **Integration role:** Final permutation in this 0..3 family for indirect arrays.
- **Risks/study notes:** `di_data` remains `0x600...` here, unlike some other “3” variants in later files (`0x800...`), so selection logic must be table-driven, not inferred by suffix.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance0.h`
- **Purpose:** Indirect arrays with base-instance handling (extra ptemp writes).
- **Important symbols/config:** `code[18]`; added ops writing `ptemp[0]/[1]` and zeroing `ptemp[3]`; `DOUT` uses `const[6]`; data layout shifts (`write_vdm` at `buffer+8`, `flush` at `+10`).
- **Dependencies:** Same low-level helpers plus caller-provided base-instance/draw fields in temp/constants.
- **Integration role:** Bridges indirect draw params into VDM payload including base-instance related fields.
- **Risks/study notes:** Different buffer map from non-base-instance headers is an easy integration bug.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance1.h`
- **Purpose:** Base-instance arrays variant 1.
- **Important symbols/config:** `code[18]` with shifted temp usage (`temp[2..4]`), `write_vdm=0x430...`, `flush_vdm=0x214...`.
- **Dependencies:** Same PDS macro/runtime surface.
- **Integration role:** Permutation for base-instance indirect arrays under alternate register/packing scheme.
- **Risks/study notes:** Flush literal differs from variant0/2 (`0x214...` vs `0x194...`), so reuse of wrong macro set is hazardous.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance2.h`
- **Purpose:** Base-instance arrays variant 2.
- **Important symbols/config:** `code[18]` using `temp[3..5]`; `write_vdm=0x830...`, `flush_vdm=0x194...`.
- **Dependencies:** Same as sibling headers.
- **Integration role:** State permutation endpoint for base-instance arrays with alternate temp mapping.
- **Risks/study notes:** Raw temp-size metadata differs across variants (10 vs 12 dwords); allocator/setup code must honor per-program metadata.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance3.h`
- **Purpose:** Base-instance arrays variant 3.
- **Important symbols/config:** `code[18]`, `di_data=0x800...`, `write_vdm=0xc300...`, `flush_vdm=0x214...`.
- **Dependencies:** Same helper macros and memory packing assumptions.
- **Integration role:** Highest-index permutation for base-instance indirect arrays.
- **Risks/study notes:** Suffix “3” does not imply a single fixed DI literal across families; track exact macro values per file.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance_drawid0.h`
- **Purpose:** Base-instance arrays plus draw-id propagation variant 0.
- **Important symbols/config:** Same `code[18]` skeleton as base-instance, but key op is `ptemp[3] = ptemp[3] + const[3]` (drawid path) instead of zeroing.
- **Dependencies:** Same runtime plus expectation that `const[3]` carries draw-id increment/context.
- **Integration role:** Used when draw ID must be emitted/advanced with indirect array draws.
- **Risks/study notes:** One-instruction semantic delta (`+ const[3]`) materially changes vertex input behavior; easy to miss in review.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance_drawid1.h`
- **Purpose:** Drawid-enabled base-instance arrays variant 1.
- **Important symbols/config:** `code[18]`, `write_vdm=0x430...`, `flush_vdm=0x214...`, drawid add op preserved.
- **Dependencies:** Same as drawid0 plus variant-1 temp mapping.
- **Integration role:** Permutation for drawid + base-instance with alternative register layout.
- **Risks/study notes:** Keep variant coupling with non-drawid/base-instance families explicit in selector tables.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance_drawid2.h`
- **Purpose:** Drawid-enabled base-instance arrays variant 2.
- **Important symbols/config:** `code[18]` with `temp[3..5]` path; `write_vdm=0x830...`, `flush_vdm=0x194...`.
- **Dependencies:** Same macro/runtime contracts.
- **Integration role:** One of four drawid+base-instance array permutations used by command setup.
- **Risks/study notes:** Temp and constant index shifts mean symbolic decompilation is safer than manual opcode comparison.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_arrays_base_instance_drawid3.h`
- **Purpose:** Drawid-enabled base-instance arrays variant 3.
- **Important symbols/config:** `di_data=0x800...`, `write_vdm=0xc300...`, `flush_vdm=0x214...`, drawid add op retained.
- **Dependencies:** Same helper set as peers.
- **Integration role:** Final permutation in drawid array+base-instance family.
- **Risks/study notes:** Shares code shape with non-drawid variant except one arithmetic op; tests should assert drawid behavior, not just command submission success.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements0.h`
- **Purpose:** Indexed indirect draw PDS program (`ARB_draw_indirect_elements`), variant 0.
- **Important symbols/config:** `code[21]`, `7` const mappings; handles index address math (`idx_stride`, `idx_base`, `idx_header`), writes VDM/flush at `buffer+12/+14`.
- **Dependencies:** Same base helpers plus additional caller inputs for index metadata and `num_views`.
- **Integration role:** Computes indexed indirect command payload, stores intermediate words, loads/forwards final DOUT packet.
- **Risks/study notes:** More packed fields increase offset risk; immediates include both 32-bit and 64-bit slots (`+2`, `+8`, `+10`).

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements1.h`
- **Purpose:** Indexed indirect draw variant 1.
- **Important symbols/config:** `code[21]` with shifted temp indices; `di_data=0x600...`, `write_vdm=0x205...`, `flush=0x396...`.
- **Dependencies:** Same as elements0.
- **Integration role:** Alternate register/layout permutation for indexed indirect setup.
- **Risks/study notes:** Different `write_vdm/flush` literals from variant0 imply different command template bits, not just register renumbering.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements2.h`
- **Purpose:** Indexed indirect draw variant 2.
- **Important symbols/config:** `code[21]` with `temp[0]`-centric MAD path; `write_vdm=0x185...`, `flush=0x316...`.
- **Dependencies:** Same shared infrastructure.
- **Integration role:** Permutation endpoint for indexed indirect elements commands.
- **Risks/study notes:** Non-uniform temp-size metadata across variants means static assumptions about scratch usage are unsafe.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements3.h`
- **Purpose:** Indexed indirect draw variant 3.
- **Important symbols/config:** `di_data=0x800...`, `write_vdm=0x1c500...`, `flush=0x316...`.
- **Dependencies:** Same helper macros and caller-managed data segment layout.
- **Integration role:** Highest variant for indexed indirect without base-instance/drawid extension.
- **Risks/study notes:** Literal changes are subtle hex deltas; selector bugs will compile fine but break at runtime.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance0.h`
- **Purpose:** Indexed indirect with base-instance fields, variant 0.
- **Important symbols/config:** `code[23]` adds ptemp base-instance ops before index math; uses `write_vdm=0x205...`, `flush=0x396...`.
- **Dependencies:** Same as elements0 plus base-instance-related temp/const inputs.
- **Integration role:** Extends indexed indirect packet assembly to include base-instance payload.
- **Risks/study notes:** Instruction count jump (21→23) and reordered prep steps mean this is not a drop-in for non-base-instance paths.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance1.h`
- **Purpose:** Base-instance indexed indirect variant 1.
- **Important symbols/config:** Same `code[23]` pattern with temp register shift; same VDM/flush literals as base_instance0.
- **Dependencies:** Same macros/runtime contracts.
- **Integration role:** Variant permutation for base-instance indexed indirect draws.
- **Risks/study notes:** Similar literals but different temp mapping; wrong pairing likely yields malformed per-draw values.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance2.h`
- **Purpose:** Base-instance indexed indirect variant 2.
- **Important symbols/config:** `di_data=0x800...`, `write_vdm=0x1c500...`, `flush=0x316...`, `code[23]`.
- **Dependencies:** Same helper/memory interfaces.
- **Integration role:** Alternative command-template permutation for indexed base-instance path.
- **Risks/study notes:** VDM/flush literals align with non-base-instance variant2 family, suggesting shared hardware mode; selectors should encode this explicitly.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance3.h`
- **Purpose:** Base-instance indexed indirect variant 3.
- **Important symbols/config:** `di_data=0x800...` but `write_vdm=0x205...`, `flush=0x396...`; `code[23]`.
- **Dependencies:** Same standard PDS dependencies.
- **Integration role:** Final base-instance indexed permutation.
- **Risks/study notes:** Mixed pattern (`0x800...` DI with `0x205...` write) shows variants are not monotonic by suffix.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance_drawid0.h`
- **Purpose:** Indexed indirect + base-instance + drawid variant 0.
- **Important symbols/config:** `code[23]`; drawid op uses `ptemp[3] + const[3]`; constant map shifts (MAD now references `const[4]/[6]/[8]/[10]`); idx field offsets differ (`idx_stride +4`, `idx_header +5`, `idx_base +6`, `num_views +8`).
- **Dependencies:** Same helpers; stronger dependence on precise constant-slot contract.
- **Integration role:** Specialized permutation when both base-instance and drawid are needed for indexed indirect draws.
- **Risks/study notes:** Data-segment layout differs from non-drawid elements headers; wrong writer macros will scramble fields.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance_drawid1.h`
- **Purpose:** Drawid-enabled indexed base-instance variant 1.
- **Important symbols/config:** Same `code[23]` family; `write_vdm=0x205...`, `flush=0x396...`; shifted temps vs drawid0.
- **Dependencies:** Same runtime helpers and packed-buffer ABI.
- **Integration role:** Variant-1 register mapping for drawid+base-instance indexed indirect.
- **Risks/study notes:** Despite similar literals, operand register shifts alter semantics; binary-diff-only review is insufficient.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance_drawid2.h`
- **Purpose:** Drawid-enabled indexed base-instance variant 2.
- **Important symbols/config:** `di_data=0x800...`, `write_vdm=0x1c500...`, `flush=0x316...`; drawid op retained.
- **Dependencies:** Same as other drawid/base-instance/elements permutations.
- **Integration role:** High-end permutation for indexed indirect with drawid/base-instance state.
- **Risks/study notes:** Variant2 uses reduced temp-segment raw size metadata vs some siblings; scheduler/allocator should read program metadata, not assume fixed size.

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_programs/pvr_draw_indirect_elements_base_instance_drawid3.h`
- **Purpose:** Drawid-enabled indexed base-instance variant 3.
- **Important symbols/config:** `di_data=0x800...`, `write_vdm=0x205...`, `flush=0x396...`; `code[23]`.
- **Dependencies:** Same PDS integration surface (`pvr_psc_program_output`, `memcpy`, debug/cache macros).
- **Integration role:** Final permutation in this group; selected by state-combination logic in Vulkan draw path.
- **Risks/study notes:** This family is highly auto-generated and repetitive; safest maintenance path is regenerating from `.pds` source, not hand-editing headers.

