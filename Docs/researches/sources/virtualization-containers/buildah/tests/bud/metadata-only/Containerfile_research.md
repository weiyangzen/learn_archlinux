# Research: sources/virtualization-containers/buildah/tests/bud/metadata-only/Containerfile

Source group: `group-027415-803d79e31e53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/bud/metadata-only/Containerfile`

### Purpose
Defines a minimal image used to test **metadata-only handling** in Buildah `bud` workflows. It sets common metadata fields without adding files or running build steps.

### Important symbols / configuration
- `FROM alpine`: tiny base image for deterministic, fast tests.
- `LABEL testlabel=testvalue`: static image label to validate label persistence/introspection.
- `ENV TESTVAR=testvalue`: environment variable metadata expected at runtime/container config.
- `USER nobody`: default runtime user set in image config (non-root behavior check).
- `CMD ["/bin/sh"]`: default command in exec-form JSON array.

### Dependencies
- External base image availability: `alpine` (registry pull required unless cached).
- Buildah/OCI image config semantics for `LABEL`, `ENV`, `USER`, and `CMD`.

### Integration role
Likely used by Buildah test cases under `tests/bud/metadata-only` to verify that `bud` correctly writes and preserves image configuration fields when no filesystem mutations are involved.

### Risks / edge cases
- Floating tag `alpine` is not pinned, so base digest drift can affect reproducibility.
- `USER nobody` may differ across distros/images in UID/GID mapping expectations.
- Tests may pass/fail differently in offline CI if image pull is unavailable.

### Study notes
- This file is intentionally minimal: all directives affect image config metadata.
- Good fixture for comparing expected output of `buildah inspect` or OCI config JSON fields.
- Useful baseline when isolating metadata regressions from layer/content changes.

