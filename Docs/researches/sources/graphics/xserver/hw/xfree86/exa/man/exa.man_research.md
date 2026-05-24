# Research: sources/graphics/xserver/hw/xfree86/exa/man/exa.man

Source group: `group-022385-2ba75f1609b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xfree86/exa/man/exa.man`

### Purpose
`exa.man` is the manpage for **EXA**, an X.Org 2D acceleration architecture/API used by video drivers. It documents EXA as a **driver-loaded module** (not standalone) and explains debug/perf tuning knobs.

### Important Symbols / Configuration
- `Option "EXANoComposite" "boolean"`  
  Disables acceleration of Render Composite ops. Default: `No`.
- `Option "EXANoUploadToScreen" "boolean"`  
  Disables accelerated pixmap upload to framebuffer. Default: `No`.
- `Option "EXANoDownloadFromScreen" "boolean"`  
  Disables accelerated pixmap download from framebuffer; explicitly warns some drivers require successful `DownloadFromScreen`. Default: `No`.
- `Option "MigrationHeuristic" "anystr"`  
  Selects pixmap migration strategy for debugging/perf experiments. Documented values: `"always"`, `"greedy"`, `"smart"`. Default listed as `always`.
- Metadata/macros:
  - `.TH EXA @drivermansuffix@ @vendorversion@`
  - See-also references to `Xorg` and `xorg.conf` via `@appmansuffix@` / `@filemansuffix@`.

### Dependencies
- Depends on X.Org manpage toolchain/macros and substitution variables (`@...@`) during build/install.
- Operationally depends on a video driver that loads EXA and exposes these `xorg.conf` options.

### Integration Role
- Documentation interface between EXA internals and driver/user configuration.
- Positions EXA relative to XAA and Render extension acceleration tradeoffs.
- Guides targeted debugging rather than normal runtime tuning.

### Risks / Caveats
- Options are explicitly **not for general use**; misuse may degrade performance or break rendering paths.
- `EXANoDownloadFromScreen` can break drivers that depend on that path.
- Potential doc ambiguity for `MigrationHeuristic`: text says default heuristic is generally best, but also lists default as `always`; worth cross-checking against implementation/history.

### Study Notes
- Key concept: EXA optimizes Render acceleration while trading off differently than XAA.
- This manpage is primarily a debug/perf troubleshooting reference.
- Follow-up reading anchors: driver-specific manpage for enablement details, plus `xorg.conf` option semantics.

