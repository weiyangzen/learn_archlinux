# Research: sources/virtualization-containers/moby/internal/testutil/fixtures/load/frozen.go

Source group: `group-032771-5036d213aac3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/internal/testutil/fixtures/load/frozen.go`

- **Purpose**: Provides Linux test-fixture image bootstrapping for Moby integration tests. It ensures requested images exist locally by either loading a pre-frozen image set (`/docker-frozen-images`) or pulling pinned references discovered from a Dockerfile.
- **Primary flow**: `FrozenImagesLinux` checks each requested image with `ImageInspect`, builds a missing list, then:
  - loads from local frozen tar stream via `loadFrozenImages` if `/docker-frozen-images` exists, or
  - pulls mapped references via `pullImages` otherwise.
  - Applies retag/removal normalization (notably `hello-world:latest -> hello-world:frozen`).
- **Important symbols/config**:
  - `const frozenImgDir = "/docker-frozen-images"`: switch between offline fixture load vs network pulls.
  - `DOCKERFILE` env var (default `Dockerfile`): used to locate the Dockerfile containing frozen image list script invocation.
  - `readFrozenImageList`: parses lines after `RUN ./contrib/download-frozen-image-v2.sh` and matches only requested tags.
  - OpenTelemetry spans/events throughout (`otel`, `trace`, status codes) for observability.
- **Dependencies**:
  - Moby client API calls: `ImageInspect`, `ImageLoad`, `ImagePull`, `ImageTag`, `ImageRemove`.
  - `jsonmessage.DisplayStream` for Docker progress output.
  - External system dependency on `tar` binary via `exec.LookPath("tar")`.
  - `github.com/pkg/errors` for wrapped error propagation.
- **Integration role**: Acts as fixture loader glue between integration test startup and image availability, supporting both hermetic/offline (preloaded frozen dir) and online (pull-by-reference) execution environments.
- **Risks / caveats**:
  - `TODO`-documented behavior mismatch: when frozen dir exists, it loads all frozen images, not just requested ones.
  - `tarCmd.Start()` return value is ignored; startup failure may be masked and surfaced later indirectly.
  - `tarCmd` stderr is buffered but never surfaced, reducing diagnosability on tar failures.
  - `readFrozenImageList` does not check `scanner.Err()` and may silently ignore scan errors.
  - `pullImages` returns only one error from concurrent pulls (`<-chErr`), losing additional failures.
  - If requested images are missing from parsed Dockerfile mapping, function may succeed without pulling them (silent gap).
  - `exec.Command` is not context-bound; cancellation does not directly terminate `tar`.
- **Study notes**:
  - The code intentionally normalizes image aliases for tests (`hello-world:frozen`) and removes source refs after retagging to keep local state lean.
  - Observability is strong at span granularity; error reporting could be improved by preserving subprocess stderr and aggregation of concurrent pull failures.

