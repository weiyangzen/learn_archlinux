# Research: sources/graphics/xserver/hw/kdrive/Xkdrive.man

Source group: `group-022363-4c651d810a29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/kdrive/Xkdrive.man`

**Purpose**
- Manual page for the `Xkdrive` family (“tiny X server”), documenting shared runtime behavior/options across kdrive-based servers.
- Acts as user/operator-facing contract for CLI options and expected behavior.

**Important symbols / configuration**
- Program identity: `.TH Xkdrive`, synopsis shows `Xfbdev [:display] [option ...]`.
- Shared options documented:
- `-dumb`: disable hardware acceleration.
- `-origin X,Y`: place next screen in Xinerama virtual space.
- `-screen WxH[xD[xF]][@rotation]`: sets geometry/depth/frequency/rotation (`0/90/180/270`).
- `-softCursor`: disable hardware cursor.
- `-videoTest`: start briefly then exit (probe-style behavior).
- `-zaphod`: disable pointer-crossing screen switching.
- `-2button` / `-3button`: enable/disable middle-button emulation by chording.
- Cross-references indicate dependence on generic X server option model (`Xserver(1)`).

**Dependencies**
- Documentation-level dependency on manpage macros (`.TH`, `.SH`, `.TP`) and related manuals: `X`, `Xserver`, `xdm`, `xinit`, `Xvesa`, `Xfbdev`.
- Implies runtime dependency on specific kdrive server binaries (e.g., `Xfbdev`, `Xvesa`) rather than a single `Xkdrive` executable.

**Integration role**
- Common documentation node for all kdrive variants; specific servers are expected to extend/override in their own manpages.
- Provides stable CLI semantics that scripts/startup tooling can target across kdrive backends.

**Risks**
- Historical timestamp (`2001`) suggests possible drift versus current implementation; options may be incomplete or outdated.
- Synopsis naming (`Xfbdev`) inside `Xkdrive.man` can confuse users about binary-to-manpage mapping.
- Rotation/depth/frequency parsing syntax is compact and error-prone for operators.

**Study notes**
- Verify each documented option against actual option parsing in `hw/kdrive/*` sources.
- Compare with server-specific manpages (`Xfbdev(1)`, `Xvesa(1)`) for divergences.
- Check packaging/install rules to confirm how this common manpage is exposed to end users.

---

## FILE: `sources/graphics/xserver/hw/kdrive/meson.build`

**Purpose**
- Minimal Meson entry point for the `hw/kdrive` subtree; delegates build logic to child directories.

**Important symbols / configuration**
- `subdir('src')`
- `subdir('ephyr')`
- No local options, targets, or conditionals in this file.

**Dependencies**
- Build-time dependency on presence and correctness of:
- `sources/graphics/xserver/hw/kdrive/src/meson.build`
- `sources/graphics/xserver/hw/kdrive/ephyr/meson.build`
- Overall dependency on Meson’s `subdir()` processing order and variable scope inheritance.

**Integration role**
- Connects kdrive core (`src`) and Xephyr-related components (`ephyr`) into the top-level X server build graph.
- Defines structural composition only; feature toggles likely live in parent or child Meson files.

**Risks**
- Because it is purely delegating, missing/renamed child dirs immediately break configuration.
- Any required ordering assumptions between `src` and `ephyr` are implicit, not documented here.

**Study notes**
- Inspect both child `meson.build` files to map actual targets, options, and install artifacts.
- Trace upward to parent Meson files for kdrive enable/disable switches and platform guards.

