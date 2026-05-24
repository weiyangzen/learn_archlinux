# Research: sources/desktop/qtbase/coin/module_config.yaml

Source group: `group-013366-e3905a02c3df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/coin/module_config.yaml`

- **Purpose**
  - Defines CI module configuration for `qtbase` in Coin: gating rules, machine sizing, and Build/Test instruction templates.

- **Important symbols / configuration**
  - `version: 2`: schema/config format version.
  - `tags: [git]`: marks this module in the git-tagged execution path.
  - `accept_configuration`:
    - `condition: property`
    - `property: features`
    - `not_contains_value: Disable`
    - Effect: this config is accepted only when `features` does **not** include `Disable`.
  - `machine_type`:
    - `Build.cores: 8`
    - `Test.cores: 4`
  - `instructions.Build`:
    - Sets env var `VERIFY_SOURCE_SBOM=ON`.
    - Includes `coin_qtbase_build_template_v2.yaml`.
  - `instructions.Test`:
    - Includes `coin_module_test_template_v3.yaml`.
    - Includes `coin_qtbase_test_docs.yaml`.

- **Dependencies**
  - Strongly depends on external include templates under `{{qt/qtbase}}/...`.
  - Depends on Coin interpreter features:
    - custom `!include` tag resolution
    - property-based configuration acceptance
    - environment variable injection.

- **Integration role**
  - Acts as a thin orchestrator that composes shared build/test templates with module-specific knobs (SBOM verification and core counts).
  - Connects module-level feature flags to whether CI work is scheduled.

- **Risks**
  - If `features` semantics change, `not_contains_value: Disable` may unexpectedly skip or accept runs.
  - Template version coupling (`*_v2`, `*_v3`) can break behavior if included files change incompatibly.
  - Hardcoded core counts may under/over-provision different workloads.
  - Enabling `VERIFY_SOURCE_SBOM=ON` can increase build time or fail builds if SBOM tooling is unstable.

- **Study notes**
  - Next verify effective behavior in included templates to see what Build/Test steps actually run.
  - Confirm where `features` is populated in the pipeline to understand gating reliability.
  - Check whether docs tests in `coin_qtbase_test_docs.yaml` are required for all branches/configs.

