# Research: sources/virtualization-containers/buildah/tests/bud/env/Dockerfile.env-precedence

Source group: `group-027393-f94ac88f7cf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/bud/env/Dockerfile.check-env`

- **Purpose**: Minimal fixture to verify basic `ENV` persistence in a built image (`foo=bar`).
- **Important symbols/config**: `ENV foo=bar` is the only assertion target.
- **Dependencies**: `alpine` base image availability.
- **Integration role**: Baseline control case for env-related `bud` tests; other tests can compare against this simple known-good behavior.
- **Risks**: External dependency on `alpine` pull; no explicit output/assertion in file itself, so harness must inspect image metadata or runtime env.
- **Study notes**: Useful as the simplest repro when debugging ENV parsing/storage regressions.

### `sources/virtualization-containers/buildah/tests/bud/env/Dockerfile.env-from-image`

- **Purpose**: Confirms env variable inheritance from the parent image (`env-from-image`).
- **Important symbols/config**: `RUN echo "@${envcheck}@"` indicates expectation that `envcheck` already exists in base image.
- **Dependencies**: A prebuilt/fixture image named `env-from-image` with `envcheck` set.
- **Integration role**: Tests cross-image env propagation (base image -> child build step).
- **Risks**: Fragile if fixture image is missing, renamed, or changed; output-based check can be noisy if shell expansion differs.
- **Study notes**: Pair with the definition of `env-from-image` fixture to understand intended inherited value.

### `sources/virtualization-containers/buildah/tests/bud/env/Dockerfile.env-precedence`

- **Purpose**: Validates precedence between CLI-provided build args/env and `ENV` set in Dockerfile, across multi-stage builds.
- **Important symbols/config**:
  - Stage 1: defaults `a=b`, `c=d`; observes CLI vars `E`, `G` before override; then `ENV E=E G=G` should dominate later `RUN`.
  - Stage 2 (`FROM 0`): similar pattern with `w/x`, `y/z`, then `I/K`.
- **Dependencies**: `alpine`; test harness must pass expected CLI values for `E,G,I,K`.
- **Integration role**: Core behavioral test for imagebuilder ENV resolution and stage-local state transitions.
- **Risks**: Relies on exact builder semantics; if parser/executor behavior changes, assertions may fail despite intentional upstream changes. Also depends on comments matching actual harness inputs.
- **Study notes**: Key file for understanding Buildah’s ENV precedence contract and multi-stage env isolation.

### `sources/virtualization-containers/buildah/tests/bud/env/Dockerfile.env-same-file`

- **Purpose**: Ensures `ENV` set in Dockerfile is immediately available to subsequent `RUN` in the same file/stage.
- **Important symbols/config**: `ENV envcheck "unique.test.string"` then echoed as `:${envcheck}:` for unambiguous matching.
- **Dependencies**: `alpine`.
- **Integration role**: Direct regression check for intra-stage env visibility/order of instruction execution.
- **Risks**: Mostly low; assertion depends on output parsing around delimiters.
- **Study notes**: The unique sentinel string is intentional to reduce false positives in log matching.

### `sources/virtualization-containers/buildah/tests/bud/env/Dockerfile.special-chars`

- **Purpose**: Exercises handling of special characters and command substitution syntax in `ENV` value parsing.
- **Important symbols/config**: `ENV LIB="$(PREFIX)/lib"` should be stored as literal string per Dockerfile semantics (not shell-executed at parse time).
- **Dependencies**: `docker.io/ubuntu` base image pull access.
- **Integration role**: Guards against incorrect interpolation/evaluation of `$(...)` in env assignments.
- **Risks**: External registry dependency; potential ambiguity if test harness expects literal vs expanded behavior without explicit runtime check in file.
- **Study notes**: Good probe for parser compliance around quoting, `$`, and parentheses in ENV instructions.

