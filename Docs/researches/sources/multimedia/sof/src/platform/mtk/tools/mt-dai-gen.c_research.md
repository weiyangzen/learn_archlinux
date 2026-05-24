# Research: sources/multimedia/sof/src/platform/mtk/tools/mt-dai-gen.c

Source group: `group-026067-821ece756595`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mtk/tools/README.txt`

- **Purpose**
  - Explains a host-side MTK AFE generator workflow that converts existing MTK AFE platform C definitions into Zephyr Devicetree (`.dts`) fragments.
  - Frames this as a compatibility bridge from legacy C-struct configuration to Zephyr’s DTS-first model.

- **Important symbols/configuration**
  - Output convention: `afe-<platform>.dts`.
  - Entry command: run `./build.sh` in this directory.
  - Host requirement: `gcc` with `-m32` support.

- **Dependencies**
  - Linux host build/run environment.
  - GCC toolchain capable of 32-bit compilation.

- **Integration role**
  - Generated DTS files are intended to be included directly in Zephyr board devicetree configuration.

- **Risks**
  - Tool is explicitly “klugey”: relies on building/running platform code outside normal target runtime.
  - Missing `-m32` support blocks generation.

- **Study notes**
  - This file establishes intent and constraints; implementation details live in `build.sh` and `mt-dai-gen.c`.

---

### `sources/multimedia/sof/src/platform/mtk/tools/build.sh`

- **Purpose**
  - Builds the `mt-dai-gen` host utility and runs it per platform to emit `afe-*.dts`.

- **Important symbols/configuration**
  - Default platform set when no args: `mt8195 mt8188 mt8186`.
  - Source inputs per platform:  
    - `src/platform/$p/lib/dai.c`
    - `src/platform/$p/afe-platform.c`
  - Include paths pull from shared SOF headers, POSIX host headers, host arch headers, and platform headers.
  - Defines:
    - `RELATIVE_FILE="mt-dai-gen.c"`
    - `CONFIG_CORE_COUNT=1`
    - `CONFIG_IPC_MAJOR_3=1`
  - Ensures `uuid-registry.h` exists locally (`touch`), then adds `-I.`.
  - Build flags: `-g -Wall -Werror -m32`.

- **Dependencies**
  - POSIX shell.
  - GCC with 32-bit mode.
  - SOF tree layout relative to script (`SOF=../../../..`).

- **Integration role**
  - Automates per-platform DTS generation pipeline used by Zephyr board configuration.
  - Couples host tool to exact SOF platform source/header structure.

- **Risks**
  - Hardcoded relative paths and platform names can drift as tree/layout evolves.
  - `-Werror` and cross-version GCC warning differences may break builds.
  - `-m32` requirement is a portability constraint on modern hosts.
  - `uuid-registry.h` is stubbed via `touch`; semantic expectations from includes are bypassed.

- **Study notes**
  - Key practical entrypoint for reproducing outputs and validating platform coverage.
  - Good place to extend if adding new MTK platforms.

---

### `sources/multimedia/sof/src/platform/mtk/tools/mt-dai-gen.c`

- **Purpose**
  - Host executable that initializes MTK DAI/AFE platform data and emits DTS nodes for each AFE memif.

- **Important symbols/configuration**
  - Externals consumed from platform code:
    - `mtk_afe_platform`
    - `lib_dai`
    - `dai_init(struct sof *sof)`
  - Local compatibility hooks/stubs:
    - `printf_()` debug hook
    - `int afe_dai_driver;`
    - global `struct sof sof;`
  - Assertion macro `CHECK(...)` aborts via null dereference on failure.
  - Core helpers:
    - `symify()` lowercases/validates symbol-safe names.
    - `print_fld()` emits `<addr shift bits>` field tuples with skip/default logic.
    - `msbaddr()` resolves optional MSB register address.
  - Main flow:
    - Run `dai_init`.
    - Capture `afe_base_addr`.
    - Build DAI index → memif mapping via `handshake >> 16`.
    - Enforce mapping invariants (`idx == num_dais`, uniqueness checks).
    - For each `memif_datas[i]`, find `dai_id`, infer direction (`UL` vs `DL`), and emit DTS properties (`base/cur/end`, control fields, flags).

- **Dependencies**
  - SOF/MTK platform structures and initialization semantics from linked platform C files.
  - Assumes naming conventions in `m->name` (`UL`/`DL`) and handshake encoding conventions in FIFO metadata.

- **Integration role**
  - Translates runtime/platform-internal metadata into static DTS declarations consumed by Zephyr + MTK AFE driver macros.
  - Preserves kernel-driver-visible DAI ordering and emits register addresses offset by `base_addr`.

- **Risks**
  - Strong hidden contract reliance:
    - DAI order immutability.
    - Handshake high-word carrying memif index.
    - `UL`/`DL` substrings for direction.
  - Fixed buffer sizes (`dai_memif[64]`, `char sym[64]`) guarded by checks but still hard limits.
  - `CHECK` crash behavior is intentionally harsh and non-recoverable.
  - Field elision logic is union-based across inconsistent legacy default conventions; may omit data if conventions change.
  - No explicit return from `main` (relies on C default behavior in practice).

- **Study notes**
  - Most important logic to verify across new platforms: DAI↔memif mapping assumptions and field skip conditions in `print_fld()`.
  - Comments document historical quirks well; treat them as part of the tool’s behavioral spec.

