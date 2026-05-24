# Research: sources/virtualization-containers/buildah/tests/bud/base-with-arg/Containerfilebad

Source group: `group-027321-f35ccdae4f9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/base-with-arg/Containerfile`

**Purpose**
- Multi-stage test fixture validating platform-aware stage selection using build args like `TARGETPLATFORM`/`TARGETARCH`.
- Exercises dynamic `FROM platform-${TARGETARCH}` resolution.

**Important symbols / configuration**
- `FROM --platform=$TARGETPLATFORM alpine AS build`: base stage parameterized by platform.
- `LABEL architecture=$TARGETARCH`: records chosen architecture metadata.
- Per-arch stages (`platform-amd64`, `platform-arm64`, `platform-386`, `platform-arm/v7`, etc.) set `ENV BUILT_FOR=...`.
- Final selection: `FROM platform-${TARGETARCH} AS final`.
- Verification action: `RUN echo "This is built for ${BUILT_FOR}"`.

**Dependencies**
- Requires Buildah/Dockerfile frontend support for:
  - Build-time platform args (`TARGETPLATFORM`, `TARGETARCH`).
  - Arg expansion in `FROM` stage names.
- Depends on `alpine` image availability.

**Integration role**
- Acts as a positive-path test input for `bud` behavior around architecture-targeted stage dispatch.

**Risks / edge cases**
- Stage names containing `/` (`platform-arm/v7`, `platform-arm/v6`) may stress parser/stage-name handling.
- If `TARGETARCH` doesn’t match an existing stage token, build should fail at final `FROM`.
- Behavior may vary across builders if automatic platform args differ.

**Study notes**
- Key mechanism is late binding of stage name via variable expansion, not runtime branching.
- `LABEL architecture=$TARGETARCH` provides a cheap trace point when inspecting built images.

---

## `sources/virtualization-containers/buildah/tests/bud/base-with-arg/Containerfile2`

**Purpose**
- Tests user-defined build arg (`CUSTOM_TARGET`) controlling final stage selection.

**Important symbols / configuration**
- `ARG CUSTOM_TARGET` declared before any `FROM`.
- Two selectable stages: `platform-first`, `platform-second`.
- Final dynamic stage: `FROM platform-${CUSTOM_TARGET} AS final`.

**Dependencies**
- Requires caller to pass `CUSTOM_TARGET` (e.g., via `--build-arg` or arg file).
- Uses `alpine` as base.

**Integration role**
- Positive fixture for verifying custom arg interpolation in `FROM` stage references.

**Risks / edge cases**
- Invalid `CUSTOM_TARGET` value leads to missing stage reference.
- If arg propagation semantics change, this fixture detects regressions quickly.

**Study notes**
- Contrasts with `Containerfile` by using explicit `ARG` declaration rather than auto-injected platform args.

---

## `sources/virtualization-containers/buildah/tests/bud/base-with-arg/Containerfilebad`

**Purpose**
- Negative fixture ensuring undeclared args cannot be used for stage selection.

**Important symbols / configuration**
- No `ARG CUSTOM_TARGET` declaration.
- Still attempts `FROM platform-${CUSTOM_TARGET} AS final`.
- Inline comment states expected failure.

**Dependencies**
- Same stage layout as `Containerfile2` minus arg declaration.

**Integration role**
- Validates strictness/validation path in parser/build logic for undefined arg expansion in `FROM`.

**Risks / edge cases**
- If builder permissively treats undefined args as empty/default, this test would expose a policy mismatch.
- Error-message stability may matter if tests assert exact text.

**Study notes**
- Good companion to `Containerfile2`: same structure isolates one variable (arg declaration presence).

---

## `sources/virtualization-containers/buildah/tests/bud/base-with-arg/first.args`

**Purpose**
- Build-arg file selecting `platform-first`.

**Important symbols / configuration**
- `CUSTOM_TARGET=first`.

**Dependencies**
- Intended for use with tooling that accepts arg files (e.g., Buildah build args file option).

**Integration role**
- Externalizes test input for `Containerfile2` success-path scenario 1.

**Risks / edge cases**
- Formatting is minimal; parser tolerance for whitespace/comments not exercised.

**Study notes**
- Keeps test invocation deterministic and avoids CLI duplication.

---

## `sources/virtualization-containers/buildah/tests/bud/base-with-arg/second.args`

**Purpose**
- Build-arg file selecting `platform-second`.

**Important symbols / configuration**
- `CUSTOM_TARGET=second`.

**Dependencies**
- Same arg-file mechanism as `first.args`.

**Integration role**
- Externalized input for alternate success-path in `Containerfile2`, confirming variable stage routing across multiple values.

**Risks / edge cases**
- Same as `first.args`; only value differs, so test coverage is about branch selection.

**Study notes**
- Pairing `first.args`/`second.args` helps ensure dynamic `FROM` resolution is value-sensitive, not hardcoded.

