# Research: sources/input/librime/doc/rime-icon.png

Source group: `group-022694-b641def81856`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/librime/doc/Doxyfile`

- **Purpose**: Doxygen configuration for generating `librime` API docs (`PROJECT_NAME = "librime"`, `PROJECT_NUMBER = 1.2`), including branding and output structure.
- **Important configuration**:
  - Scope/input: `INPUT = ../include ../src ../README`, `FILE_PATTERNS = *.h *.cc`, `RECURSIVE = YES`.
  - Extraction policy: `EXTRACT_ALL = YES` (broad symbol coverage), while `EXTRACT_PRIVATE/STATIC = NO`.
  - Output: HTML enabled (`GENERATE_HTML = YES`), LaTeX/XML/RTF/man disabled.
  - Search stack: `SEARCHENGINE = YES`, `SERVER_BASED_SEARCH = YES`, `EXTERNAL_SEARCH = YES`, `SEARCHDATA_FILE = searchdata.xml`.
  - Graphs: `HAVE_DOT = YES` with class/collaboration/include/directory graphs on.
  - Build behavior: preprocessing on (`ENABLE_PREPROCESSING = YES`), include path `../include`.
  - Diagnostics: warnings on, logged to `DoxygenWarnings.log`.
  - Branding: `PROJECT_LOGO = rime-icon.png`.
- **Dependencies/tools implied**: Doxygen (template header says 1.8.7), Graphviz `dot`, Perl (`/usr/bin/perl`), plus optional external search/indexer infrastructure due to `EXTERNAL_SEARCH = YES`.
- **Integration role**: Defines doc build contract for the library sources under `include/src`, controls what symbols appear, and shapes navigability (graphs/search/help output).
- **Risks / sharp edges**:
  - `EXTRACT_ALL = YES` suppresses undocumented-member pressure, so doc completeness signals are weaker.
  - `SERVER_BASED_SEARCH + EXTERNAL_SEARCH` enabled but `SEARCHENGINE_URL` empty: search UX may be incomplete unless external index/search deployment is provided.
  - `GENERATE_HTMLHELP = YES` but `HHC_LOCATION` empty: CHM compilation is likely not automatic.
  - `OUTPUT_DIRECTORY` empty: output location depends on invocation directory, which can cause inconsistent artifact paths.
- **Study notes**:
  - Treat this as a “feature-on” doc profile (graphs + external search), not a minimal/local-only profile.
  - If reproducing docs, verify runtime environment has `dot` and any external search pipeline expected by this config.

### FILE: `sources/input/librime/doc/rime-icon.png`

- **Purpose**: Binary PNG image asset used as Doxygen project logo (referenced by `PROJECT_LOGO` in `Doxyfile`).
- **Important symbols/metadata visible from binary header**:
  - PNG signature present.
  - `IHDR` indicates **96x96** image, 8-bit RGBA (color type 6).
  - Contains standard chunks like `sRGB`, `pHYs`, `tIME`, `IDAT`, `IEND`.
- **Dependencies**: Consumed by Doxygen HTML generation; no code-level linkage beyond file presence/path.
- **Integration role**: Provides visual branding in generated docs; copied into output by Doxygen when config is valid.
- **Risks**:
  - Binary/non-text artifact: poor diff readability and easy to alter unnoticed without image inspection.
  - Path-sensitive usage: if doc build CWD differs, relative `PROJECT_LOGO = rime-icon.png` can fail.
  - Size note: file is 96px tall while Doxygen guidance in comments recommends logo height <=55px; rendering may still work but can affect layout.
- **Study notes**:
  - For future maintenance, pair binary updates with a brief changelog note (source, intended display size, rationale).

