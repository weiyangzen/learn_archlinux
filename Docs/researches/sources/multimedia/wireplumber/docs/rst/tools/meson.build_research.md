# Research: sources/multimedia/wireplumber/docs/rst/tools/meson.build

Source group: `group-026356-aa9c7b8215f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/docs/rst/tools/meson.build`
- **Purpose**: Registers tool documentation pages for Sphinx docs generation in this directory.
- **Important symbols/configuration**: `sphinx_files += files('wpctl.rst')` appends `wpctl.rst` to the Sphinx input set.
- **Dependencies**: Meson build system and the docs pipeline that consumes `sphinx_files`.
- **Integration role**: This is the linkage point that ensures `wpctl.rst` is included in WirePlumber’s built/published documentation.
- **Risks**: If `wpctl.rst` is renamed/moved without updating this entry, docs build can fail or silently omit the wpctl man page content.
- **Study notes**: For new CLI docs, this pattern implies adding new `.rst` files here is required for inclusion.

### `sources/multimedia/wireplumber/docs/rst/tools/wpctl.rst`
- **Purpose**: Man-page style reference for `wpctl`, WirePlumber’s CLI control tool for PipeWire session objects (status, volume/mute, defaults, routing/profile, settings, log level).
- **Important symbols/configuration**:
  - Command surface: `status`, `get-volume`, `inspect`, `set-default`, `set-volume`, `set-mute`, `set-profile`, `set-route`, `clear-default`, `settings`, `set-log-level`.
  - Special identifiers: `@DEFAULT_SINK@`, `@DEFAULT_AUDIO_SINK@`, `@DEFAULT_SOURCE@`, `@DEFAULT_AUDIO_SOURCE@`, `@DEFAULT_VIDEO_SOURCE@`.
  - Exit codes: `0` success, `1` general error, `2` connection failure, `3` command-specific error.
  - Syntax details worth noting: relative volume operators (`+`/`-`), `%` forms, `--pid` fan-out behavior, settings value in JSON format, optional ID in `set-log-level`.
- **Dependencies**:
  - Runtime ecosystem: WirePlumber + PipeWire objects/IDs.
  - Related tooling referenced: `pipewire(1)`, `pw-cli(1)`, `pw-dump(1)`, `wireplumber(1)`.
  - Documentation stack: reStructuredText/Sphinx rendering.
- **Integration role**: Serves as the user-facing contract for CLI behavior and options; likely the canonical docs source that downstream man/html docs mirror.
- **Risks**:
  - Drift risk if CLI implementation changes and this page is not updated (especially option semantics, valid IDs, exit codes).
  - Ambiguity risk around terms like “device node ID” vs “device ID” across commands; users may confuse object classes.
  - JSON parsing expectations in `settings` can be error-prone without examples for complex values.
- **Study notes**:
  - The doc clarifies ID discovery workflow (`wpctl status` first), then targeted operations.
  - Default identifiers and `--pid` behavior are key ergonomics features to remember for scripting.
  - Volume model explicitly allows amplification above `1.0`, which matters for policy/safety discussions.

