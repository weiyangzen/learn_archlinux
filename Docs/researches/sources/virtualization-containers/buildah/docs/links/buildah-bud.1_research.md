# Research: sources/virtualization-containers/buildah/docs/links/buildah-bud.1

Source group: `group-027257-e1ef640f78f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/docs/links/buildah-bud.1`

**Purpose**
- This file is a manpage linker stub, not full documentation content.
- `.so man1/buildah-build.1` tells `man`/`groff` to include/render the `buildah-build(1)` page when `buildah-bud(1)` is requested.

**Important symbols / configuration**
- `.so`: roff directive for source inclusion.
- `man1/buildah-build.1`: target manpage path (section 1 command docs).
- Implies `buildah bud` is documented as an alias or compatibility entry for `buildah build`.

**Dependencies**
- Depends on the existence and install location of `man1/buildah-build.1`.
- Depends on manpage toolchain behavior supporting `.so` includes during packaging/runtime.

**Integration role**
- Acts as a docs-level alias bridge so users invoking `man buildah-bud` land on canonical build docs.
- Reduces duplication and keeps command docs synchronized by reusing one authoritative manpage.

**Risks**
- Broken link risk if target file is renamed/moved without updating this stub.
- Packaging/layout differences across distros could break resolution if manpath structure changes.
- No standalone fallback content if inclusion fails.

**Study notes**
- Treat this as an indirection file; analyze behavior/options in `buildah-build.1` for substantive command semantics.
- In audits, verify all `.so` link stubs resolve correctly in built/man-installed artifacts.

