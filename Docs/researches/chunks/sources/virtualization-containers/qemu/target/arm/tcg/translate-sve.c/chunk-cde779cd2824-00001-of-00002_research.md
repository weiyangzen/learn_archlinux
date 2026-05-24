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
