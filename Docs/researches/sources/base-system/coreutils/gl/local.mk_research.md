# Research: sources/base-system/coreutils/gl/local.mk

Source group: `group-001144-1a1fe584f29a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/gl/local.mk`

### Purpose
`gl/local.mk` is an Automake fragment (included by top-level `Makefile.am`) that declares **extra source artifacts to distribute** via `EXTRA_DIST`.  
It does not define build rules here; it ensures these `gl/` (gnulib-related) files are present in release tarballs and source distributions.

### Important Symbols / Configuration
- **`EXTRA_DIST += ...`**: appends a long, explicit file list.
- Covered paths include:
  - `gl/lib/*` C sources/headers (utility/runtime helpers),
  - `gl/modules/*` module descriptors and patch diffs,
  - `gl/tests/*` test sources,
  - `gl/local.mk` itself.
- High-signal listed units include:
  - numeric parsing/comparison (`cl-strtod*`, `strnumcmp*`, `xdectoint*`),
  - randomness (`rand-isaac`, `randint`, `randperm`, `randread`),
  - filesystem/path helpers (`xfts`, `root-dev-ino`, `targetdir`, `fd-reopen`),
  - time/buffer helpers (`dtimespec-bound`, `buffer-lcm`, `mbbuf`),
  - advisory/SELinux-like helpers (`fadvise`, `smack`).

### Dependencies
- Build-system dependency on **Automake** semantics (`EXTRA_DIST`).
- Structural dependency on project’s **gnulib import layout** under `gl/`.
- Indirect dependency on top-level `Makefile.am` include order and dist targets.

### Integration Role
This file acts as the **distribution manifest slice** for gnulib-originated sources in coreutils.  
It helps keep source releases complete even for files not directly compiled in every configuration.

### Risks
- **Manifest drift**: newly added/renamed `gl/*` files may be missed, causing incomplete source tarballs.
- **Stale entries**: removed files left in list can break `make dist` workflows.
- **Manual maintenance burden**: long explicit lists are error-prone without regeneration tooling.
- **Patch artifacts in dist** (`*.diff` in `gl/modules`) may need scrutiny for release hygiene/compliance workflows.

### Study Notes
- Trace where `gl/local.mk` is included in top-level `Makefile.am` to confirm evaluation order.
- Compare this list with current `gl/lib`, `gl/modules`, `gl/tests` tree to detect drift.
- Check whether this file is auto-generated/synced by gnulib tooling or hand-maintained in this repo.
- For behavior impact, inspect consumers of listed `gl/lib/*` units in program-specific make fragments and source files.

