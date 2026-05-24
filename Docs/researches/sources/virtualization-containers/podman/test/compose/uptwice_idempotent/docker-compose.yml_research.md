# Research: sources/virtualization-containers/podman/test/compose/uptwice_idempotent/docker-compose.yml

Source group: `group-034827-40ea9f867560`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/compose/uptwice_idempotent/docker-compose.yml`

**Purpose**
- Minimal Compose fixture for an idempotency test: one long-running service so repeated `up -d` calls can be checked for “already running” behavior instead of recreation.

**Important symbols / configuration**
- `services.app`: single service under test.
- `image: alpine`: tiny base image to keep test lightweight.
- `command: top`: keeps container alive, enabling stable state checks across consecutive `up` calls.

**Dependencies**
- Relies on Podman Compose support for Compose YAML service definitions.
- Pull/access to `alpine` image in test environment.

**Integration role**
- Acts as the deterministic input fixture for `tests.sh`; container naming (`uptwice_idempotent-app-1`) is derived from project dir + service name and is asserted in test output.

**Risks**
- Hard coupling to generated naming conventions (project/service/index).
- If default command/entrypoint behavior or compose naming changes, test may fail without actual idempotency regression.

**Study notes**
- This file intentionally avoids volumes/networks/env complexity to isolate one behavior: second `up -d` should not recreate an already running service container.

---

### FILE: `sources/virtualization-containers/podman/test/compose/uptwice_idempotent/tests.sh`

**Purpose**
- Verifies idempotency of `podman_compose up -d`: running it again should report container as `Running`, not recreated.

**Important symbols / configuration**
- `output=$(podman_compose up -d 2>&1)`: captures both stdout/stderr due to Podman Compose messaging behavior.
- `expected=" Container uptwice_idempotent-app-1  Running"`: exact expected status line.
- `is "$output" "$expected" "no container recreation in compose up (#24950)"`: assertion with issue reference context.

**Dependencies**
- Test harness providing `podman_compose` wrapper and `is` assertion helper.
- Podman/Compose runtime and the fixture `docker-compose.yml`.

**Integration role**
- Regression test tied to issue `#24950`; protects against future changes that recreate containers or emit unexpected warnings/errors during repeated `up`.

**Risks**
- Very brittle exact-string assertion (spacing, capitalization, naming, extra lines).
- Comment acknowledges “horrible output check”: noisy stderr/stdout behavior can cause false negatives.
- Locale/output-format differences could break test independently of functional correctness.

**Study notes**
- Key intent is dual: idempotency + cleanliness of command output.
- If stabilizing later, prefer semantic checks (container ID unchanged / state query) plus tolerant log matching.

