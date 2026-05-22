# Research: sources/arch-packaging/archinstall/archinstall/locales/et/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Estonian (`et`) locale strings used by `archinstall` runtime UI and prompts.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/et/LC_MESSAGES/base.mo`
- Size: `35078` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog cardinality (from `file`): `331 messages`
- Binary header (`xxd`): starts with magic `de12 0495` (GNU MO little-endian)
- Decode check: `msgunfmt` successfully reconstructs gettext entries and header (`Language: et`, `X-Generator: Poedit 3.3`)

## Important Symbols / Structures
- MO header + string tables (offset-driven lookup at runtime).
- Translated keys include installer flow text for disk config, networking, profiles, and seat-access prompts (Sway/Hyprland/labwc/niri-related prompts appear in decoded content).
- Contains placeholder-bearing strings (e.g. `{}`), implying formatting compatibility requirements with source messages.

## Dependencies
- Consumed by GNU gettext-compatible loaders used in Python/archinstall localization path.
- Logically generated from the sibling source PO file:
  - `sources/arch-packaging/archinstall/archinstall/locales/et/LC_MESSAGES/base.po`

## Integration Role
- Runtime localization artifact; installer uses this compiled catalog for fast lookup of Estonian translations in interactive TUI/CLI flows.
- Part of package/distribution outputs; not primary authoring source.

## Risks
- Binary is not directly reviewable; drift risk exists if `.mo` is stale relative to `.po`/`.pot`.
- Placeholder integrity cannot be safely validated by visual binary inspection alone; requires gettext validation tooling in CI/release flow.
- If compilation occurred with outdated source, users may see old or missing translations despite updated `.po`.

## Study Notes
- Treat this file as build artifact for localization delivery.
- Preferred review path: audit `.po` semantics + run compile/consistency checks (`msgfmt --check-format`) before packaging.
- Presence of successfully decoded entries indicates structurally valid catalog, but not translation quality completeness.
