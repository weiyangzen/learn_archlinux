# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/add/not-dir-dir/Dockerfile

Source group: `group-027463-e01e9f8db205`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/add/not-dir-dir/Dockerfile`

**Purpose**
- Defines a conformance case for `ADD` where destination path `/new-directory` already exists as a non-directory (created by `touch`), then a tar archive with a directory entry `new-directory/` is added at root.

**Important symbols/configuration**
- `FROM mirror.gcr.io/busybox`: minimal base for deterministic shell/file behavior.
- `RUN touch /new-directory`: forces destination type conflict (file vs directory).
- `ADD test.tar /`: triggers archive extraction semantics.
- `RUN ls -ld /new-directory`: post-condition probe to inspect final node type/metadata.

**Dependencies**
- Depends on local fixture `test.tar` in same folder.
- Depends on Dockerfile/Buildah `ADD` archive extraction behavior and BusyBox utilities (`touch`, `ls`).

**Integration role**
- One of multiple sibling `tests/conformance/testdata/add/*` edge cases (e.g., `dir-not-dir`, `populated-dir-not-dir`), used by the conformance harness to validate path-type conflict handling in `ADD`.

**Risks**
- Behavior can differ across engines if conflict resolution rules around archive directory entries are interpreted differently.
- The `ls -ld` assertion is observational; actual pass/fail logic is likely external in test harness rules.

**Study notes**
- Compare expected outcome against sibling fixtures to infer intended spec rule for `file -> directory` conflicts.
- If debugging failures, inspect whether engine replaces file with dir, errors, or preserves file.

---

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/add/not-dir-dir/test.tar`

**Purpose**
- Minimal tar fixture crafted to contain only a directory entry `new-directory/`, used to test extraction into a pre-existing non-directory path.

**Important symbols/configuration**
- `tar -tvf` shows one entry: `drwxrwxr-x ... new-directory/` (size `0`).
- Header indicates ustar format and directory typeflag (`5`), with no regular file payload.

**Dependencies**
- Consumed by the Dockerfile’s `ADD test.tar /`.
- Relies on extractor honoring tar directory header semantics.

**Integration role**
- Input artifact for the `not-dir-dir` conformance scenario; isolates behavior to directory-entry extraction without extra file-content side effects.

**Risks**
- Binary fixture is opaque in review; accidental regeneration with different metadata (uid/gid/mode/mtime) may change behavior in strict comparisons.
- Some runtimes may normalize metadata differently, obscuring whether failure is type conflict vs metadata variance.

**Study notes**
- Treat this as a semantic fixture, not just data: single-entry directory tar is intentional.
- For deeper triage, unpack in a temp root and trace node-type transitions before/after `ADD`.

