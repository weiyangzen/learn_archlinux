# Research: sources/virtualization-containers/podman/pkg/api/tags.yaml

Source group: `group-034661-22f2fbfd5d84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/api/Makefile`

**Purpose**
- Defines local build/documentation tasks for Podman API OpenAPI/Swagger spec generation, validation, and preview serving.

**Important symbols/configuration**
- `SWAGGER_OUT ?= swagger.yaml`: output spec filename, overrideable by environment.
- `SWAGGER ?= ../../test/tools/build/swagger`: path to swagger CLI wrapper/binary used by all targets.
- `validate`: runs `swagger validate` on generated output.
- `serve`: runs `swagger serve -F redoc -p=8080 swagger.yaml` for local docs rendering.
- `${SWAGGER_OUT}` target:
  - Removes old output first (`rm -f`) because generation does not clean up on error.
  - Generates spec with `swagger generate spec ... -o ${SWAGGER_OUT} -i tags.yaml -w ./ -m`.
  - Uses `-c go.podman.io/podman` as scan root and several `-x` excludes to skip problematic/external packages.

**Dependencies**
- Requires working swagger tool at `../../test/tools/build/swagger`.
- Depends on `tags.yaml` for tag metadata injection (`-i tags.yaml`).
- Depends on Go package structure under `go.podman.io/podman` for introspection.

**Integration role**
- Sits in API packaging/docs pipeline: converts Go annotations and local metadata into `swagger.yaml`, then enables schema quality checks and interactive doc review.

**Risks**
- Hardcoded `serve` argument uses `swagger.yaml` instead of `${SWAGGER_OUT}`; overriding `SWAGGER_OUT` can make `serve` inconsistent.
- Relative `SWAGGER` path is fragile if called from unexpected working dirs/tooling.
- Exclusion list may hide needed types if upstream API dependencies shift.
- `.PHONY: ${SWAGGER_OUT}` forces regeneration every run; useful for freshness but may slow CI/local loops.

**Study notes**
- Verify what the local `swagger` wrapper actually pins (version/options), since behavior can vary by swagger release.
- Trace how Podman’s CI invokes this Makefile to confirm whether output is committed, checked, or generated on demand.

---

## FILE: `sources/virtualization-containers/podman/pkg/api/tags.yaml`

**Purpose**
- Provides canonical OpenAPI tag definitions and descriptions for grouping Podman API endpoints in generated docs.

**Important symbols/configuration**
- Top-level `tags:` list with standard engine groups:
  - `artifacts`, `containers`, `exec`, `images`, `manifests`, `networks`, `pods`, `volumes`, `secrets`, `system`.
- Separate compatibility namespace groups:
  - `containers (compat)`, `exec (compat)`, `images (compat)`, `networks (compat)`, `volumes (compat)`, `secrets (compat)`, `system (compat)`.

**Dependencies**
- Consumed by swagger generation (`-i tags.yaml` from Makefile).
- Implicitly depends on operation annotations elsewhere matching these tag names.

**Integration role**
- Drives documentation IA/navigation by separating native Podman API surfaces from Docker-compat endpoints.
- Helps consumers quickly scope endpoint families and compatibility behavior.

**Risks**
- Tag name drift: if code annotations use mismatched strings, endpoints may appear under unexpected/default groupings.
- Parenthetical naming (`(compat)`) is human-friendly but may complicate downstream tooling that assumes normalized identifiers.
- Duplicate conceptual categories (native vs compat) can confuse readers without clear endpoint-level distinction.

**Study notes**
- Cross-check generated `swagger.yaml` to ensure every major endpoint is tagged as intended.
- Review how client SDK generators consume these names; some pipelines benefit from stricter machine-oriented tag conventions.

