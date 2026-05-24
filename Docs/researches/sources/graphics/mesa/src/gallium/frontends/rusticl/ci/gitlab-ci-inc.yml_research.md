# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/ci/gitlab-ci-inc.yml

Source group: `group-021198-52df6a4d6f81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/ci/gitlab-ci-inc.yml`

**Purpose**
Defines reusable GitLab CI rule blocks specific to Rusticl changes, controlling when Rusticl-related jobs run automatically vs manually.

**Important symbols / configuration**
- `.rusticl-rules`:
  - `rules` include `!reference [.test, rules]` (inherits baseline test gating).
  - Adds `changes` list anchored as `&rusticl_file_list`:
    - `src/gallium/frontends/rusticl/**/*`
  - `when: on_success` for matching changes.
- `.rusticl-manual-rules`:
  - `extends: .no-auto-retry` (disables auto-retry behavior via shared template).
  - `rules` include:
    - `!reference [.test, rules]`
    - `!reference [.no_scheduled_pipelines-rules, rules]` (prevents scheduled-pipeline behavior from triggering this path).
    - `changes: *rusticl_file_list`
    - `when: manual` (manual trigger for Rusticl file changes).

**Dependencies**
- External/shared CI anchors/templates must exist elsewhere in project CI:
  - `.test`
  - `.no-auto-retry`
  - `.no_scheduled_pipelines-rules`
- Relies on GitLab CI `!reference`, YAML anchors/aliases, and `rules:changes`.

**Integration role**
Acts as the Rusticl CI rules fragment consumed by job definitions elsewhere, enabling consistent file-scope-based trigger behavior for Rusticl jobs.

**Risks / caveats**
- Path-scope risk: only `src/gallium/frontends/rusticl/**/*` changes trigger these rules; Rusticl-impacting changes outside that tree may be missed.
- Hidden coupling: if shared templates (`.test`, `.no-auto-retry`, etc.) change semantics, Rusticl job behavior changes indirectly.
- Manual gating can reduce CI coverage if maintainers forget to trigger manual jobs.

**Study notes**
- `changes` with anchor reuse keeps file-scope definition centralized.
- Distinguish intent:
  - `.rusticl-rules` = automatic on matching changes.
  - `.rusticl-manual-rules` = manual workflow plus non-scheduled restriction.

---

### `sources/graphics/mesa/src/gallium/frontends/rusticl/ci/gitlab-ci.yml`

**Purpose**
Thin entrypoint that includes Rusticl CI rule definitions from `gitlab-ci-inc.yml`.

**Important symbols / configuration**
- `include: - local: 'src/gallium/frontends/rusticl/ci/gitlab-ci-inc.yml'`

**Dependencies**
- Depends directly on the included local file existing at that path.
- Transitively depends on whatever CI templates/rules are referenced inside the included file.

**Integration role**
Connects Rusticl-specific CI config into the wider Mesa GitLab CI graph using GitLab’s `include` mechanism.

**Risks / caveats**
- If include path changes or file is moved, Rusticl CI rules silently drop until pipeline parse fails or jobs disappear.
- This file contains no fallback logic; behavior is entirely delegated to included config.

**Study notes**
- Pattern indicates modular CI organization: per-component CI snippets with a minimal include shim.


