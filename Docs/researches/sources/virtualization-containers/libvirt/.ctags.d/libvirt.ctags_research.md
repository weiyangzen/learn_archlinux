# Research: sources/virtualization-containers/libvirt/.ctags.d/libvirt.ctags

Source group: `group-029524-b9375cd408cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/.ctags.d/libvirt.ctags`

### Purpose
Project-local `ctags` configuration for libvirt source indexing. It tunes how tag generation traverses files and how C-related inputs are interpreted.

### Important configuration
- `--recurse`: scan directories recursively.
- `--exclude=*.orig`: skip backup/merge artifact files.
- `--exclude=*.html` and `--exclude=*.html.in`: avoid indexing docs/templates as code symbols.
- `--langmap=c:+.h.in`: treat `.h.in` template headers as C sources for tagging.
- `--c-kinds=+p`: include C function prototypes (`p`) in generated tags, not just definitions.

### Dependencies
- Depends on a compatible `ctags` implementation (typically Universal Ctags) supporting these flags.
- Assumes libvirt contains generated/template headers (`.h.in`) worth indexing.

### Integration role
- Improves developer navigation (jump-to-definition/prototype) across the repo.
- Aligns symbol indexing with libvirt’s build-time templated C headers and source layout.

### Risks / caveats
- If a non-compatible `ctags` is used, some options may be ignored or fail.
- Indexing prototypes can increase tag noise (more entries per symbol).
- Excluding HTML files may hide embedded code snippets from tag search (intentional tradeoff).

### Study notes
- This file is tooling metadata, not runtime behavior.
- Key intent is better code-intel fidelity for C templates and API declarations in a large C codebase.

