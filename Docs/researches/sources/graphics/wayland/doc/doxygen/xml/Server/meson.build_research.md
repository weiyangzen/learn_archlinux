# Research: sources/graphics/wayland/doc/doxygen/xml/Server/meson.build

Source group: `group-022254-978a67d73e89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland/doc/doxygen/xml/Server/meson.build`

### Purpose
Defines a Meson `custom_target` that generates **Wayland Server API documentation in Doxygen XML format** for the `Server` section.

### Important symbols / configuration
- `tgt = custom_target('xml-Server-doc', ...)`
  - Target name: `xml-Server-doc`.
  - `command` invokes `gen_doxygen` with:
    - `--builddir=@OUTDIR@` (Meson output dir substitution)
    - `--section=Server`
    - `--output-format=xml`
    - `wayland_doxygen` (likely Doxygen config/template input)
    - `@INPUT@` (Meson-provided source inputs)
  - `input: [ shared_files, server_files ]` merges common + server-specific doc sources.
  - `output: [ 'combine.xslt', 'index.xml' ]` expects two generated artifacts.
- Output indexing:
  - `doxygen_Server_combine_xslt = tgt[0]`
  - `doxygen_Server_index_xml = tgt[1]`

### Dependencies
- Build-time tools/vars: `gen_doxygen`, `wayland_doxygen`.
- Input file sets: `shared_files`, `server_files`.
- Meson substitutions: `@OUTDIR@`, `@INPUT@`.

### Integration role
This target is the Server-side XML doc generation stage, producing artifacts (`index.xml`, `combine.xslt`) that can be consumed by later doc-combine/transform/publish steps in the repository’s documentation pipeline.

### Risks / caveats
- Comment indicates known fragility: `# XXX pass doxygen path as argument` suggests tool-path resolution may be implicit/environment-dependent.
- `tgt[0]` / `tgt[1]` indexing is order-coupled to `output` list; reordering outputs could silently break downstream references.
- Missing or misdefined `shared_files`/`server_files` or `gen_doxygen` would fail target generation.

### Study notes
- Verify where `gen_doxygen`, `wayland_doxygen`, `shared_files`, and `server_files` are defined to understand full data flow.
- Trace consumers of `doxygen_Server_combine_xslt` and `doxygen_Server_index_xml` to map full doc pipeline.
- Compare with sibling Meson files for other sections (if present) to confirm consistent conventions and reusable patterns.

