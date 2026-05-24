### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00010-of-00020)

**Purpose**
- This chunk is generated test oracle data for complex inverse hyperbolic sine (`casinh`) in glibc `libm`.
- It records expected outputs and FP-exception expectations for many input pairs, not implementation code.

**Important symbols / configuration visible in chunk**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Line structure is consistent:  
  `= casinh <rounding> <format> <input-re> <input-im> : <output-re> <output-im> : <flags>`

**Dependencies**
- Depends on glibc’s libm test generator/harness and target-specific floating-point format support.
- Depends on runtime/compiler math backend behavior (explicitly visible via `xfail:ibm128-libgcc` cases).

**Integration role**
- Acts as a reference output file used by automated libm validation.
- Verifies numerics across rounding modes and extended formats, including signed zero behavior, subnormals, underflow signaling, and errno behavior.

**Risks / fragility**
- Highly platform-sensitive expectations (especially `intel96`, `m68k96`, `ibm128`).
- `xfail` entries can mask real regressions if not periodically revalidated.
- Tiny hex-difference expectations are brittle to toolchain/math backend changes.
- Very large generated data is hard to review manually; parsing/compare tooling quality matters.

**Study notes from this chunk**
- Coverage concentrates on branch-sensitive regions: near `±1`, near `±0.ffffffp0`, tiny perturbations (`0x1p-23`, `0x1.fp-129`), and signed-zero combinations.
- Imaginary outputs near `±0x1.921fb...p+0` (close to `±π/2`) appear repeatedly for near-branch inputs, matching expected analytic behavior.
- Many cases validate sign propagation of `±0` in outputs, and symmetry patterns for sign-flipped inputs.
- Underflow + `errno-erange-ok` is explicitly checked for tiny components; `inexact-ok` is expected almost everywhere in these boundary cases.
