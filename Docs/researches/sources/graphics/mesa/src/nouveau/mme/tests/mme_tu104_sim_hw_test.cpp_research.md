# Research: sources/graphics/mesa/src/nouveau/mme/tests/mme_tu104_sim_hw_test.cpp

Source group: `group-021699-3dab63b5e7c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/graphics/mesa/src/nouveau/mme/tests/mme_builder_test.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/mme/tests/mme_builder_test.cpp)
- **Purpose:** Architecture-agnostic correctness tests for `mme_builder` IR/helpers by running the same generated macro on two simulators (`Fermi` and `TU104`) and comparing results.
- **Important symbols/configuration:** `mme_builder_test` fixture, `sims` vector, `expected[DATA_DWORDS]`, `DATA_ADDR`, `ASSERT_SIM_DATA`, helper `merge(...)`, operand corpora `add_cases`/`mul_cases`.
- **Dependencies:** `mme_runner.h` abstraction, simulator backends (`mme_fermi_sim_runner`, `mme_tu104_sim_runner`), `mme_builder` APIs (`mme_add`, `mme_sub`, `mme_merge`, loops/while, 64-bit mul helpers), GoogleTest.
- **Integration role:** Acts as the broad semantic regression layer for builder ops before/alongside hardware-backed tests; catches cross-backend divergence early.
- **Risks:** Coverage is strong for many arithmetic/control cases, but still example-driven (finite vectors). Some comments are stale/copied (“Fermi can't shift by 0” appears in unrelated tests), which can mislead future maintenance.
- **Study notes:** Good entry point to understand high-level builder DSL (`mme_load`, `mme_imm`, `mme_while`, `_to` mutating forms) without raw ISA details.

### FILE: [sources/graphics/mesa/src/nouveau/mme/tests/mme_fermi_sim_hw_test.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/mme/tests/mme_fermi_sim_hw_test.cpp)
- **Purpose:** Validates Fermi simulator fidelity by decoding macros, simulating them, executing the same macros on real hardware, and asserting memory-equivalent outputs.
- **Important symbols/configuration:** `mme_fermi_sim_test` fixture (`mme_hw_runner` + `::testing::Test`), `SetUp()` with `set_up_hw(FERMI_A, VOLTA_A)`, `test_macro(...)` simulation-vs-hardware oracle, helper `mme_fermi_value_as_reg`.
- **Dependencies:** `mme_runner` hardware harness, `mme_fermi_decode`/`mme_fermi_sim`, Nouveau push methods/classes, `NV9097` method space, GoogleTest.
- **Integration role:** Backend-specific contract test for Fermi ISA semantics (carry behavior, branch delay slot, scratch/state ops, loops/ifs, immediate handling) and driver push submission path.
- **Risks:** Likely copy/paste defects in `add_imm_no_carry` (`v3_*`/`v4_*` asm writes to `v2_*` dst regs), reducing intended assertion quality. `#undef WHILE_TWST` typo leaves `WHILE_TEST` macro defined, creating preprocessor hygiene risk.
- **Study notes:** This file is the best reference for low-level Fermi instruction construction via `mme_fermi_asm` and carry-flag behavior validation (`ADD_IMM` not mutating carry).

### FILE: [sources/graphics/mesa/src/nouveau/mme/tests/mme_runner.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/mme/tests/mme_runner.cpp)
- **Purpose:** Shared execution harness: hardware setup/submission (`mme_hw_runner`) plus pure-sim runners for Fermi/TU104.
- **Important symbols/configuration:** `set_up_hw(min_cls,max_cls)`, `reset_push()`, `submit_push()`, `push_macro()`, `run_macro()`, BO constants (`DATA_BO_ADDR`, `PUSH_BO_ADDR`, `PUSH_SIZE`), syncobj lifecycle.
- **Dependencies:** libdrm (`drmGetDevices2`, `drmCommandWriteRead`, syncobj APIs), Nouveau WS device/context/BO APIs, pushbuffer helpers, Fermi/TU104 decoders+sims.
- **Integration role:** Central glue layer all tests depend on; defines how macros are loaded/called and where result memory lives for assertions.
- **Risks:** Hardware-device discovery is environment-sensitive (render node + NVIDIA PCI + class window). Data BO is only initialized once (`memset(...,139)`), so tests relying on clean memory must explicitly overwrite/verify.
- **Study notes:** Key to understanding test determinism boundaries (what is simulator-owned vs GPU-owned) and where class-specific call paths diverge (`NV9097` vs `NVC597`/`NVC7C0` usage in tests).

### FILE: [sources/graphics/mesa/src/nouveau/mme/tests/mme_runner.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/mme/tests/mme_runner.h)
- **Purpose:** Common test harness interface/types and inline helper utilities for storing MME outputs to memory.
- **Important symbols/configuration:** `mme_runner` abstract base, `mme_hw_runner`, `mme_fermi_sim_runner`, `mme_tu104_sim_runner`, memory constants `DATA_BO_SIZE`/`DATA_DWORDS`, helpers `mme_builder_finish_vec`, `mme_store_*`.
- **Dependencies:** `mme_builder.h`, push headers (`nv_push*`), gtest, Nouveau device info structures.
- **Integration role:** Shared API contract enabling tests to switch between hardware and simulators with identical call shape (`run_macro` + store helpers).
- **Risks:** Forward declaration typo `nouveau_ws_contxt` (unused but confusing); helper store routines assume specific semaphore-method semantics and are tightly coupled to class headers.
- **Study notes:** `mme_store_imm_addr`/`mme_store_compute_imm_addr` explain how tests materialize register values into host-visible BOs via graphics/compute method streams.

### FILE: [sources/graphics/mesa/src/nouveau/mme/tests/mme_tu104_sim_hw_test.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/mme/tests/mme_tu104_sim_hw_test.cpp)
- **Purpose:** TU104/Turing+ simulator-vs-hardware conformance suite, including ISA features beyond Fermi (predication matrix, DRAM ops, DMA, branch/jump behaviors, compute channel interactions).
- **Important symbols/configuration:** `mme_tu104_sim_test` fixture, `SetUp()` with `set_up_hw(TURING_A, UINT16_MAX)`, `test_macro(...)` oracle, `mme_value_as_reg`, large macro-based families (`IF_TEST`, `WHILE_TEST`, comparison tests), channel-specific tests (`NVC597` 3D and `NVC7C0` compute).
- **Dependencies:** `mme_tu104_decode`/`mme_tu104_sim`, `mme_tu104_asm` instruction form, NV class/method headers (`NVC597`, `NVC7C0`), runner infrastructure.
- **Integration role:** Primary validation for modern MME behavior and cross-engine state semantics (3D scratch writes read from compute, FIFOed DMA read barrier behavior).
- **Risks:** Heavy macro metaprogramming can hide subtle mistakes; control-flow tests rely on specific encoding assumptions (e.g., signed branch offsets packed into immediates). Hardware-conditional behavior (`BLACKWELL_A` FIFO config path) means partial coverage depends on test GPU generation.
- **Study notes:** Best source to map high-level builder control structures to TU104 ISA effects (`pred_mode`, dual ALU/out slots, `JAL`/`BEQ`, `mme_exit_if`, `dread/dwrite`, DMA method sequencing).

