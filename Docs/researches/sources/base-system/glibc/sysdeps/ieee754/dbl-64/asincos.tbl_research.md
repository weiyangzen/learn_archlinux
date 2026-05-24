# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/asincos.tbl

Source group: `group-002727-ecaacdd1899e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/Makefile](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/Makefile)
- **Purpose:** Per-subdir build tuning for dbl-64 math/stdio pieces.
- **Important config/symbols:**
  - `ifeq ($(subdir),math)`: applies math-specific compiler flags.
  - `CFLAGS-branred.c += $(config-cflags-nofma)` and `CFLAGS-e_sqrt.c += $(config-cflags-nofma)`: force no-FMA for numerically sensitive routines.
  - `CFLAGS-s_llround.c += -fno-builtin-lround`: prevents builtin substitution where symbol aliasing to `lround` matters.
  - `ifeq ($(subdir),stdio-common)` + `fmt-xscanf-real-convs += double`: enables `double` scanf real-conversion path.
- **Dependencies:** glibc build-system vars (`subdir`, `config-cflags-nofma`, `fmt-xscanf-real-convs`), compiler behavior around builtins/FMA.
- **Integration role:** Guards numerical reproducibility and ABI/symbol behavior in IEEE754 dbl-64 implementations.
- **Risks:** Removing these flags can introduce silent accuracy/rounding drift or aliasing-related behavioral changes.
- **Study notes:** Track where `branred.c`, `e_sqrt.c`, and `s_llround.c` are consumed to see exact failure modes these flags prevent.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/asincos.tbl](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/asincos.tbl)
- **Purpose:** Large precomputed coefficient/data table for `arcsin`/`arccos` in IBM Accurate Mathematical Library path.
- **Important symbols/configuration:**
  - `asncs` defined as `static const union { int4 i[5136]; double x[2568]; }`.
  - Two layout variants under `BIG_ENDI` and `LITTLE_ENDI`; values are word-swapped equivalents for identical doubles.
- **Dependencies:** Requires `int4` typedef and endianness macros; consumed by asin/acos algorithm code that interprets structured blocks from `asncs.x` (or raw words).
- **Integration role:** Supplies high-precision segmented approximation data, avoiding runtime generation and preserving bitwise stability.
- **Risks:** Extremely fragile manual data; any edit/endian mismatch corrupts approximations. Header-style `static const` can duplicate storage per translation unit if included broadly.
- **Study notes:** Next step is mapping entry stride/field semantics in caller code (how each 10–12-word chunk is used in polynomial/range-reduction stages).

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/atnat.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/atnat.h)
- **Purpose:** Shared constants/coefficient header for atan-family logic (name/comment indicate `atan` support).
- **Important symbols/configuration:**
  - `#define M 4`, `u9[M]` tiny correction-term array.
  - Polynomial coeff sets:
    - `d3..d13` (“polynomial I”).
    - `f3..f19` plus split residuals `ff3/ff5/ff7/ff9` (“polynomial II”).
  - Core constants: `HPI`, `MHPI`, `HPI1`, `A..E`, and many `U*` tiny error-control terms.
  - Macro aliases expose `.d` as plain doubles (`#define A a.d`, etc.).
- **Dependencies:** `mynumber` type with integer-word initializer and `.d` double member; endianness macros.
- **Integration role:** Encodes exact IEEE bit patterns for stable polynomial evaluation and argument-reduction compensation.
- **Risks:** BIG/LITTLE duplicated literal blocks can drift; changing decimal comments is harmless but changing hex words changes numerics. `static const` in header implies per-TU internal copies.
- **Study notes:** Verify callers’ use of `U21..U32` and `u9[]` to understand error-budget splitting strategy.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/atnat2.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/atnat2.h)
- **Purpose:** atan2-oriented companion constants/coefs (module name `atnat2.h`).
- **Important symbols/configuration:**
  - `#define MM 5`, `ud[MM]` ultra-small correction table.
  - Reuses polynomial families (`d*`, `f*`, `ff*`) plus atan2-specific angle constants:
    - `opi/mopi`, `hpi/mhpi`, `qpi/mqpi`, `tqpi/mtqpi`, and low-part corrections `opi1/hpi1`.
  - Scaling helpers: `two500`, `twom500` for extreme-magnitude handling.
  - Fine correction constants: `u1..u8`, `u91..u94`, `ua1/ua2`, `ub/uc`, `ue`.
- **Dependencies:** Same `mynumber` and endianness infrastructure as `atnat.h`.
- **Integration role:** Supports quadrant resolution and robust handling of very large/small ratios in `atan2` paths.
- **Risks:** Precision depends on exact bit literals and coherent low/high-part constants (`opi` + `opi1`, etc.); any mismatch can create quadrant-edge errors.
- **Study notes:** Inspect atan2 caller branches for where `two500/twom500` trigger and how `ud[]` depth (`MM=5`) is consumed versus `atnat.h`’s `M=4`.

