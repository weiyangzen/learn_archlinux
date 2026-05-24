# Research: sources/virtualization-containers/buildah/tests/bud/add-chown/Dockerfile.bad

Source group: `group-027313-8565b4e18449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/bud/add-chown/Dockerfile`

**Purpose**
- Positive test fixture for `bud` handling of `ADD --chown=...` in Dockerfile builds.

**Important symbols / configuration**
- `FROM alpine`: minimal base image for fast test setup.
- `ADD --chown=2367:3267 addchown.txt /tmp`: key behavior under test (numeric UID:GID ownership assignment during add).
- `RUN stat -c "user:%u group:%g" /tmp/addchown.txt`: runtime verification of resulting ownership.
- `CMD /bin/sh`: keeps image runnable; not central to ownership assertion.

**Dependencies**
- Build context must include `addchown.txt`.
- Base image must provide `stat` with `-c` formatting support (as used in Alpine environments in this suite).

**Integration role**
- Serves as the canonical “good” case in `tests/bud/add-chown`, validating successful parsing and execution of `--chown=<uid>:<gid>` for `ADD`.

**Risks**
- Test portability depends on `stat` behavior/flags in the chosen base image.
- Numeric IDs may behave differently if later test logic assumes name resolution (this file does not).

**Study notes**
- Focus on parser acceptance of `--chown=` form and whether ownership is applied at extract/copy time, not post-hoc.

---

### `sources/virtualization-containers/buildah/tests/bud/add-chown/Dockerfile.bad`

**Purpose**
- Negative test fixture for invalid `ADD --chown` syntax.

**Important symbols / configuration**
- `ADD --chown 2367:3267 addchown.txt /tmp`: intentionally different flag form from the good fixture.
- Remaining `RUN stat ...` and `CMD` mirror the good file to isolate syntax difference.

**Dependencies**
- Same context/base dependencies as the good fixture (`alpine`, `addchown.txt`), though expected failure should occur earlier (parse/validation stage).

**Integration role**
- Provides a failure-case companion to ensure `bud` rejects malformed or unsupported `--chown` usage.

**Risks**
- Exact failure point/message may vary by parser implementation/version, making assertions brittle if tests over-specify text.

**Study notes**
- Diff against the good Dockerfile is the key: presence/absence of `=` after `--chown` is the only substantive change.

---

### `sources/virtualization-containers/buildah/tests/bud/add-chown/addchown.txt`

**Purpose**
- Minimal payload file used by `ADD` in both good/bad Dockerfile fixtures.

**Important symbols / configuration**
- Plain text content only; no special metadata encoded here.

**Dependencies**
- Must exist in build context at expected relative path for `ADD`.

**Integration role**
- Acts as deterministic input artifact so ownership checks target a known file (`/tmp/addchown.txt`).

**Risks**
- Low risk; changes to filename/path would break fixture coupling with Dockerfiles.

**Study notes**
- Content is irrelevant to ownership semantics; file presence and resulting path are what matter for the test.

