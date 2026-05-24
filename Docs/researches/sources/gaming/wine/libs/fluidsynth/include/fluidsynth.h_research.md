# Research: sources/gaming/wine/libs/fluidsynth/include/fluidsynth.h

Source group: `group-020046-b99d32e61d40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/fluidsynth/include/fluidsynth.h`

**Purpose**
- Top-level public API umbrella header for FluidSynth in Wine’s source tree.
- Defines export/deprecation macros and aggregates all major FluidSynth module headers into one include point.

**Important symbols / configuration**
- `BUILD_SHARED_LIBS` is hardcoded to `0` here, forcing static-library behavior.
- `FLUIDSYNTH_API` controls symbol visibility/import-export:
  - With current `BUILD_SHARED_LIBS == 0`, it expands to empty.
  - Alternative branches handle `WIN32`, `MACOS9`, `__OS2__`, `__GNUC__`, fallback default.
- `FLUID_DEPRECATED` is forced empty under `#if 1 /* Wine-specific code */`, disabling compiler deprecation annotations.
- Include guard: `_FLUIDSYNTH_H`.
- C++ compatibility via `extern "C"`.

**Dependencies**
- Standard: `<stdio.h>`.
- Internal FluidSynth headers:
  - Core/types/settings/synth (`types.h`, `settings.h`, `synth.h`)
  - Interfaces and subsystems (`shell.h`, `sfont.h`, `audio.h`, `event.h`, `midi.h`, `seq.h`, `seqbind.h`)
  - Utilities/features (`log.h`, `misc.h`, `mod.h`, `gen.h`, `voice.h`, `version.h`, `ladspa.h`)

**Integration role**
- Serves as the canonical include for consumers that need broad FluidSynth API access.
- Centralizes ABI-related macro policy (`FLUIDSYNTH_API`) for all included declarations.
- In Wine, this header reflects compatibility-oriented macro choices (notably disabled deprecation and static-lib API macro behavior).

**Risks / caveats**
- Hardcoding `BUILD_SHARED_LIBS 0` can diverge from upstream build-system-driven shared/static selection.
- Empty `FLUID_DEPRECATED` suppresses useful migration warnings, increasing long-term API drift risk.
- Platform-conditional export logic exists but is effectively bypassed under current static setting.
- Wide umbrella includes may increase compile-time coupling when only a small API subset is needed.

**Study notes**
- Compare this file with upstream FluidSynth’s top header to identify Wine-specific ABI/annotation differences.
- Track where `FLUIDSYNTH_API` is used in downstream declarations to assess shared-library impact if toggled.
- Check whether any in-tree code relies on deprecated APIs now hidden from compiler diagnostics due to `FLUID_DEPRECATED` being empty.

