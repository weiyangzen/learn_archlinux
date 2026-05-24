# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/copyblahblub/Dockerfile2

Source group: `group-027480-820733ee6a33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/buildah/tests/conformance/testdata/copyblahblub/Dockerfile](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/conformance/testdata/copyblahblub/Dockerfile)
- **Purpose:** Minimal conformance fixture to validate `COPY firstdir/seconddir /var` behavior with a relative source path in build context.
- **Important symbols/config:** `FROM mirror.gcr.io/busybox`, `COPY firstdir/seconddir /var`, and two `RUN ls -la ...` checks.
- **Dependencies:** Requires `busybox` image from `mirror.gcr.io`; requires build-context content under `firstdir/seconddir` (including expected `dir-a` based on later `ls`).
- **Integration role:** Acts as a baseline COPY test case in Buildah conformance data, verifying resulting filesystem layout under `/var`.
- **Risks:** Output-driven checks (`ls`) can be brittle across tooling/log parsing; dependence on external image mirror can introduce network flakiness.
- **Study notes:** Compare with `Dockerfile2` to isolate relative-vs-absolute source path handling in `COPY`.

### [sources/virtualization-containers/buildah/tests/conformance/testdata/copyblahblub/Dockerfile2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/conformance/testdata/copyblahblub/Dockerfile2)
- **Purpose:** Variant fixture testing `COPY /firstdir/seconddir /var` (leading slash in source path).
- **Important symbols/config:** Same structure as `Dockerfile`, but source path is absolute-like (`/firstdir/...`) in instruction text.
- **Dependencies:** Same `busybox` base and same expected build-context subtree.
- **Integration role:** Validates parser/implementation semantics for leading-slash source in `COPY`, likely against Docker compatibility expectations.
- **Risks:** Different engines may normalize or reject leading-slash context paths differently; this can surface cross-runtime incompatibilities.
- **Study notes:** Primary analytical axis is behavioral delta versus `Dockerfile`; identical `RUN ls` steps make comparison focused.

### [sources/virtualization-containers/buildah/tests/conformance/testdata/copyblahblub/Dockerfile3](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/conformance/testdata/copyblahblub/Dockerfile3)
- **Purpose:** Multi-stage conformance fixture combining context `COPY` and stage-to-stage `COPY --from=0`.
- **Important symbols/config:** Two `FROM` stages; first stage copies `/firstdir/seconddir` to `/var`; second stage uses `COPY --from=0 /var/dir-a /var`; validation via `ls /var` and `ls /var/file-a`.
- **Dependencies:** Same external `busybox` image; depends on stage-0 produced path `/var/dir-a` and expected file content (`file-a`).
- **Integration role:** Tests Buildah’s multi-stage artifact transfer semantics, especially directory copy flattening/placement when copying from another stage.
- **Risks:** Stage index coupling (`--from=0`) is fragile if file is edited; assumptions about resulting file location (`/var/file-a`) may differ across edge-case implementations.
- **Study notes:** Key check is not only whether copy succeeds, but whether `/var/dir-a` becomes `/var/file-a`-reachable in stage 2, indicating expected directory-content placement behavior.

