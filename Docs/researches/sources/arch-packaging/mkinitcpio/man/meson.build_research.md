# Research: sources/arch-packaging/mkinitcpio/man/meson.build

## Purpose
Meson build script for mkinitcpio manual pages. It controls whether docs are built, how AsciiDoc/man conversions occur, distribution-time doc generation hooks, and install of resulting manpages.

## Important symbols/config
- Gate: `if not want_docs` then `subdir_done()` to skip all doc work.
- `manpages` list: `lsinitcpio.1`, `mkinitcpio.conf.5`, `mkinitcpio.8`.
- Tool selection logic:
- Prefer `asciidoctor` (`find_program(..., required: false)`).
- Fallback to `a2x` if asciidoctor unavailable.
- For each page:
- `meson.add_dist_script('../tools/dist.sh', 'gen-doc', page + '.adoc')` for dist artifacts.
- If pregenerated manpage exists (`fs.is_file(page)`), run `configure_file` macro substitution only.
- Else configure `.adoc`, then render to manpage via chosen tool.
- `install_man(mp)` installs each generated/resolved man file.

## Dependencies
- Meson features: `import('fs')`, `configure_file`, `install_man`, `add_dist_script`.
- Project-level variables required from parent build: `want_docs`, `conf_data`.
- External tools optionally required for generation: `asciidoctor` or `a2x`.
- Distribution helper script: `../tools/dist.sh`.

## Integration role
- Connects source docs (`*.adoc`) and distribution/install outputs (`*.1`, `*.5`, `*.8`).
- Ensures placeholder substitution (e.g., `@VERSION@`, `@SYSCONFDIR@`) regardless of prebuilt or generated path.
- Participates in release packaging consistency through explicit dist script hook.

## Risks
- If neither `asciidoctor` nor `a2x` exists and no pregenerated man files are present, build may skip effective man generation (tooling fragility).
- Dist script path coupling (`../tools/dist.sh`) can break if tree layout changes.
- Dual-path logic (pregenerated vs generated) can diverge output style or freshness if not validated.

## Study notes
- The script intentionally supports reproducible packaging scenarios with and without doc generators installed.
- `configure_file` is used both for macro substitution and command execution, centralizing transformation flow.
- This file is a control point for documentation policy (`want_docs`) in mkinitcpio builds.
