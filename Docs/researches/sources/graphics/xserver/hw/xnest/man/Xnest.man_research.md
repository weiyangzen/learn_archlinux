# Research: sources/graphics/xserver/hw/xnest/man/Xnest.man

Source group: `group-022418-556f69a1ec7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xnest/man/Xnest.man`

### Purpose
- Man page for `Xnest`, documenting behavior as both:
  - an X client of a “real” X server, and
  - an X server for nested clients.
- Defines user-facing CLI contract, runtime expectations, and known limitations.

### Important Symbols / Configuration
- Core runtime selector: `-display <string>` (fallback to `DISPLAY` env var).
- Debug/regen controls: `-sync`, `-full`.
- Visual configuration:
  - `-class <StaticGray|GrayScale|StaticColor|PseudoColor|TrueColor|DirectColor>`
  - `-depth <int>`
  - Interacts with standard `-cc`; last occurrence wins.
- Window/screen layout:
  - `-geometry WxH+X+Y`, `-bw <int>`, `-name <string>`, `-scrns <int>`, `-parent <window_id>`.
- Colormap behavior:
  - `-install` bypasses WM colormap handling.
  - Uses `WM_COLORMAP_WINDOWS` property for expected WM integration.
- Screen saver mode: `-sss`.
- Explicit statement: no RANDR-based root resizing/rotation/reflection support.

### Dependencies
- Standard X server sample implementation options (`Xserver` man page).
- Real server capability requirements:
  - Visual classes/depths must be supported (`xdpyinfo` suggested for discovery).
  - SHAPE extension assumed at runtime unless Xnest compiled without SHAPE support.
- Window-manager cooperation expected for `WM_COLORMAP_WINDOWS`.
- Font loading depends on both local and remote font paths (nested + real server paths).

### Integration Role
- Documentation bridge between Xnest implementation and operators/users.
- Encodes operational model for multi-display usage (e.g., `:1`, `:2`) and multi-screen addressing (`:1.1`).
- Clarifies behavior that impacts host session state (keyboard/pointer controls changed on real server).
- Records contract/limitations that downstream tooling and distro docs should align with.

### Risks / Limitations Noted in Source
- Known instability: random crashes, memory leaks (explicitly listed in `BUGS`).
- Poor behavior with heterogeneous visual depths.
- Potential WM incompatibilities for colormap handling; `-install` may require disabling WM temporarily.
- SHAPE requirement is static (compile-time), not dynamically negotiable.
- Fonts are a practical failure point due to dual-path requirement.
- Some comments indicate potentially stale statements (e.g., old WM/XRX notes).

### Study Notes
- Cross-check implementation against documented options precedence (`-class` vs `-cc`) and regen semantics (`-full`).
- Verify current code path for SHAPE hard dependency and whether any runtime probing exists now.
- Inspect how `WM_COLORMAP_WINDOWS` is populated and whether modern WMs still need `-install`.
- Confirm whether `BUGS` section still reflects current behavior or historical residue.
- Compare with related docs (`Xserver`, `xdpyinfo`, `X`) for consistency in option semantics.

