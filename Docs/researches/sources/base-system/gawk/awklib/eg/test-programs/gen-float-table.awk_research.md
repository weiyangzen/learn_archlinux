# Research: sources/base-system/gawk/awklib/eg/test-programs/gen-float-table.awk

Source group: `group-002119-b3a74c08370f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/awklib/eg/test-programs/gen-float-table.awk`
- **Purpose:** Generates a truth table for comparisons involving IEEE-754 edge values (`NaN`, signed `NaN` construction path, `+Inf`, `-Inf`) in `gawk`.
- **Important symbols/config:**  
  - Comparison wrappers: `eq/ne/lt/le/gt/ge`.  
  - `names` (`== != < <= > >=`) and `funcs` (`eq ne lt le gt ge`) are parallel arrays.  
  - Dynamic dispatch via `@the_func(...)` (gawk-specific indirect function call).  
  - Special values built with `sqrt(-1)` and `log(0)`.
- **Dependencies:** Requires `gawk` with math builtins (`sqrt`, `log`) and support for indirect calls (`@funcname`).
- **Integration role:** Serves as an executable example under `awklib/eg/test-programs`, likely used to document/verify floating-point comparison behavior in AWK and compare with equivalent C/Python generators.
- **Risks/quirks:**  
  - `NaN`/`Inf` text formatting (`%g`) is implementation-dependent (`nan`, `-nan`, `inf`, etc.).  
  - `@the_func` is non-portable to non-gawk awk variants.  
  - Loop style `for (i = 1; i in values; i++)` assumes dense numeric indices.
- **Study notes:** Expected IEEE behavior dominates: comparisons with `NaN` are false except `!=` true; infinities compare normally against finite values and each other.

### `sources/base-system/gawk/awklib/eg/test-programs/gen-float-table.c`
- **Purpose:** C reference implementation of the same float-comparison truth-table generator.
- **Important symbols/config:**  
  - Macro `def_func(name, op)` defines six comparator functions.  
  - `functions[]` maps printable operator strings to function pointers.  
  - `values[]` and `compare[]` contain `NaN`, signed `NaN` expression, `+Inf`, `-Inf`, plus finite `2.0` in `compare`.
- **Dependencies:** Standard C headers `stdio.h`, `math.h`, `stdbool.h`; links against math library on many toolchains (`-lm`).
- **Integration role:** Baseline/native-language comparator for validating how AWK/Python outputs align with C floating-point semantics on the platform.
- **Risks/quirks:**  
  - `sqrt(-1)` / `log(0.0)` rely on libm/domain behavior; may raise FP exceptions or set errno.  
  - Printed spellings of special floats vary by libc.  
  - `-sqrt(-1)` does not guarantee a distinguishable signed NaN in output/behavior.
- **Study notes:** Function-pointer table keeps operator iteration explicit and stable; behavior should match IEEE comparisons, useful for cross-language diffing.

### `sources/base-system/gawk/awklib/eg/test-programs/gen-float-table.py`
- **Purpose:** Python version of the same generated comparison table for special floating-point values.
- **Important symbols/config:**  
  - `nan = float('NaN')`, `inf = float('Inf')`.  
  - Comparator helpers `eq/ne/lt/le/gt/ge`.  
  - `func_map` dictionary maps operator labels to comparator callables.  
  - Iterates all `values x compare x operators` and prints `%g`-formatted rows.
- **Dependencies:** Python runtime with `math` module (though special values are created via `float(...)`).
- **Integration role:** Third language reference to compare against AWK and C outputs, highlighting semantic consistency or runtime-format differences.
- **Risks/quirks:**  
  - Dict iteration order is relied upon for output ordering (stable in modern Python, historically not guaranteed).  
  - `-nan` is still NaN semantically; sign visibility is runtime/format-dependent.  
  - `%g` rendering of NaN/Inf can vary (`nan` vs `NaN`, etc.).
- **Study notes:** Python’s float comparisons should mirror IEEE rules; this script is a quick portability/consistency check rather than a numerical computation tool.

