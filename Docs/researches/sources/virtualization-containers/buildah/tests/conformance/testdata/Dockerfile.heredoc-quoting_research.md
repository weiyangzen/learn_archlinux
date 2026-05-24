# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.heredoc-quoting

Source group: `group-027459-5d1515e4d9c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.add`
- **Purpose:** Conformance case for `ADD` from remote URLs, destination path normalization, and behavior under user switches.
- **Important symbols/config:** `USER 1001` then `USER root`; `ADD <url> README.md`, `.`, `A`, `./a`, `./b/a`, `./b/.`, and `/tmp/` destination forms.
- **Dependencies:** External network access to GitHub raw files and zip archive; base image `mirror.gcr.io/busybox`.
- **Integration role:** Exercises parser/executor semantics for remote `ADD` and path handling that downstream tests compare against Docker-compatible behavior.
- **Risks/study notes:** Highly network-flaky; no explicit `RUN` assertions here, so validation likely happens via harness-side image inspection or build success criteria.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_1`
- **Purpose:** Basic multi-stage `COPY --from` file transfer.
- **Important symbols/config:** Stage alias `as base`; deterministic timestamp via `touch -t @1485449953`; `COPY --from=base /a /`.
- **Dependencies:** `busybox` shell utilities (`touch`, `ls`).
- **Integration role:** Baseline for stage-to-stage copy correctness.
- **Risks/study notes:** Timestamp pinning suggests comparisons may include metadata stability, not only existence.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_10`
- **Purpose:** Copy single file to destination path without trailing slash.
- **Important symbols/config:** `COPY --from=base /a/1 /a/b/c`; assertion `ls /a/b/c && ! ls /a/b/1`.
- **Dependencies:** Multi-stage build; shell negation `!`.
- **Integration role:** Verifies destination is treated as the explicit target file path, not as parent dir placement.
- **Risks/study notes:** Semantics are sensitive to trailing-slash rules; easy source of engine divergence.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_11`
- **Purpose:** Copy directory source into nested destination without trailing slash.
- **Important symbols/config:** `COPY --from=base /a /a/b/c`; expects `/a/b/c/1`.
- **Dependencies:** `mkdir`, `touch`, `ls`.
- **Integration role:** Distinguishes directory-copy behavior from file-copy behavior in path resolution.
- **Risks/study notes:** Directory-vs-file source type drives semantics; regression risk if normalization changes.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_12`
- **Purpose:** Validate `--from` source path without leading slash.
- **Important symbols/config:** `COPY --from=base a /a`; assertion keeps `/a/1` and rejects `/a/a`.
- **Dependencies:** Path canonicalization in builder.
- **Integration role:** Ensures source path `a` resolves consistently (root-relative in stage FS for this test intent).
- **Risks/study notes:** Relative-path interpretation is historically inconsistent across implementations.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_13`
- **Purpose:** Validate `a/.` source form from another stage.
- **Important symbols/config:** `COPY --from=base a/. /a`; expect copied contents, not nested `a` directory.
- **Dependencies:** Dot-suffix path semantics.
- **Integration role:** Confirms “copy directory contents” behavior with `/.`.
- **Risks/study notes:** `/.` handling is a frequent edge-case in file operation implementations.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_2`
- **Purpose:** Copy file onto same absolute path in target stage.
- **Important symbols/config:** `COPY --from=base /a /a`.
- **Dependencies:** Minimal multi-stage support.
- **Integration role:** Checks overwrite/create behavior when src/dest names match.
- **Risks/study notes:** Useful for catching unintended path rewriting.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_3`
- **Purpose:** Verify destination `.` respects `WORKDIR`.
- **Important symbols/config:** `WORKDIR /b`; `COPY --from=base /a .`; assert `/b/a`.
- **Dependencies:** `WORKDIR` state propagation to `COPY`.
- **Integration role:** Ensures relative destination paths are evaluated in active working directory.
- **Risks/study notes:** Breaks if engine resolves `.` against `/` instead of `WORKDIR`.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_3_1`
- **Purpose:** Relative destination path with explicit subpath under `WORKDIR`.
- **Important symbols/config:** `WORKDIR /b`; `COPY --from=base /a ./b`; assert `/b/b`.
- **Dependencies:** Relative path join logic.
- **Integration role:** Tests that `./b` becomes `/b/b` and receives copied file.
- **Risks/study notes:** Ambiguous-looking path often exposes join/canonicalization bugs.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_4`
- **Purpose:** Copy directory contents using trailing slash.
- **Important symbols/config:** `COPY --from=base /a/b/ /b/`; expects `/b/1` and `/b/2`, rejects `/a`.
- **Dependencies:** Directory traversal/copy semantics.
- **Integration role:** Confirms that source directory contents land directly in destination directory.
- **Risks/study notes:** Trailing slash semantics are a classic compatibility hotspot.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_5`
- **Purpose:** Copy with wildcard expansion from source stage.
- **Important symbols/config:** `COPY --from=base /a/b/* /b/`; negative checks for `/b/a` and `/b/b`.
- **Dependencies:** Globbing support in `COPY` implementation.
- **Integration role:** Ensures wildcard copies matched files only, not parent dirs.
- **Risks/study notes:** Wildcard expansion order and match behavior can vary by implementation.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_6`
- **Purpose:** Copy using `/.` content-selection syntax.
- **Important symbols/config:** `COPY --from=base /a/b/. /b/`; expects only `1`, `2` in `/b`.
- **Dependencies:** Dot-path content flattening behavior.
- **Integration role:** Alternative to wildcard/trailing slash coverage for same intended result.
- **Risks/study notes:** Good guardrail against accidentally copying container directory node itself.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_7`
- **Purpose:** Rename file during cross-stage copy.
- **Important symbols/config:** `COPY --from=base /b /a`; assert `/a` exists and `/b` absent.
- **Dependencies:** File-to-file destination handling.
- **Integration role:** Validates simple rename semantics.
- **Risks/study notes:** Can fail if engine incorrectly treats destination as directory by default.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_8`
- **Purpose:** Copy file into existing destination directory.
- **Important symbols/config:** Source `/a/b`; destination `/a`; assert `/a` listing and no `/b` at root.
- **Dependencies:** File-into-dir placement logic.
- **Integration role:** Confirms resulting file location under target directory context.
- **Risks/study notes:** Distinguishes target dir semantics from rename semantics in previous case.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.copyfrom_9`
- **Purpose:** Copy single file to destination ending with `/`.
- **Important symbols/config:** `COPY --from=base /a/1 /a/b/c/`; expects `/a/b/c/1`.
- **Dependencies:** Auto-create parent directories.
- **Integration role:** Tests trailing-slash “destination is directory” behavior.
- **Risks/study notes:** Pairs with `_10` to prove slash-sensitive behavior split.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.edgecases`
- **Purpose:** Broad parser/semantic edge-case suite for many Dockerfile instructions and syntaxes.
- **Important symbols/config:** Deprecated `MAINTAINER`, dual `ONBUILD RUN`, `ONBUILD COPY`; shell/json `RUN`/`CMD`; multiline escapes; multiple `ENV` styles; `EXPOSE`, `USER user:group`, `VOLUME` array/string forms, `WORKDIR`, final `ADD`/`COPY`.
- **Dependencies:** Build context required for `ADD . /` and `COPY . copy`; busybox base and shell.
- **Integration role:** Regression net for lexer/parser robustness and instruction normalization.
- **Risks/study notes:** High ambiguity density; failures can be syntax, semantic, or context-related; comments explicitly test continuation handling.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.env`
- **Purpose:** Stress-test `ENV` parsing and escaping rules.
- **Important symbols/config:** `key value` and `key=value` forms; space escapes; single/double quote interactions; escaped quotes; multiline terminal `ENV ... \` block that must remain last line.
- **Dependencies:** Parser correctness; line continuation behavior.
- **Integration role:** Ensures tokenizer and value unescaping match expected Dockerfile semantics.
- **Risks/study notes:** Extremely fragile to whitespace/editing; final continued line constraint is intentional test structure.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.exposedefault`
- **Purpose:** Minimal check for `EXPOSE` metadata handling.
- **Important symbols/config:** `EXPOSE 3469`.
- **Dependencies:** None beyond base image parse/build.
- **Integration role:** Baseline for default protocol/port metadata emission.
- **Risks/study notes:** Small test, but useful to isolate `EXPOSE` regressions from larger Dockerfiles.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.heredoc-quoting`
- **Purpose:** Comprehensive matrix for heredoc expansion behavior in `RUN`, `COPY`, and `ADD`.
- **Important symbols/config:** `ARG argA`, `ENV varA`; quoted vs unquoted delimiters (`<<EOF` vs `<<"EOF"`); local assignments inside heredoc; outputs to `/run-*.txt`, `/copy-*.txt`, `/add-*.txt`; final `touch -r /etc/passwd /*.txt` normalizes mtimes.
- **Dependencies:** Builder heredoc support; shell variable expansion; globbing in final `touch`.
- **Integration role:** Validates interpolation boundaries and consistency across instruction types.
- **Risks/study notes:** Very high combinatorial coverage; quoting rules are easy to regress; timestamp normalization hints that harness may compare filesystem artifacts deterministically.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.margs`
- **Purpose:** Validate automatic platform build args across multiple stages.
- **Important symbols/config:** `ARG BUILDPLATFORM/BUILDOS/BUILDARCH/BUILDVARIANT/TARGET*`; writes values to files after `/`→`_` transform; second stage redeclares args; `COPY --from=0 first/* ./first/`; final `touch -r /etc/os-release ...`.
- **Dependencies:** Engine-provided automatic ARGs; `sed`; multi-stage copy.
- **Integration role:** Confirms availability/scope of platform args per stage and deterministic artifact production.
- **Risks/study notes:** Behavior can vary with builder backend and explicit `--platform`; good diagnostic of cross-build metadata plumbing.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.quoted-arg`
- **Purpose:** Test ARG values containing spaces/quotes and ARG expansion across derived stages.
- **Important symbols/config:** `ARG quoted="words with quotes"`; `ARG expanded=$quoted`; `printf "%q\n"` writes escaped values in `lower` and `upper` stages (`upper` from `lower`).
- **Dependencies:** `bash`-style `%q` behavior in CentOS image tooling.
- **Integration role:** Verifies parsing + propagation semantics of quoted ARG expansion through stage lineage.
- **Risks/study notes:** `%q` output is shell-dependent; this intentionally couples test to command behavior as a serialization format.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.reusebase`
- **Purpose:** Ensure stage reuse preserves prior filesystem and `ENV`.
- **Important symbols/config:** `FROM ... AS base`; create `/1`; `ENV LOCAL=/1`; second `FROM base`; `RUN find $LOCAL`.
- **Dependencies:** Stage naming and inheritance.
- **Integration role:** Confirms that rebasing from a previous stage carries both file and env state.
- **Risks/study notes:** Useful for catching lost metadata/state when creating descendant stages.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.run.args`
- **Purpose:** Verify `RUN` argument forms and shell-vs-exec behavior.
- **Important symbols/config:** Shell form (`RUN echo ...`), explicit binary (`RUN /bin/echo ...`), JSON exec form, and `sh -c` with positional `$1` (`"", "outer"`).
- **Dependencies:** `/bin/sh`, `/bin/echo` in busybox.
- **Integration role:** Checks command parsing and argument passing semantics across forms.
- **Risks/study notes:** `$1` test is subtle and catches incorrect argv wiring to `sh -c`.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/Dockerfile.shell`
- **Purpose:** Validate `SHELL` directive affects subsequent `RUN`.
- **Important symbols/config:** `SHELL ["/bin/bash", "-xc"]` then `RUN env`.
- **Dependencies:** Base image must include `/bin/bash`; otherwise build fails.
- **Integration role:** Ensures non-default shell and flags are honored by executor.
- **Risks/study notes:** `-x` tracing can alter logs and expose env details; this is intentional for visibility in conformance runs.

