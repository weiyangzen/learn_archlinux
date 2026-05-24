# Research: sources/graphics/wayland-protocols/include/wayland-protocols/meson.build

Source group: `group-022184-ce692fab3c0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/include/wayland-protocols/meson.build`

### Purpose
Defines Meson build logic to generate and install protocol enum header files (`*-enum.h`) from Wayland protocol XML definitions.

### Important Symbols / Configuration
- `header_install_dir = get_option('includedir') / 'wayland-protocols'`  
  Sets install destination under the configured include prefix.
- `foreach protocol_file : protocol_files`  
  Iterates all protocol XML paths supplied elsewhere in the build.
- `header_name = fs.name(protocol_file).replace('.xml', '-enum.h')`  
  Derives output header filename from each XML filename.
- `headers += custom_target(...)`  
  Appends each generated header target to `headers`.
- `custom_target` key fields:
  - `input: '../..' / protocol_file`
  - `output: header_name`
  - `command: [prog_scanner, '--strict', 'enum-header', '@INPUT@', '@OUTPUT@']`
  - `install: true`
  - `install_dir: header_install_dir`

### Dependencies
- `protocol_files` variable must be defined upstream.
- `prog_scanner` executable/tool must be defined and available.
- Meson `fs` module usage (`fs.name(...)`) must be supported by project Meson version.
- Assumes source-tree-relative input resolution via `'../..' / protocol_file`.

### Integration Role
This is the header-generation/install stage for protocol enums, bridging XML protocol specs into consumable C headers at install time so downstream code can include stable enum definitions.

### Risks / Caveats
- Filename collision risk if different protocol paths share the same basename (`fs.name(...)` drops directories).
- Path coupling: `'../..' / protocol_file` is sensitive to directory layout changes.
- `--strict` scanner mode can fail builds on protocol/schema issues (good for correctness, but strict).
- If `protocol_files` includes non-XML or malformed names, `.replace('.xml', ...)` may produce unexpected outputs.

### Study Notes
- Trace where `protocol_files` and `prog_scanner` are defined to understand full generation graph.
- Confirm whether `headers` is later exported/used in a library target or only for installation.
- Check if project has safeguards against duplicate basenames in protocol lists.

