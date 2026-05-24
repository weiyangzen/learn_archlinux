# Research: sources/input/xkeyboard-config/rules/xml2lst.pl

Source group: `group-022849-8a82a358bb66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/rules/rules.in`

- **Purpose**: Template source for generating XKB rules files (not a plain static rules file). It maps `model/layout/variant/option` inputs to concrete XKB components (`keycodes`, `symbols`, `compat`, `types`, `geometry`).
- **Important symbols/config**:
  - Template engine conventions: lines starting with `#` are Python-template control flow; other lines are emitted as f-strings.
  - Large variable sets (`$pcmodels`, `$sun`, `$applealu`, `$azerty`, `$qwertz`, etc.) used as reusable match groups.
  - Conditional branches by `ruleset` (notably `"base"` vs non-base) and `compat`.
  - Multi-layout handling via `layout[first]`, `layout[1]`, `layout[later]`, `layout[single]`, `layout[any]`.
  - Backward-compat mapping hooks: `layouts_compat_mappings`, `variants_compat_mappings`, dynamic `options`.
- **Dependencies**:
  - Requires a rendering pipeline providing template context (`groups`, mappings, options, `ruleset`, `compat`).
  - Depends on xkb rules grammar semantics (range selectors, `%l/%v/%i/%m` substitutions).
  - References many symbol/keycode/compat/type modules expected elsewhere in xkeyboard-config.
- **Integration role**: Central rule-resolution layer that composes base keyboard behavior and vendor/model/layout-specific overrides, including deprecated option aliases with removal timelines (2027).
- **Risks**:
  - High regression surface: ordering and wildcard rules (`*`) can silently change precedence.
  - Dual compat paths (`first/later`, `single`) are easy to desynchronize.
  - Deprecation entries may break consumers if removed without migration.
  - Template-context omissions can fail generation or produce partial rules.
- **Study notes**:
  - Read top-to-bottom as precedence tables.
  - Track special-cases first (`sun`, `apple`, `pc98`, `olpc`, `jolla`), then wildcard fallbacks.
  - Compare `ruleset == "base"` branches to understand legacy vs evdev-oriented behavior.

## `sources/input/xkeyboard-config/rules/xfree98`

- **Purpose**: Legacy/specialized rules file for XFree86 + NEC PC-98 / JP106 models.
- **Important symbols/config**:
  - Model→`keycodes+geometry`: `pc98`, `jp106`.
  - Model+layout→`symbols`: special Japanese mappings (`nec_vndr/jp(...)`).
  - Global default `compat/types` = `complete`.
  - Option→symbols mappings for group switching and ctrl/caps behaviors.
- **Dependencies**:
  - Requires corresponding keycode/geometry/symbol modules (`xfree98`, `nec`, `group`, `ctrl`).
- **Integration role**: Narrow compatibility path for specific Japanese hardware/models outside the broader `rules.in` matrix.
- **Risks**:
  - Legacy option names/behaviors may diverge from newer evdev/base defaults.
  - Small file but tightly coupled to availability of vendor modules.
- **Study notes**:
  - Treat as targeted override set, not full general policy.
  - Useful reference for minimal rule-file structure.

## `sources/input/xkeyboard-config/rules/xkb.dtd`

- **Purpose**: DTD schema defining structure of `xkbConfigRegistry` XML (models, layouts/variants, option groups/options, metadata fields).
- **Important symbols/config**:
  - Root: `xkbConfigRegistry(version="1.1")`.
  - Core lists: `modelList`, `layoutList`, `optionList`.
  - Reusable `configItem` with `name`, descriptions, vendor, country/language/hw lists.
  - Attributes:
    - `group allowMultipleSelection` default `false`.
    - `configItem popularity` default `standard` vs `exotic`.
- **Dependencies**:
  - XML producers/consumers must conform to this DTD.
  - Supports downstream tools (e.g., xml-to-lst conversion) expecting this hierarchy.
- **Integration role**: Contract for registry XML validity and field semantics.
- **Risks**:
  - DTD is strict on element layout/order; malformed or reordered XML may break tooling.
  - Default attributes can hide missing explicit data in producers.
- **Study notes**:
  - Keep this nearby when reading XML registry sources or parser scripts.
  - Validate assumptions about optional vs required metadata via this file.

## `sources/input/xkeyboard-config/rules/xkb.its`

- **Purpose**: ITS localization rules for XKB registry XML translation workflows.
- **Important symbols/config**:
  - `xkbConfigRegistry` marked `translate="no"`.
  - `description` and `shortDescription` marked translatable.
- **Dependencies**:
  - Requires ITS-aware XML i18n tooling.
  - Assumes XML structure consistent with DTD names.
- **Integration role**: Ensures translators target user-facing text only, not structural/identifier content.
- **Risks**:
  - If field names change upstream, translation extraction may silently miss strings.
  - Minimal rule set: only two text nodes are translatable by policy here.
- **Study notes**:
  - Cross-check with DTD fields to confirm intended localization scope.

## `sources/input/xkeyboard-config/rules/xml2lst.pl`

- **Purpose**: Converts `<rules>.xml` registry input into legacy `<rules>.lst` text format.
- **Important symbols/config**:
  - Entry flow: parse stdin XML into custom tree, then print `! model`, `! layout`, `! variant`, `! option` sections.
  - Core access helpers: `node_by_name`, `sublist_by_name`, `text_child`, `node_attribute`.
  - Custom lightweight parser (`parse`, `open_tag`, `empty_tag`, `add_text_node`) rather than standard XML modules.
- **Dependencies**:
  - Perl runtime only; no external XML library.
  - Input must closely match expected XML shape (`xkbConfigRegistry/...` paths).
- **Integration role**: Compatibility bridge for consumers still expecting `.lst` outputs.
- **Risks**:
  - Naive parser (token split on `<`/`>`) is brittle for complex XML constructs/entities/edge formatting.
  - Limited error handling; malformed input can cause undefined-node access.
  - Uses global variables heavily, reducing maintainability/testability.
- **Study notes**:
  - Prioritize understanding path traversal (`../`, absolute `/`) since output sections depend on it.
  - If modernizing, replacing parser with a robust XML library is the highest-value hardening step.

