# Research: sources/virtualization-containers/buildah/tests/bud/multiarch/Containerfile.reset-platform

Source group: `group-027420-1e240fdc715b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Containerfile.reset-platform`
**Purpose**
- Validates platform scoping/reset behavior in multi-stage builds by forcing one stage to a foreign architecture and ensuring the final stage stays on default/preferred architecture.

**Important symbols / configuration**
- `ARG FOREIGNARCH`: injected architecture suffix (used in `linux/$FOREIGNARCH`).
- `FROM --platform=linux/$FOREIGNARCH busybox AS foreign`: explicit non-default platform stage.
- `COPY --from=foreign /bin/busybox /bin/busybox.foreign`: cross-stage artifact transfer for binary comparison.
- `RUN ! cmp ...`: asserts binaries differ (host/default vs foreign arch).

**Dependencies**
- `busybox` image availability for both default and foreign arch variants.
- Working cross-platform pull/selection and stage copy logic in build engine.
- `arch`, `ls`, `cmp` utilities in image (provided by BusyBox toolchain).

**Integration role**
- Regression test for Buildah `bud` multiarch behavior, specifically platform override isolation and stage copy semantics.

**Risks**
- Flaky if `FOREIGNARCH` equals host arch (comparison would fail expectation).
- Depends on manifest coverage of `busybox` for requested foreign arch.
- `arch` output format differences could affect diagnostics (not assertion here).

**Study notes**
- Core assertion is binary inequality, not command output.
- Good probe for “platform leaks” from one stage into subsequent default stage resolution.

---

## `Dockerfile`
**Purpose**
- Ensures non-default architecture handling does not corrupt stage-to-stage copy or image-reference copy behavior.

**Important symbols / configuration**
- Stage `base`: captures `/etc/apk/arch` to `/root/arch-base`.
- `COPY --from=base ...`: verifies internal stage copy remains valid.
- `COPY --from=alpine /etc/apk/arch /root/`: verifies external image copy resolves preferred architecture.
- `RUN cmp ...`: asserts copied arch markers match current stage architecture.

**Dependencies**
- `alpine` image with `/etc/apk/arch`.
- Correct `COPY --from=<stage>` and `COPY --from=<image>` semantics.
- `cmp` present in Alpine base.

**Integration role**
- Multiarch correctness check for Buildah regarding source selection in both stage and image-based `COPY`.

**Risks**
- If runtime architecture resolution policy changes, expectations may need updates.
- Implicit reliance on `alpine` manifest list behavior.

**Study notes**
- Distinguishes two code paths: stage artifact copy vs registry image file extraction.
- Uses minimal immutable marker (`/etc/apk/arch`) as architecture truth source.

---

## `Dockerfile.built-in-args`
**Purpose**
- Verifies built-in platform args are populated and usable in Dockerfile logic under multiarch builds.

**Important symbols / configuration**
- `FROM --platform=$BUILDPLATFORM alpine`: build stage pinned to build platform.
- Declares: `TARGETPLATFORM`, `TARGETOS`, `TARGETARCH`, `BUILDPLATFORM`.
- `RUN echo ...`: emits resolved values for validation in test harness/log inspection.

**Dependencies**
- Build engine support for Dockerfile built-in platform args.
- Alpine shell execution for emitting values.

**Integration role**
- Conformance/compatibility test for Buildah’s handling of Docker/BuildKit-style platform variables.

**Risks**
- Mostly diagnostic; if harness does not parse output, failures may be less strict.
- Behavior may vary if args are unset in non-multiarch invocation contexts.

**Study notes**
- This file checks arg wiring, not cross-compilation correctness.
- `FROM --platform=$BUILDPLATFORM` is key to separating build host context from target metadata.

---

## `Dockerfile.fail`
**Purpose**
- Negative test: build should fail when executed on any non-`amd64` platform context.

**Important symbols / configuration**
- `RUN test \`arch\` = x86_64`: hard gate expecting `x86_64`.

**Dependencies**
- Alpine `arch` + `test` command behavior.
- Ability to execute `RUN` in target platform environment (native/emulated).

**Integration role**
- Ensures test matrix catches non-amd64 execution paths and proper failure propagation in multiarch scenarios.

**Risks**
- On pure amd64 runs, it passes by design; usefulness depends on matrix including non-amd64.
- `arch` naming conventions can differ (`amd64` vs `x86_64`), though Alpine typically uses expected output.

**Study notes**
- Intentionally brittle assertion to force a deterministic fail on foreign platforms.
- Comments indicate dual failure mechanism: execution failure or explicit test failure.

---

## `Dockerfile.fail-multistage`
**Purpose**
- Exercises failure handling and stage chaining across many stages; validates behavior when a late-middle stage fails after multiple successful copies.

**Important symbols / configuration**
- `ARG SAFEIMAGE`: externally provided known-good image.
- Repeated `COPY --from=<index> /timestamped /timestamped`: deep stage dependency chain.
- `RUN false` in stage 3: intentional failure injection.
- `RUN sleep 0`: lightweight no-op runs to force stage execution.

**Dependencies**
- `SAFEIMAGE` must contain `/etc/os-release`.
- Build engine must preserve stage artifacts and correctly stop/report on failing stage.
- `touch -r` utility in base image.

**Integration role**
- Stress/regression test for multi-stage graph execution, artifact propagation by numeric stage index, and fail-fast semantics.

**Risks**
- If `SAFEIMAGE` lacks required tools/files, failures may be for wrong reason.
- Numeric stage references are sensitive to stage ordering edits.
- Could mask bug origin if harness only checks non-zero exit.

**Study notes**
- Useful for diagnosing whether prior stages remain accessible up to failure boundary.
- Designed to ensure failure in stage 3 prevents meaningful continuation.

---

## `Dockerfile.no-run`
**Purpose**
- Validates multiarch manifest selection and cross-stage `COPY` behavior without executing `RUN` (useful where emulation/runtime unavailable).

**Important symbols / configuration**
- `ARG SAFEIMAGE`: alternate manifest-list image with partial platform overlap.
- `FROM docker.io/library/alpine`: known manifest-list source stage.
- `COPY Dockerfile.no-run /root/` then `COPY --from=0 ...`: file-based stage artifact check only.

**Dependencies**
- Access to `docker.io/library/alpine`.
- `SAFEIMAGE` as valid manifest list.
- Build context must include `Dockerfile.no-run`.

**Integration role**
- Coverage for “no runtime execution” path: tests platform-aware pull + copy logic independently of container command execution.

**Risks**
- Network/registry access instability can affect outcomes.
- If file path/context differs in harness, copy may fail for unrelated reasons.
- Partial platform overlap may produce platform-resolution edge behavior.

**Study notes**
- Good complement to `RUN`-based tests, isolating resolver and copier logic.
- Explicitly crafted for environments where running foreign-arch binaries is unreliable/unavailable.

