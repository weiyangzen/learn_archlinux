### FILE: `sources/graphics/mesa/src/egl/wayland/.editorconfig`

**Purpose**
- Defines editor formatting behavior for C sources in this directory subtree, ensuring consistent indentation style for Wayland EGL code.

**Important symbols / configuration**
- Section selector: `[*.{c,h}]`
  - Applies rules to files ending in `.c` and `.h`.
- `indent_style = tab`
  - Enforces tab-based indentation for matched files.

**Dependencies**
- Relies on developer tooling/editor support for `.editorconfig` (e.g., IDE/editor plugins or built-in support).
- No build/runtime dependency; this is a contributor workflow/configuration artifact.

**Integration role**
- Helps keep style consistency in `mesa/src/egl/wayland` C headers/sources.
- Likely aligns with broader Mesa coding style expectations for C code in this area.

**Risks**
- If contributor editors ignore `.editorconfig`, formatting drift can still occur.
- Mixed indentation may appear when external formatters conflict with this rule.

**Study notes**
- Very narrow scope: only indentation style, only for `*.c`/`*.h`.
- No rules for indent size, line endings, charset, or other languages in this file.
