# Research: sources/graphics/mesa/docs/drivers/nvk/external_hardware_docs.rst

Source group: `group-020593-ab948fc3f0e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/docs/drivers/nvk/external_hardware_docs.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/drivers/nvk/external_hardware_docs.rst)

- **Purpose:** Curated source map for NVK hardware understanding across command submission, shader ISA, and architecture background, combining official NVIDIA docs with reverse-engineered materials.
- **Important symbols/configuration:** Key operational pointers include `nv_push_dump` (`-D tools=nouveau`), NAK hardware tests (`src/nouveau/compiler/nak/hw_tests.rs` + `-D build-tests=true`), and `nvdisasm_tests.rs` validation against `nvdisasm`.
- **Dependencies:** Heavy reliance on external docs/repos (`open-gpu-doc`, `open-gpu-kernel-modules`, CUDA PTX/binary utilities), community RE tooling (`envyhooks`, `nv-shader-tools`, `envytools`), and research papers/whitepapers.
- **Integration role:** Functions as the reference index for contributors implementing/debugging NVK command streams and NAK ISA behavior; it also points to in-tree tests that convert documentation hypotheses into executable checks.
- **Risks:** Some sources are explicitly stale (old envytools XML names), some are unofficial RE outputs, and some knowledge is effectively gated (NDA latency classes). Cross-source contradictions are possible.
- **Study notes:** Start with official headers/docs, then use RE sources for gaps, and finally validate claims with in-tree hardware/nvdisasm tests before encoding behavior in compiler or driver logic.

## [sources/graphics/mesa/docs/drivers/nvk/hardware_docs.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/drivers/nvk/hardware_docs.rst)

- **Purpose:** Practical NVK command-buffer semantics guide: method packet forms, execution barriers, subchannel-switch behavior, and copy-engine ordering mode.
- **Important symbols/configuration:** `P_IMMD`, `P_MTHD`, `P_0INC`, `P_1INC`; barrier primitives `NVA16F_WFI` / `NV9097_WAIT_FOR_IDLE`; subchannels `SUBC_NV9097` (3D) and `SUBC_NV90C0` (compute); host class `*6F` exception; copy mode `PIPELINED` vs `NON_PIPELINED`.
- **Dependencies:** NVIDIA class headers in-tree (example `src/nouveau/headers/nvidia/classes/cl9097.h`), `open-gpu-doc` method format/semaphore docs, and `open-gpu-kernel-modules` for copy-engine mode semantics; RE test artifacts cited for behavior confirmation.
- **Integration role:** Directly informs pushbuffer emission and synchronization design in NVK, especially barrier/event/pipeline behavior when mixing engines and subchannels.
- **Risks:** Incorrect packet sizing (`P_IMMD` can be 1 or 2 words) can corrupt command streams; misunderstanding `0INC/1INC` changes method targeting; trusting contradictory vendor tooling docs (Blackwell subchannel claim) can lead to wrong hazard assumptions.
- **Study notes:** Treat this as behavior contract plus evidence trail: use cited overlap tests and blob output references to validate assumptions, particularly around cross-engine ordering and Blackwell-era semantics.

