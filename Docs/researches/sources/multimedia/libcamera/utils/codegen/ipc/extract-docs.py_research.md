# Research: sources/multimedia/libcamera/utils/codegen/ipc/extract-docs.py

Source group: `group-025488-c6f1e6d6f1c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/codegen/ipc/extract-docs.py`

- Purpose: Extracts Doxygen-style block comments from a `.mojom` file and emits a generated C++-style docs file wrapper in `namespace libcamera`.
- Important symbols/configuration:
  - `regex_block_start = r'^/\*\*$'`, `regex_block_end = r'^ \*/$'`: very strict comment delimiter matching.
  - `regex_spdx = r'^/\* (SPDX)-License-Identifier: .* \*/$'`: requires SPDX header on line 1.
  - CLI: `-o` output file (default stdout), positional `input`.
  - Derives `pipeline` from input basename minus `.mojom`.
- Dependencies:
  - Python stdlib only: `argparse`, `re`, `sys`.
  - Assumes readable input file and expected mojom comment formatting.
- Integration role:
  - Build/helper utility for IPC docs generation; likely invoked by build scripts using `mojom_docs_extractor`.
- Risks:
  - Fragile parsing: only exact `/**` and ` */` line forms match.
  - SPDX check only inspects first line; any preamble breaks it.
  - Unterminated comment block at EOF is not explicitly errored.
  - Uses `open(...).readlines()` without context manager.
- Study notes:
  - Validate accepted comment styles in real `.mojom` files.
  - Consider parser robustness improvements (whitespace tolerance, EOF block validation).

### `sources/multimedia/libcamera/utils/codegen/ipc/generate.py`

- Purpose: Wrapper around Mojo bindings generator customized for libcamera IPC generation.
- Important symbols/configuration:
  - `sys.path.insert(.../mojo/public/tools/bindings)` to import bundled Mojo tooling.
  - `_GetModulePath(path, output_dir)` override: returns `os.path.join(output_dir, path.relative_path())` (no `-module` suffix behavior).
  - Monkey patches:
    - Removes built-in `attributes` check from `generator._BUILTIN_CHECKS` (if present).
    - Replaces `generator._BUILTIN_GENERATORS` with `{'libcamera': 'mojom_libcamera_generator'}`.
  - Executes `generator.main()`.
- Dependencies:
  - Python stdlib: `os`, `sys`.
  - Mojo Python package tree vendored under local `mojo/...`.
  - `mojom_libcamera_generator` module availability.
- Integration role:
  - Central entrypoint for IPC code generation, including template precompile flow in Meson.
- Risks:
  - Relies on private/internal Mojo symbols (`_BUILTIN_CHECKS`, `_BUILTIN_GENERATORS`, `_GetModulePath`) that may change upstream.
  - Global monkey patching can complicate debugging and upgrades.
- Study notes:
  - Track Mojo upstream changes around these private APIs.
  - Document required custom attributes and generator contract for maintainers.

### `sources/multimedia/libcamera/utils/codegen/ipc/meson.build`

- Purpose: Declares IPC codegen build wiring in Meson.
- Important symbols/configuration:
  - `subdir('generators')`.
  - `py_modules += ['jinja2', 'ply']`.
  - Tool discovery:
    - `mojom_parser = find_program('./parser.py')`
    - `mojom_generator = find_program('./generate.py')`
    - `mojom_docs_extractor = find_program('./extract-docs.py')`
  - `custom_target('mojom_templates', ...)`:
    - Input: `mojom_template_files`
    - Output: `libcamera_templates.zip`
    - Command: `[mojom_generator, '-o', '@OUTDIR@', 'precompile']`
    - Env: `py_build_env`
  - `mojom_templates_dir = meson.current_build_dir()`.
- Dependencies:
  - Meson/Ninja environment.
  - Python runtime plus `jinja2` and `ply`.
  - Variables from elsewhere (`mojom_template_files`, `py_build_env`).
- Integration role:
  - Registers parser/generator/docs-extractor executables and produces precompiled template archive used by IPC generation.
- Risks:
  - Hidden coupling to externally defined Meson variables.
  - Runtime failures if Python modules or script executability/shebang assumptions are unmet.
- Study notes:
  - Trace where `mojom_template_files` and `py_build_env` are set.
  - Confirm downstream targets consuming `mojom_templates` and `mojom_templates_dir`.

### `sources/multimedia/libcamera/utils/codegen/ipc/parser.py`

- Purpose: Thin launcher for Mojo parser under Python 3.
- Important symbols/configuration:
  - Prepends `.../mojo/public/tools/mojom` to `sys.path` so `mojom_parser.py` can import `mojom`.
  - Imports `mojo.public.tools.mojom.mojom_parser as parser`.
  - Calls `parser.Run(sys.argv[1:])`.
- Dependencies:
  - Python stdlib: `os`, `sys`.
  - Vendored Mojo parser module tree.
- Integration role:
  - Build-time parser frontend used by Meson (`mojom_parser`).
- Risks:
  - Import path tightly coupled to repo layout.
  - No local argument validation/error context; defers all behavior to upstream parser.
- Study notes:
  - Inspect call sites to understand expected parser arguments and failure handling conventions.

