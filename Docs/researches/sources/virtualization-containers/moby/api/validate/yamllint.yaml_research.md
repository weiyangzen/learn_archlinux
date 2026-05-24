# Research: sources/virtualization-containers/moby/api/validate/yamllint.yaml

Source group: `group-032342-2acff92fa9c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/api/validate/yamllint`

### Purpose
Shell validator entrypoint for YAML linting in the Moby repo, with diff-aware scope to avoid linting all API YAML files on every run.

### Important symbols / configuration
- `set -e`: aborts script on unhandled failures.
- `SCRIPTDIR=...` + `source "${SCRIPTDIR}/.validate"`: resolves script-local helpers, especially `validate_diff`.
- `TEST_FORCE_VALIDATE`: when set, forces linting of `docs/api/*.yaml` (full target set for API docs).
- Default mode:
  - `files=($(validate_diff --diff-filter=ACMR --name-only -- docs/*.yaml || true))`
  - Limits to Added/Copied/Modified/Renamed YAMLs under `docs/`.
- First lint pass validates `yamllint.yaml` itself with inline rules:
  - `-d "{extends: default, rules: {document-start: disable}}"`
- Second lint pass uses repo config:
  - `-c "${SCRIPTDIR}"/yamllint.yaml`
  - Targets `.github/workflows/*.yml` plus selected `docs/*.yaml`.

### Dependencies
- External: `yamllint`, `bash`.
- Internal: `.validate` script and its `validate_diff` function.
- Repository layout assumptions: `.github/workflows/`, `docs/`, `docs/api/`.

### Integration role
Part of API validation tooling. It enforces YAML style for CI/workflows and docs, while keeping runtime lower by linting only changed docs files unless forced.

### Risks / caveats
- Globbing behavior can be shell-option dependent if patterns match nothing.
- If `.validate` changes behavior, file selection semantics change.
- `|| true` around diff query can mask upstream diff command issues (intentional for robustness, but may hide misconfiguration).

### Study notes
- Validation is intentionally two-phase: config sanity first, then content lint.
- “Congratulations!” messages are used as explicit success markers in logs.
- The script mixes inline lint rules (for bootstrap config check) and file-based rules (normal run), which is a useful pattern for validator self-checking.

---

## FILE: `sources/virtualization-containers/moby/api/validate/yamllint.yaml`

### Purpose
Central `yamllint` policy used by the validation script for workflows and docs YAML files.

### Important symbols / configuration
- `extends: default`: starts from yamllint default rule set.
- `locale: C.UTF-8`: normalizes locale-sensitive parsing/output behavior.
- Rule overrides:
  - `document-start: disable`
  - `line-length: disable`
  - `truthy.ignore` for `.github/workflows/` to suppress warnings on `on:` key used by GitHub Actions.

### Dependencies
- Consumed by `yamllint` CLI (`-c` option) from the sibling script.
- Depends on GitHub Actions file semantics (`on:`) motivating the truthy exception.

### Integration role
Acts as the shared policy artifact for YAML linting in this validation flow; balances strict defaults with repo-specific exceptions.

### Risks / caveats
- Disabling `line-length` removes readability enforcement.
- Workflow-path-specific `truthy` ignore is broad for that subtree; other truthy mistakes there may go unreported.
- Locale requirement (`C.UTF-8`) can fail on environments lacking that locale.

### Study notes
- Config is intentionally minimal and explicit, preserving most default behavior.
- The workflow-specific exception reflects practical tooling mismatch (generic YAML lint vs GitHub Actions conventions).

