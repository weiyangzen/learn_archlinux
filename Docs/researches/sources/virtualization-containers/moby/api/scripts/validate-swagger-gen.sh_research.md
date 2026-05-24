# Research: sources/virtualization-containers/moby/api/scripts/validate-swagger-gen.sh

Source group: `group-032320-c011198410e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/api/scripts/generate-swagger-api.sh`

- **Purpose:** Regenerates selected Swagger model types from `swagger.yaml` into Moby API `types/*` packages using `go-swagger`.
- **Important symbols/configuration:**  
  - `API_DIR`: resolves API root (`api/`).
  - `generate_model()`: reads model names from stdin (`mapfile`), then runs `swagger generate model` with shared config:
    - `--spec=swagger.yaml`
    - `--target=API_DIR`
    - `--model-package=<package>`
    - `--config-file=swagger-gen.yaml`
    - `--template-dir=templates`
    - `--allow-template-override`
  - Explicit model-package stanzas (`types/build`, `types/common`, etc.) define exactly which models are generated.
  - Special flags in one stanza: `--keep-spec-order`, `--additional-initialism=IPAM`.
  - Maintainer rule in comments: keep package blocks and names alphabetically to reduce merge conflicts.
- **Dependencies:** Bash, `swagger` CLI (`go-swagger`), `swagger.yaml`, `swagger-gen.yaml`, optional templates under `templates/`.
- **Integration role:** Primary generation entrypoint used by developers/CI to update generated API type code in-place under `api/types`.
- **Risks:**  
  - Generator-version sensitivity (explicit TODO shows one model intentionally disabled pending upstream fix).  
  - Silent drift if spec/template/config changes but script isn’t rerun.  
  - Order/flag changes can produce noisy diffs and merge conflicts.
- **Study notes:**  
  - Model list is intentionally curated (not “generate all”).  
  - The here-doc + `mapfile` pattern is central: each stanza converts model names into repeated `--name=...` args.

## `sources/virtualization-containers/moby/api/scripts/validate-swagger-gen.sh`

- **Purpose:** Verifies generated Swagger code in `api/types` is up-to-date by regenerating in a temp workspace and diffing.
- **Important symbols/configuration:**  
  - `SCRIPT_DIR`, `API_DIR`: path resolution.
  - `TMP_DIR`: temp sandbox (`mktemp -d`) with cleanup trap.
  - `GEN_FILES`: populated via `grep -rl "// Code generated" "${API_DIR}/types"`.
  - Copies only generated files plus generation inputs (`swagger.yaml`, `swagger-gen.yaml`, `templates/`) into temp dir, runs `generate-swagger-api.sh`, then `diff -q`/`diff -u` per file.
  - `DIFF_FOUND` gate controls nonzero exit and remediation message.
- **Dependencies:** Bash, `grep`, `mktemp`, `cp`, `diff`, and `generate-swagger-api.sh` plus underlying `swagger` toolchain.
- **Integration role:** CI/pre-merge guardrail ensuring committed generated artifacts match current generation logic/spec.
- **Risks:**  
  - Detection depends on `// Code generated` marker; missing marker means file is excluded from validation.  
  - Generation command output is fully suppressed (`> /dev/null 2>&1`), which can hide immediate failure context.  
  - Template copy ignores errors (`|| true`), acceptable for optional templates but can mask unexpected path issues.
- **Study notes:**  
  - This script intentionally compares only generated files, preserving handwritten files.  
  - Useful as reproducibility check for generator determinism across environments.

## `sources/virtualization-containers/moby/api/scripts/validate-swagger.sh`

- **Purpose:** Validates `swagger.yaml` syntax/style and Swagger schema validity.
- **Important symbols/configuration:**  
  - Changes to API root directory (`cd .../..`).
  - Runs `yamllint -c validate/yamllint.yaml swagger.yaml`.
  - Runs `swagger validate swagger.yaml`; on failure prints stderr and exits nonzero.
- **Dependencies:** Bash, `yamllint`, `swagger` CLI, lint config at `validate/yamllint.yaml`.
- **Integration role:** Fast spec-quality gate before generation; catches malformed YAML/spec errors early.
- **Risks:**  
  - `set -e` without `pipefail` is usually fine here (no pipelines), but less strict than sister scripts.  
  - Tool version differences (`yamllint`/`swagger`) may affect validation behavior across dev/CI environments.
- **Study notes:**  
  - Complements `validate-swagger-gen.sh`: this script validates the spec itself; the other validates generated-code freshness.

