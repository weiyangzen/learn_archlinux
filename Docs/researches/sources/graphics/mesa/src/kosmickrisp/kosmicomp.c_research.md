# Research: sources/graphics/mesa/src/kosmickrisp/kosmicomp.c

Source group: `group-021582-824363615132`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/kosmickrisp/.clang-format`

- **Purpose**: Local formatting override for `kosmickrisp`, inheriting parent style and changing a few C formatting behaviors.
- **Important configuration**
  - `BasedOnStyle: InheritParentConfig`: starts from repo/global Mesa formatting baseline.
  - `ColumnLimit: 80`: enforces narrow line width.
  - `AlignConsecutiveBitFields: true`: aligns bitfield declarations for readability.
  - `BreakStringLiterals: false`: avoids auto-splitting long string literals.
  - `SpaceBeforeParens: ControlStatementsExceptControlMacros`: style choice around control-flow parentheses.
- **Dependencies / integration role**: Consumed by `clang-format`; affects contributor/editor auto-format behavior in this subtree.
- **Risks**
  - Divergence from parent style can create churn in mixed-directory edits.
  - `BreakStringLiterals: false` may preserve overlong strings if present.
- **Study notes**
  - Treat this as a minimal override file; parent config still governs most rules.
  - Useful signal that this subtree expects strict 80-column C style.

---

## FILE: `sources/graphics/mesa/src/kosmickrisp/kosmicomp.c`

- **Purpose**: Small command-line shader tool that loads SPIR-V, converts to NIR, runs NIR optimization/lowering passes, then emits Metal Shading Language (MSL).
- **Important symbols / flow**
  - `load_spirv(...)`: reads `.spv` bytes/words into heap buffer and validates SPIR-V magic.
  - `debug_callback(...)`: hooks SPIR-V-to-NIR debug output.
  - `optimize(nir_shader *nir)`: key integration point; runs Metal-targeted preprocess and many NIR lowering/cleanup passes (explicit IO, shared memory layout handling, system values, const scalarization, etc.).
  - `stage_from_filename(...)`: infers shader stage via filename tokens (`.frag.`, `.vert.`, `.comp.`).
  - `main(...)`: orchestration pipeline: read SPIR-V -> `spirv_to_nir` -> print NIR pre/post optimization -> `nir_to_msl` -> print MSL.
- **Dependencies**
  - Mesa NIR/SPIR-V/MSL stack (`spirv_to_nir`, NIR passes, `nir_to_msl`, GLSL type helpers, `ralloc`).
  - Standard C runtime (`stdio`, memory/file/string/error APIs; some appear indirectly included).
- **Integration role**
  - Likely a developer/test utility in the `kosmickrisp` subtree to validate shader translation and inspect intermediate IR.
  - Bridges SPIR-V front-end and MSL back-end behavior with explicit pass sequencing.
- **Risks / issues visible in snippet**
  - Likely bug: `if (*words[0] != 0x07230203)` should be `if ((*words)[0] != ...)`; current form dereferences wrong expression.
  - File opened with `"r"` not `"rb"`; binary portability issue on non-POSIX platforms.
  - No `fclose(input)` and no cleanup on several error paths (`words` leak).
  - `realloc` result assigned directly; failure would lose original pointer.
  - Stage inference by filename is fragile; valid shaders without naming convention fail.
  - Missing explicit includes for `errno.h`, `string.h`, `stdlib.h`, `assert.h` may rely on transitive includes.
- **Study notes**
  - Pass order in `optimize()` is the main research target; it captures assumptions for MSL backend readiness.
  - Compare this pass pipeline with other Mesa shader tools to identify deliberate deltas/workarounds.
  - Check whether this is intentionally diagnostic (printing NIR twice) versus production path.

---

## FILE: `sources/graphics/mesa/src/kosmickrisp/meson.build`

- **Purpose**: Build wiring for `kosmickrisp` components and `kosmicomp` executable.
- **Important symbols / configuration**
  - `subdir(...)`: includes `bridge`, `compiler`, `util`, `clc`, `libkk`, `vulkan`.
  - `executable('kosmicomp', files('kosmicomp.c'), ...)`.
  - `dependencies`: `idep_nir`, `idep_vtn`, Vulkan runtime/util headers.
  - `link_with: [libkk]`: links local library.
  - `link_args: ['-Wl,-undefined,dynamic_lookup']`: linker behavior tweak.
- **Dependencies / integration role**
  - Integrates `kosmicomp` into Mesa’s Meson graph with NIR/SPIR-V and Vulkan header dependencies.
  - `libkk` appears to provide project-specific runtime/compiler support used by this toolchain.
- **Risks**
  - `-undefined,dynamic_lookup` is platform/linker-specific (notably Apple-style); portability may depend on conditional handling elsewhere.
  - If `libkk` ABI or NIR interfaces move, this executable is tightly coupled and may break quickly.
- **Study notes**
  - Verify where `libkk` exports MSL/NIR bridge functionality expected by `kosmicomp`.
  - Check higher-level Meson files for platform guards around linker args.

