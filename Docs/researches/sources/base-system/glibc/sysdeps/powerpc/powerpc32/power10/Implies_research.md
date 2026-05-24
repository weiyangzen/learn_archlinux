# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power10/Implies

Source group: `group-002866-cd185e3a80fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power10/Implies`

- **Purpose**
  - Declares inherited sysdeps layers for the `power10` 32-bit PowerPC port in glibc.
  - In glibc’s sysdeps resolution model, an `Implies` file tells the build system to include additional directories as dependency fallbacks/providers.

- **Important symbols / configuration**
  - No code symbols are defined here.
  - Two implied dependency paths are listed:
    - `powerpc/powerpc32/power9/fpu`
    - `powerpc/powerpc32/power9`
  - This effectively configures `power10` to reuse `power9` (and `power9/fpu`) implementations unless overridden by `power10`-specific files elsewhere.

- **Dependencies**
  - Directly depends on the presence and correctness of:
    - `sysdeps/powerpc/powerpc32/power9/fpu`
    - `sysdeps/powerpc/powerpc32/power9`
  - Indirectly depends on glibc sysdeps ordering/selection behavior.

- **Integration role**
  - Acts as a build-time inheritance bridge between `power10` and existing `power9` sysdeps content.
  - Reduces duplication by reusing prior generation implementations for functions, ABI behavior, and FPU-related routines where compatible.

- **Risks**
  - If `power10` needs behavior divergent from `power9`, missing overrides could silently keep older implementations.
  - Ordering/precedence mistakes in sysdeps can cause unexpected routine selection.
  - Future `power9` changes may unintentionally affect `power10` behavior through this implied linkage.

- **Study notes**
  - Verify which objects/functions are actually selected by inspecting sysdeps resolution output for a `power10` build.
  - Compare `power10` directory contents against implied `power9` dirs to identify intentional overrides vs inherited defaults.
  - Review nearby `Implies` files for adjacent architectures/generations to confirm consistent inheritance patterns.

