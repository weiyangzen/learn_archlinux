# Research: sources/virtualization-containers/buildah/tests/bud/copy-chown/Containerfile.chown_user

Source group: `group-027350-4e10857be7bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/bud/copy-chown/Containerfile.chown_user`

- **Purpose**: Positive test fixture for `COPY --chown` using a **username** (not numeric UID/GID), with user created earlier in the build.
- **Important symbols/configuration**:
  - `ARG SAFEIMAGE` + `FROM $SAFEIMAGE`: base image is injected by test harness.
  - `ENV MYUSER=myuser`: canonical username used in later steps.
  - `RUN adduser -D -h /"${MYUSER}" "${MYUSER}"`: creates user/home.
  - `COPY --chown="${MYUSER}" ./copychown.txt /somewhere`: ownership should resolve to that user.
  - `RUN stat -c "%U:%G" /somewhere`: validates owner/group names.
- **Dependencies**:
  - Base image must provide `adduser` and GNU/compatible `stat -c`.
  - Build context must include `copychown.txt`.
- **Integration role**: Verifies Buildah `bud` supports symbolic owner resolution during `COPY`.
- **Risks**:
  - `adduser -D` and `stat -c` are distro-dependent; fragile if `SAFEIMAGE` changes semantics.
  - No explicit assertion in file; likely relies on expected stdout in external test harness.
- **Study notes**: Good contrast case against numeric-ID and malformed-flag fixtures in same directory.

---

### `sources/virtualization-containers/buildah/tests/bud/copy-chown/Dockerfile`

- **Purpose**: Positive baseline for `COPY --chown` with explicit numeric `UID:GID`.
- **Important symbols/configuration**:
  - `FROM alpine`
  - `COPY --chown=2367:3267 copychown.txt /tmp`
  - `RUN stat -c "user:%u group:%g" /tmp/copychown.txt`
  - `CMD /bin/sh` (keeps image runnable; not central to ownership check)
- **Dependencies**:
  - Alpine userland tools (`stat`) and presence of `copychown.txt`.
- **Integration role**: Confirms numeric ownership assignment path works in `bud`.
- **Risks**:
  - Numeric IDs may not map to names, but test checks `%u/%g` so that is intentional.
  - Output-format coupling to specific `stat` behavior.
- **Study notes**: This is the clean “known-good” counterpart to `Dockerfile.bad*`.

---

### `sources/virtualization-containers/buildah/tests/bud/copy-chown/Dockerfile.bad`

- **Purpose**: Negative syntax fixture for invalid `COPY --chown` flag form.
- **Important symbols/configuration**:
  - Uses `COPY --chown 2367:3267 ...` (missing `=`), unlike valid `--chown=...`.
- **Dependencies**:
  - Same context dependency on `copychown.txt`; parsing should fail before runtime checks matter.
- **Integration role**: Ensures parser rejects malformed `--chown` usage.
- **Risks**:
  - If parser becomes permissive/CLI-compat changes, expected failure may flip.
- **Study notes**: Useful to track strictness vs Dockerfile syntax compatibility decisions.

---

### `sources/virtualization-containers/buildah/tests/bud/copy-chown/Dockerfile.bad2`

- **Purpose**: Negative fixture for unresolved variable expansion in `--chown`.
- **Important symbols/configuration**:
  - `COPY --chown=${BOGUS}:${BOGUS} ...` with no `ARG/ENV BOGUS` defined.
- **Dependencies**:
  - Parser/evaluator behavior for undefined variables in Dockerfile flags.
- **Integration role**: Validates Buildah error handling for invalid ownership spec produced by undefined vars.
- **Risks**:
  - Behavior can differ by engine (empty expansion vs hard error), so portability expectations should be explicit in harness.
- **Study notes**: Captures config-time validation, not filesystem-level ownership behavior.

---

### `sources/virtualization-containers/buildah/tests/bud/copy-chown/copychown.txt`

- **Purpose**: Minimal payload file copied in all fixtures.
- **Important symbols/configuration**:
  - Plain text content; no special metadata.
- **Dependencies**:
  - Must exist in build context for `COPY` instructions to execute.
- **Integration role**: Stable target for ownership assertions after `COPY --chown`.
- **Risks**:
  - Low risk; accidental rename/path change would break multiple test fixtures.
- **Study notes**: Shared artifact ties all positive/negative `COPY --chown` test cases together.

