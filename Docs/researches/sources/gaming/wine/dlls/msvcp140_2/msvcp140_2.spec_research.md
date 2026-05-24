# Research: sources/gaming/wine/dlls/msvcp140_2/msvcp140_2.spec

Source group: `group-019146-c6a9661dca49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcp140_2/Makefile.in`

- **Purpose**: Build definition for Wine’s `msvcp140_2.dll` module (MSVC runtime companion DLL).
- **Important symbols/configuration**:
  - `MODULE = msvcp140_2.dll`
  - Version metadata:
    - `VER_FILEDESCRIPTION_STR = "Wine runtime library"`
    - `VER_PRODUCTVERSION = 14,50,35719,0`
  - `SOURCES` includes only `math.c`.
- **Dependencies**: Indirectly depends on Wine build system conventions for `Makefile.in`; functional math dependency comes from `math.c`.
- **Integration role**: Declares this DLL as a minimal implementation unit; only one source file means exported surface is mostly controlled by the `.spec`.
- **Risks**:
  - Very limited compiled implementation vs large export list in `.spec` can cause many runtime stubs.
  - Version metadata may matter for app compatibility checks.
- **Study notes**:
  - Track how Wine maps `VER_PRODUCTVERSION` to app compatibility behavior.
  - Compare with other `msvcp140*` DLLs to understand intended API coverage progression.

---

### `sources/gaming/wine/dlls/msvcp140_2/math.c`

- **Purpose**: Implements special math entry points for this DLL, currently only 3D hypotenuse helpers.
- **Important symbols/configuration**:
  - `double __stdcall __std_smf_hypot3(double x, double y, double z)` → `hypot(hypot(x, y), z)`
  - `float __stdcall __std_smf_hypot3f(float x, float y, float z)` → `hypotf(hypotf(x, y), z)`
  - Includes `<math.h>`.
- **Dependencies**:
  - C math library (`hypot`, `hypotf`).
  - ABI/calling convention expectation: `__stdcall` (relevant esp. on i386).
- **Integration role**: Provides concrete implementations for the two non-stub exports declared in `msvcp140_2.spec`.
- **Risks**:
  - Accuracy/overflow behavior depends on platform `hypot/hypotf` semantics.
  - Calling convention mismatch would break binary compatibility on 32-bit if misdeclared elsewhere.
- **Study notes**:
  - Verify behavior against MSVC runtime for edge cases (`NaN`, `Inf`, subnormals, huge magnitude mixes).
  - Confirm Wine test coverage exists for these two functions.

---

### `sources/gaming/wine/dlls/msvcp140_2/msvcp140_2.spec`

- **Purpose**: Export table for `msvcp140_2.dll`, defining ABI-visible functions and architecture-specific symbol forms.
- **Important symbols/configuration**:
  - Large set of `__std_smf_*` special math functions are declared as `stub`.
  - Only implemented exports are:
    - `__std_smf_hypot3` / `___std_smf_hypot3@24` (i386 stdcall decorated)
    - `__std_smf_hypot3f` / `___std_smf_hypot3f@12`
  - Uses `-arch=i386` and `-arch=!i386` to differentiate decorated vs undecorated names and signatures.
- **Dependencies**:
  - Wine spec/loader export mechanism.
  - Corresponding C implementations must exist for non-stub exports (`math.c` currently provides 2).
- **Integration role**: Defines compatibility surface expected by Windows binaries linking against `msvcp140_2`; currently mostly placeholder with minimal live functionality.
- **Risks**:
  - Any app calling stubbed math functions may fail at runtime (stub behavior).
  - ABI mistakes in parameter sizes/order for spec entries can cause hard-to-debug crashes.
  - Coverage gap: many C++17 special math APIs listed but unimplemented.
- **Study notes**:
  - Prioritize implementation order by common app usage telemetry/crash reports.
  - Cross-check each spec signature with upstream MSVC exports to avoid subtle ABI drift.

