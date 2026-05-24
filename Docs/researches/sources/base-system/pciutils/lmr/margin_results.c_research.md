# Research: sources/base-system/pciutils/lmr/margin_results.c

Source group: `group-004318-37fce316f6ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/pciutils/lmr/lmr.h](/home/sansha/Github/learn_archlinux/sources/base-system/pciutils/lmr/lmr.h)
- **Purpose:** Central API/ABI header for `pcilmr` lane margining: shared constants, structs, enums, and function declarations across parsing, hardware prep, execution, logging, and reporting.
- **Important symbols/config:** `margin_ui[]` (UI ps per speed tier), grading baselines (`margin_ew_*`, `margin_eh_*`), core models (`margin_dev`, `margin_params`, `margin_results`, `margin_link_args`), and status enums (`margin_test_status`, `margin_step_exec_sts`).
- **Dependencies:** `pciutils.h` types/APIs (`pci_dev`, `pci_access`, capability access helpers), C stdbool/stdint-like typedefs from pciutils.
- **Integration role:** Defines the contract used by `margin.c` (engine), `margin_hw.c` (link prep), `margin_args.c` (CLI mapping), `margin_log.c` (telemetry), `margin_results.c` (grading/output).
- **Risks:** Many fixed-size arrays (`recvs[6]`, `lanes[32]`) rely on caller-side bounds discipline; several fields are tightly coupled to PCIe 5.0 semantics and speed indexing assumptions.
- **Study notes:** Receiver numbering is logical (`1..6`, with `6` as upstream Rx(F)); lane reversal is explicitly modeled and corrected for user-facing output.

### [sources/base-system/pciutils/lmr/margin.c](/home/sansha/Github/learn_archlinux/sources/base-system/pciutils/lmr/margin.c)
- **Purpose:** Core margining execution engine: encode/decode LMR commands, read receiver capabilities, run per-lane stepping loops, and produce `margin_results`.
- **Important symbols/config:** Command bitfield macros (`LMR_CMD_*`, `LMR_PLD_*`), report/set op macros (`REPORT_*`, `SET_ERROR_LIMIT`, `GO_TO_NORMAL_SETTINGS`), and execution functions (`margin_test_lanes`, `margin_test_receiver`, `margin_test_link`).
- **Dependencies:** PCI config read/write (`pci_read_word`, `pci_write_word`), wrapper prep/restore from `margin_hw.c`, logging hooks from `margin_log.c`, structures from `lmr.h`.
- **Integration role:** Sits between parsed user intent (`margin_link_args`) and final reporting; it is the only unit that actually drives margining commands over hardware.
- **Risks:** Limited validation of device-reported step counts/offsets before division and indexing; many `margin_set_cmd` calls ignore return status during cleanup/setup; implicit timing assumptions (`msleep(10)` and dwell-based waits) may be fragile on slow/quirky hardware.
- **Study notes:** Lane reversal fallback is capability-read driven (try normal lane 0, then reversed lane max-1). Hardware quirk path currently special-cases Intel Ice Lake Rx(A) voltage offset and grading mode.

### [sources/base-system/pciutils/lmr/margin_args.c](/home/sansha/Github/learn_archlinux/sources/base-system/pciutils/lmr/margin_args.c)
- **Purpose:** CLI parser and link selection logic for modes `--margin`, `--full`, `--scan`-adjacent plumbing (actual scan mode handling is external).
- **Important symbols/config:** `usage`, `margin_parse_util_args`, per-link parser `parse_dev_args`, graded threshold option `-g`, defaults (`error_limit=4`, `dwell_time=1`, `parallel_lanes=1`).
- **Dependencies:** `getopt`, pciutils filter/capability APIs, link discovery/validation from `margin_hw.c`, constants `margin_ui[]` for `%UI -> ps` conversion.
- **Integration role:** Converts raw CLI into `margin_link[]` + shared `margin_com_args`, including auto-discovery in FULL mode and per-link overrides in MARGIN mode.
- **Risks:** `parse_csv_arg` has no bounds checks against destination arrays; widespread `atoi` use means weak range/error handling; `strtok` mutates option strings and assumes writable argument buffers.
- **Study notes:** `-g` grammar supports receiver/direction scoped grading overrides with unit parsing (`ps`, `%`, implicit mV for voltage); validation is strict on full-string consumption.

### [sources/base-system/pciutils/lmr/margin_hw.c](/home/sansha/Github/learn_archlinux/sources/base-system/pciutils/lmr/margin_hw.c)
- **Purpose:** Hardware/topology validation and safe pre/post conditioning of links before margining.
- **Important symbols/config:** quirk table `special_hw`, topology helpers (`margin_port_is_down`, `margin_find_pair`, `margin_verify_link`), state control (`margin_prep_link`, `margin_restore_link`).
- **Dependencies:** PCIe/PM capability registers and bit masks (`PCI_EXP_*`, `PCI_PM_*`, `PCI_LMR_*`), wrapper types from `lmr.h`.
- **Integration role:** Gatekeeper for whether margining can run; ensures link speed class (Gen4/5/6), correct downstream/upstream pairing, D0 state, LMR caps on both ends, and ASPM/autonomous controls.
- **Risks:** Restore path uses mask constants that should be reviewed carefully for correctness (`SET_REG_MASK` use with ASPM/autonomous bits); prep/restore assumes register writes succeed without post-verify on all fields.
- **Study notes:** Retimer count is inferred from `LNKSTA2` bits and drives receiver enumeration count in later stages.

### [sources/base-system/pciutils/lmr/margin_log.c](/home/sansha/Github/learn_archlinux/sources/base-system/pciutils/lmr/margin_log.c)
- **Purpose:** Logging/formatting layer for link metadata, receiver capabilities, progress ETA, and hardware quirk notices.
- **Important symbols/config:** globals `margin_global_logging`, `margin_print_domain`; helpers `margin_log_bdfs`, `margin_log_link`, `margin_log_margining`.
- **Dependencies:** `stdio`/`vprintf`, lane/receiver metadata structs from `lmr.h`.
- **Integration role:** Non-functional observability surface consumed by parser/execution/results paths; progress logs are tied to execution loop state.
- **Risks:** Global mutable flags are process-wide and not thread-safe; progress renderer emits ANSI control sequences unconditionally when verbosity is enabled.
- **Study notes:** Progress formatter compacts contiguous lane ranges and computes both current-lane ETA and total ETA using shared `steps_utility`.

### [sources/base-system/pciutils/lmr/margin_results.c](/home/sansha/Github/learn_archlinux/sources/base-system/pciutils/lmr/margin_results.c)
- **Purpose:** Post-processing and presentation of margin outcomes to terminal and CSV, including pass/fail/perfect grading.
- **Important symbols/config:** `lane_rating` state machine (`FAIL/PASS/PERFECT/INIT`), reference thresholds (`margin_ew_*`, `margin_eh_*`), status strings (`NAK/LIM/THR`), `margin_results_print_brief`, `margin_results_save_csv`.
- **Dependencies:** runtime results from `margin.c`, grading overrides from parsed args, UI constants from header, standard IO/time libs.
- **Integration role:** Final user-facing output stage; interprets step counts into physical units (`ps`, `mV`), applies independent/non-independent direction rules, and persists per-receiver CSV artifacts.
- **Risks:** Relies on `link_speed - 4` indexing into 3-element arrays; duplicated grading/math logic between print and CSV paths can drift over time; CSV path assembly assumes caller-provided directory validity.
- **Study notes:** If vendor omits max offsets, tool still reports using fallback maxima (50% UI / 500 mV) and warns that absolute-unit values are less reliable than raw steps.

