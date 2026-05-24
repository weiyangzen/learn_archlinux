# Research: sources/virtualization-containers/qemu/target/arm/tcg/translate-sve.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/target/arm/tcg/translate-sve.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/arm/tcg/translate-sve.c/chunk-cde779cd2824-00001-of-00002_research.md` |
| 2 | 262144-276622 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/arm/tcg/translate-sve.c/chunk-cde779cd2824-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cde779cd2824-00001-of-00002`

## [translate-sve.c (chunk 1/2)](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/arm/tcg/translate-sve.c)

- **Purpose**
  - Implements AArch64 SVE/SME instruction translation in QEMU TCG: decoded instructions are turned into IR ops or helper calls.
  - This chunk covers core translator scaffolding plus large instruction families (integer, FP, predicate ops, permutes, and extensive memory/gather/scatter handling).

- **Important symbols/configuration**
  - Decoder hookup: `#include "decode-sve.c.inc"` and many `TRANS_FEAT(...)`/`TRANS_FEAT_NONSTREAMING(...)` entries mapping opcodes to translator functions.
  - Access/feature gates: `sve_access_check`, `sme_enabled_check`, `sme_sm_enabled_check`, `dc_isar_feature(...)`.
  - Context knobs in `DisasContext`: `fpcr_ah`, `is_nonstreaming`, `mte_active[0]`, `be_data`, `align_mem`, `tbid`, `tcma`.
  - Core wrappers to reduce boilerplate:
    - `gen_gvec_ool_*`, `gen_gvec_fpst_*`, `gen_gvec_fn_*` for Z/P register helper dispatch.
    - Predicate flag plumbing via `do_pred_flags`, `do_predtest`, `do_predtest1`.
  - Key tables/constants:
    - `pred_esz_masks`, `dtype_mop`, `dtype_esz`, large helper dispatch matrices (`ldr_fns`, gather/scatter fn tables).
  - Memory/MTE descriptor builder: `make_svemte_desc(...)`.

- **Dependencies**
  - CPU/translator infra: `cpu.h`, `translate.h`, `translate-a64.h`.
  - SVE/SME helper ABI: `helper-sve.h`, `helper-sme.h` (most complex ops delegated out-of-line).
  - TCG backend APIs: `tcg/tcg-op.h` and gvec APIs.
  - FP behavior/state: `fpu/softfloat.h`, `fpstatus_ptr(...)`.

- **Integration role**
  - Central dispatch layer between generated decode and execution helpers.
  - Encodes architectural semantics (feature legality, element sizes, predication, streaming restrictions, FP status flavor, endianness, MTE checks) before emitting TCG IR.
  - Bridges “fast inline” gvec lowering and “slow/complex helper” paths based on op and host capabilities.

- **Risks / sharp edges**
  - Extremely high semantic density; regressions likely when touching feature gates or element-size encoding.
  - Multi-dimensional helper tables (MTE × endianness × type × mode) are easy to index incorrectly.
  - Subtle architectural corner cases handled inline (shift-by-element-size behavior, predicate count decode patterns, CLAST/LAST wrap rules).
  - `MOVPRFX` has explicit TODO limitations; future refactors must preserve current fallback semantics.
  - Nonstreaming/streaming mode toggles (`is_nonstreaming`) are scattered and easy to miss.
  - Chunk ends mid-function (`trans_RAX1`), so crypto tail and remaining translator coverage are incomplete in this view.

- **Study notes**
  - Read in this order: wrapper helpers → `TRANS_FEAT` patterns → one representative group each (predicate logical, FP predicated, contiguous memory, gather/scatter).
  - Track repeated invariants: “feature check first, access check second, emit/helper last”.
  - For memory ops, map `dtype` through `dtype_mop/dtype_esz` and then into helper table selection; that’s the core addressing/type pipeline.

### Chunk 2: `chunk-cde779cd2824-00002-of-00002`

## `sources/virtualization-containers/qemu/target/arm/tcg/translate-sve.c` (chunk `cde779cd2824-00002-of-00002`)

### Purpose in this chunk
Implements SVE/SME instruction translation glue for QEMU TCG, primarily:
- Floating-point convert/round and mixed-precision math ops (`FCVT*`, `BF*`, `FMLA*`, `FDOT/BFDOT/BFMMLA`).
- Predicate selection (`PSEL`).
- Integer/float clamp families (`SCLAMP`, `UCLAMP`, `FCLAMP`).
- SVE2.1/SME2 contiguous/strided vector load-store helpers (`LD1/ST1` variants).

This is decode-to-helper wiring plus some inline TCG IR generation for specific ops.

### Important symbols and configuration
- `TRANS_FEAT(...)`, `TRANS_FEAT_NONSTREAMING(...)`: feature-gated instruction translators.
- Feature gates used heavily: `aa64_sme_or_sve2`, `aa64_sme2_or_sve2p1`, `aa64_sme_sve_bf16`, `aa64_sve_i8mm`, `aa64_sve2p1`, `aa64_sme2`, `aa64_sve_b16b16`.
- FP state mode selection via `s->fpcr_ah ? FPST_AH : FPST_A64` and special `FPST_A64_F16`.
- `trans_PSEL`: computes predicate element index from `rv + imm`, handles power-of-two vs modulo path, endian-adjusted bit-byte extraction.
- Clamp generators:
  - Signed: `gen_sclamp_*`, `gen_sclamp(...)`
  - Unsigned: `gen_uclamp_*`, `gen_uclamp(...)`
  - Use `GVecGen4` tables with scalar/vector/helper fallbacks.
- Load/store core: `gen_ldst_c(...)` with helper dispatch matrix `f_ldst[is_write][be][esz]`, descriptor via `make_svemte_desc(...)`, predicate load, Z-reg base pointer math, and strided encoding behavior.

### Dependencies and coupling
- Depends on TCG IR builders (`tcg_gen_*`), gvec framework (`tcg_gen_gvec_*`, `GVecGen4`), and many `gen_helper_*` runtime helpers.
- Coupled to architectural state in `DisasContext`:
  - feature bits, endian mode (`s->be_data`), MTE activity (`s->mte_active[0]`), FPCR AH mode.
- Uses SVE/SME access checks (`sve_access_check`, `sme_sm_enabled_check`) and address tag-cleaning (`clean_data_tbi`).

### Integration role
Acts as the translation-layer bridge between decoded AArch64 SVE/SME instructions and:
1. Fast-path vector/scalar TCG ops where available.
2. Helper calls for complex semantics, endian-specific memory formats, BF16 behavior, and SME2/SVE2.1 extensions.

### Risks and edge cases visible here
- Feature gating complexity: wrong gate macro would expose/disable instructions incorrectly.
- FP mode branching (`FPST_AH` vs `FPST_A64`) alters numerical behavior; easy regression point.
- `PSEL` index/bit extraction is endian-sensitive (`HOST_BIG_ENDIAN` XOR path).
- Strided `LD1/ST1` has alignment and register-encoding constraints (`zd & 4` invalid for `n==4`, non-temporal bit masked).
- Memory semantics depend on MTE/TBI cleaning and descriptor construction; subtle bugs can affect correctness/security semantics.
- `trans_FCLAMP` asserts `rd == ra` (MOVPRFX optimization not supported here), so upstream decode/optimization assumptions matter.

### Study notes
- Read this chunk with helper implementations (`gen_helper_sme2_*`, `gen_helper_gvec_*`) to understand exact arithmetic and exception behavior.
- Verify how `make_svemte_desc` fields map to runtime memory operation semantics.
- Cross-check feature macros with ARM ISA extension matrix (SVE2, SVE2.1, SME, SME2, BF16, I8MM).
- For debugging translator issues, start from `TRANS_FEAT` entries and trace into `gen_gvec_*` wrappers/helper selection paths.
