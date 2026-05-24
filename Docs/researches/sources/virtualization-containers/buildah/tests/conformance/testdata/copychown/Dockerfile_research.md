# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/copychown/Dockerfile

Source group: `group-027483-4ce908456548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/conformance/testdata/copychown/Dockerfile`

**Purpose**
- Test fixture for Buildah conformance around `COPY --chown` behavior with numeric IDs, named users/groups, mixed forms, and multi-source copy.

**Important symbols / configuration**
- Base image: `FROM quay.io/libpod/centos:7`.
- `COPY --chown=...` variants exercised:
  - Numeric UID:GID (`1:2`)
  - Numeric UID + named group (`1:adm`, `2:mail`)
  - UID-only numeric (`1`, `2`, `3`)
  - Named user + named group (`lp:adm`)
  - Named user only (`bin`, `lp`)
- Destination patterns:
  - Single-file copies into `/usr/bin/*`.
  - Multi-source copy (`script script2`) into directory `/usr/local/bin/`.
- Validation hint command: `RUN ls -al /usr/bin/script` (checks presence/metadata path, though it only lists one path explicitly).

**Dependencies**
- Depends on account/group database present in CentOS 7 image (`lp`, `bin`, `adm`, `mail` must resolve if name-based chown is expected to pass).
- Depends on local context files `script` and `script2`.

**Integration role**
- Lives under `tests/conformance/testdata`, so it is likely consumed by automated conformance tests that build this Dockerfile and assert ownership semantics from resulting layers/filesystem.

**Risks / edge cases**
- Name-based ownership may be image-dependent; failures can occur if user/group entries differ from assumptions.
- UID/GID-only behavior can vary if tooling incorrectly resolves or normalizes IDs.
- `RUN ls -al /usr/bin/script` does not by itself verify all copied targets or ownership matrix.

**Study notes**
- Good minimal matrix for `COPY --chown`; review paired test assertions in harness to confirm all variants are actually checked, not just build success.

---

## `sources/virtualization-containers/buildah/tests/conformance/testdata/copychown/script`

**Purpose**
- Minimal executable payload used as a copy source in ownership tests.

**Important symbols / configuration**
- Shebang: `#!/bin/bash`
- Behavior: `exit 0` (always succeeds if run).

**Dependencies**
- Requires `/bin/bash` in runtime image if executed.

**Integration role**
- Copied repeatedly with different `--chown` options to validate metadata handling independent of script logic.

**Risks / edge cases**
- Not ownership-aware itself; any validation must come from filesystem metadata checks in the test harness.

**Study notes**
- Keeps content deterministic so test focuses on copy/chown semantics.

---

## `sources/virtualization-containers/buildah/tests/conformance/testdata/copychown/script2`

**Purpose**
- Secondary payload for multi-source `COPY` case (`script script2 /usr/local/bin/`).

**Important symbols / configuration**
- Shebang: `#!/bin/bash`
- Behavior: `exit 1` (always fails if run).

**Dependencies**
- Requires `/bin/bash` if executed.

**Integration role**
- Distinguishes second source file in multi-input copy path; helps ensure both inputs receive configured ownership (`--chown=3`).

**Risks / edge cases**
- If test accidentally executes it, intentional non-zero exit could fail unrelated steps.

**Study notes**
- Likely chosen to make accidental execution obvious during debugging (contrasts with `script` exit code).

