# Research: sources/multimedia/sof/src/audio/mixin_mixout/llext/CMakeLists.txt

Source group: `group-025771-fcab5e8c8f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/mixin_mixout/llext/CMakeLists.txt`

### Purpose
Build script for an SOF LLEXT module named `mixin_mixout`, packaging mix-in/mix-out audio component implementations into a loadable extension.

### Important symbols / configuration
- `sof_llext_build("mixin_mixout" ...)`: Declares an extension build target.
- `SOURCES`:
  - `../mixin_mixout.c`
  - `../mixin_mixout_hifi3.c`
  - `../mixin_mixout_hifi5.c`
  - `../mixin_mixout_generic.c`
- `LIB openmodules`: Links against the `openmodules` library set expected by SOF extension builds.

### Dependencies
- SOF build system macro `sof_llext_build`.
- Source files in parent directory implementing common and architecture-specific paths.
- `openmodules` library target provided elsewhere in the build graph.

### Integration role
This file is the LLEXT entry point for compiling the mixin/mixout component variants into one extension artifact, likely selected/used by runtime based on platform/ISA compatibility.

### Risks
- Relative paths (`../...`) are fragile if directory layout changes.
- Inclusion of multiple architecture-specific files in one target can cause symbol/selection issues if guards are incomplete in source.
- Hidden coupling to `openmodules` internals; library API changes could break this target.

### Study notes
- Verify how `sof_llext_build` maps sources to final module metadata.
- Inspect architecture dispatch logic across `hifi3/hifi5/generic` files to confirm no duplicate exported symbols.
- Trace where `openmodules` is defined to understand ABI/runtime expectations.

---

## `sources/multimedia/sof/src/audio/mixin_mixout/llext/llext.toml.h`

### Purpose
Preprocessed TOML configuration header for the `mixin_mixout` LLEXT module, combining platform defaults and module-specific metadata.

### Important symbols / configuration
- `#include <tools/rimage/config/platform.toml>`: Pulls platform-level TOML baseline.
- `#define LOAD_TYPE "2"`: Sets module load type before including module TOML (value semantics defined by SOF/rimage tooling).
- `#include "../mixin_mixout.toml"`: Imports component-specific module config.
- `[module]`
  - `count = __COUNTER__`: Generates a compile-time incremented numeric field.

### Dependencies
- rimage/platform TOML include path and preprocessing flow.
- `mixin_mixout.toml` in parent directory.
- Compiler support for `__COUNTER__`.
- Toolchain that treats this header as TOML template input.

### Integration role
Acts as the metadata composition layer used during image/module packaging, ensuring module config inherits platform defaults and emits required module stanza fields.

### Risks
- `LOAD_TYPE` is stringly typed; incorrect or changed enum mapping can silently misclassify load behavior.
- `__COUNTER__` depends on include/expansion order, so `count` may vary with preprocessing context.
- Tight coupling to external include path (`tools/rimage/...`); build environment changes can break generation.

### Study notes
- Confirm what `LOAD_TYPE "2"` maps to in current SOF loader semantics.
- Check consumers of `[module].count` to see whether deterministic values are required.
- Review `mixin_mixout.toml` to understand final merged metadata fields and precedence.

