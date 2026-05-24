# Research: sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/builder.go

Source group: `group-033853-e60e2f85f1f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/LICENSE`
- **Purpose:** MIT license text for vendored `github.com/morikuni/aec`.
- **Important terms:** Permissive use/copy/modify/distribute/sublicense rights; requires preserving copyright + license notice.
- **Dependencies:** None.
- **Integration role:** Establishes legal reuse conditions for this vendored dependency inside Moby.
- **Risks:** Compliance risk if notices are removed from redistributed copies.
- **Study notes:** Standard MIT warranty/liability disclaimer (`"AS IS"`).

## `sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/README.md`
- **Purpose:** Public usage guide and feature index for ANSI escape helper library.
- **Important symbols/config:** Documents cursor movement, erase, scroll, SGR styles/colors, RGB converters, `Builder`, `Reset`, and `Apply`.
- **Dependencies:** Assumes ANSI-capable terminal behavior; links to GoDoc and ANSI reference.
- **Integration role:** Developer-facing contract for how upstream expects APIs to be used.
- **Risks:** Terminal support variability; some styles/colors may not render consistently.
- **Study notes:** Recommends appending `aec.Reset` after style/color usage; includes progress-bar example aligned with `sample.gif`.

## `sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/aec.go`
- **Purpose:** Implements non-SGR ANSI control sequences (cursor, erase, scroll, visibility/reporting).
- **Important symbols/config:**
- `EraseMode` + `EraseModes.{Tail,Head,All}` constants via init.
- Cursor APIs: `Up/Down/Right/Left/NextLine/PreviousLine/Column/Position`.
- Screen APIs: `EraseDisplay`, `EraseLine`, `ScrollUp`, `ScrollDown`.
- Globals: `Save`, `Restore`, `Hide`, `Show`, `Report`.
- **Dependencies:** `fmt.Sprintf`; package internals `newAnsi`, `esc`, `empty`.
- **Integration role:** Core terminal-control layer used directly and through `Builder`.
- **Risks:**
- `ScrollUp/ScrollDown` accept `int`; negative values are not blocked and may generate invalid/undefined CSI.
- `Column(0)` and `Position(0,0)` are allowed even if many terminals are 1-based.
- Save/Restore mixes SCO + DEC escapes for compatibility; behavior can still vary by terminal.
- **Study notes:** Functions return `empty` for zero movement in many cases, reducing no-op output.

## `sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/ansi.go`
- **Purpose:** Defines ANSI abstraction and composition mechanics.
- **Important symbols/config:**
- `const esc = "\x1b["`, `const Reset = "\x1b[0m"`.
- `type ANSI` interface: `String()`, `With(...ANSI)`, `Apply(string)`.
- `ansiImpl` concrete type; `newAnsi`, `concat`, package-level `Apply`.
- **Dependencies:** `fmt` (interface embedding) and `strings.Join`.
- **Integration role:** Shared primitive used by all generators (`aec.go`, `sgr.go`, `builder.go`).
- **Risks:**
- `Apply` always appends `Reset`, even if wrapping plain cursor controls; can be unnecessary in some contexts.
- Concatenation does no validation/deduplication of escape sequences.
- **Study notes:** The model is immutable-by-construction from caller perspective (new values returned on combine).

## `sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/builder.go`
- **Purpose:** Fluent API wrapper around `ANSI.With(...)` for chainable construction.
- **Important symbols/config:**
- `Builder{ANSI ANSI}`, `EmptyBuilder`, `NewBuilder`, `With`.
- Large method surface mirroring cursor/erase/scroll/style/color APIs.
- RGB convenience methods: `RGB3Bit*`, `RGB8Bit*`.
- **Dependencies:** All symbols from `aec.go`, `sgr.go`, `ansi.go`.
- **Integration role:** Ergonomic layer for composing complex sequences in user code.
- **Risks:**
- Every chain step allocates a new builder/concatenated string; fine for CLI-scale usage, less ideal for tight loops.
- API breadth increases maintenance burden (many wrappers to keep in sync).
- **Study notes:** `EmptyBuilder` initialized in `init()` with `empty`, making chain start explicit and reusable.

## `sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/sample.gif`
- **Purpose:** Visual demo asset referenced by README example.
- **Important symbols/config:** Binary GIF (`GIF87a`) file; no source code symbols.
- **Dependencies:** None at runtime for library; documentation asset only.
- **Integration role:** Demonstrates expected terminal animation/progress-bar output for readers.
- **Risks:** Binary asset can become stale vs. behavior/examples.
- **Study notes:** README links it as `![sample](./sample.gif)`; useful for docs validation, not functional behavior.

## `sources/virtualization-containers/moby/vendor/github.com/morikuni/aec/sgr.go`
- **Purpose:** Implements SGR (Select Graphic Rendition) style/color generation plus RGB quantization helpers.
- **Important symbols/config:**
- Types: `RGB3Bit`, `RGB8Bit`.
- Converters: `NewRGB3Bit`, `NewRGB8Bit`.
- Color funcs: `Color3BitF/B`, `Color8BitF/B`, `FullColorF/B`.
- Style globals: `Bold`, `Faint`, `Italic`, `Underline`, `Blink*`, `Inverse`, `Conceal`, `CrossOut`, `Frame`, `Encircle`, `Overline`.
- Palette globals: normal/light FG and BG, plus defaults.
- **Dependencies:** `fmt.Sprintf`; shared `newAnsi`, `esc`.
- **Integration role:** Provides all styling/color constants used directly and by `Builder`.
- **Risks:**
- `NewRGB8Bit` uses division by `43` to map 0..255 to cube indices; quantization is coarse by design.
- Not all terminals support extended SGR features (e.g., `Encircle`, rapid blink, truecolor).
- **Study notes:** `init()` precomputes static ANSI objects, minimizing repeated format work for common styles.

