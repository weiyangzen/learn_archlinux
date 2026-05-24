# Research: sources/desktop/gtk/demos/widget-factory/icons/view-refresh.gpa

Source group: `group-010408-e261110559ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/widget-factory/icons/checked.gpa`

**Purpose**
- Defines a small checkmark icon (`16x16`) with GPA/Grappa metadata for state-driven rendering/animation.

**Important symbols / configuration**
- Root:
  - `xmlns:gpa='https://www.gtk.org/grappa'`
  - `gpa:version='1'`
  - `gpa:state='0'` (default initial state)
- Path `id='path0'`:
  - Geometry: `d='M 3 9 L 6 12 L 13 4'` (checkmark stroke)
  - Styling: `stroke-width='2'`, rounded caps/joins, `fill='none'`
  - GPA bindings:
    - `gpa:states='1'` (path associated with state 1)
    - `gpa:stroke='foreground'` (theme/foreground-driven color)
    - `gpa:transition-type='animate'`
    - `gpa:transition-duration='0.4'`
    - `gpa:transition-easing='ease'`

**Dependencies**
- SVG path/stroke rendering support.
- GPA/Grappa attribute consumer (GTK demo runtime) to interpret `gpa:*` attributes and state transitions.
- Theming pipeline that provides `foreground` color token.

**Integration role**
- Likely used as a stateful “checked” indicator asset in Widget Factory demos, showing how icon strokes can animate when state changes.

**Risks / caveats**
- If GPA attributes are ignored, it still renders statically but loses transition behavior.
- `gpa:states='1'` implies behavior depends on external state machine; mismatched state driving can make the icon appear wrong/inactive.
- Very small canvas (`16x16`) can expose aliasing differences across renderers/scales.

**Study notes**
- Useful minimal example of GPA state+transition on a single path.
- Good reference for foreground token usage via `gpa:stroke` instead of hardcoded color.

---

### `sources/desktop/gtk/demos/widget-factory/icons/view-refresh.gpa`

**Purpose**
- Defines a larger refresh/sync icon (`64x64`) with multi-state behavior, including static rotation on one state and continuous spinning on another.

**Important symbols / configuration**
- Root:
  - `gpa:version='1'`, `gpa:state='0'`
- Main path `id='path0'`:
  - Complex arc/arrow geometry in `d=...`
  - Base stroke style: `stroke-width='8'`, round caps/joins, `fill='none'`
  - Color fallback/mix: `stroke='url("#gpa:foreground") rgb(0,0,0)'`
  - GPA-specific:
    - `gpa:stroke='foreground'`
    - `gpa:fill='none'`
    - `gpa:stroke-width='2 8 12'` (state-varying stroke widths, exact mapping inferred)
- Embedded animation elements:
  - `<set ... to='rotate(90 31.5 31.5)' begin='gpa:states(1).begin' end='gpa:states(1).end'/>`
    - Applies fixed 90° rotation while state 1 is active.
  - `<animateTransform ... type='rotate' begin='gpa:states(2).begin' end='gpa:states(2).end' dur='800ms' repeatCount='indefinite' from='90 31.5 31.5' to='450 31.5 31.5'/>`
    - Continuous spinning during state 2.

**Dependencies**
- SVG/SMIL animation support for `set` and `animateTransform`.
- GPA runtime support for `gpa:states(N).begin/end` event hooks.
- Theme foreground token availability.

**Integration role**
- Demonstrates richer interactive icon behavior in GTK Widget Factory: idle vs oriented vs active-refresh spinner states.
- Serves as an example of combining GPA state control with standard SVG animation primitives.

**Risks / caveats**
- Reliance on SMIL/event timing can be renderer-sensitive; unsupported environments may degrade to static icon.
- Multiple transform writers (`set` + `animateTransform`) can conflict if state transitions overlap unexpectedly.
- `gpa:stroke-width='2 8 12'` semantics are runtime-defined; unclear mapping without GPA docs may cause inconsistent appearance across implementations.

**Study notes**
- Good specimen for studying GPA state lifecycle (`begin/end`) orchestration.
- The `from='90 ...' to='450 ...'` pattern confirms full 360° spin offset from an initial 90° orientation.

