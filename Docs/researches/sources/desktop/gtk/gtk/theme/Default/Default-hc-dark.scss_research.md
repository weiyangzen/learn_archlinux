# Research: sources/desktop/gtk/gtk/theme/Default/Default-hc-dark.scss

Source group: `group-010617-343a6ea83c4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/theme/Default/Default-dark.scss`
- **Purpose:** Entry wrapper for the normal-contrast dark Default GTK theme.
- **Important symbols/config:** Sets `$variant: 'dark'` and `$contrast: 'normal'`.
- **Dependencies:** Imports `colors`, `drawing`, `common`, `colors-public`.
- **Integration role:** Drives one compiled variant (`Default-dark.css`), then included by GTK wrapper CSS/gressource at build.
- **Risks:** Import order matters for variable/mixin availability and where exported `@define-color` lines land in output.
- **Study notes:** Minimal file by design; behavior is defined almost entirely in imported partials.

### `sources/desktop/gtk/gtk/theme/Default/Default-hc-dark.scss`
- **Purpose:** Entry wrapper for high-contrast dark variant.
- **Important symbols/config:** `$variant: 'dark'`, `$contrast: 'high'`.
- **Dependencies:** Imports `colors`, `colors-public`, `drawing`, `common`.
- **Integration role:** Produces `Default-hc-dark.css` (high-contrast inverse variant).
- **Risks:** High-contrast overrides in `_colors.scss` are global once set; downstream styles rely on those altered tokens.
- **Study notes:** Different import order vs normal dark (`colors-public` earlier), but still after `colors`, so exported names resolve.

### `sources/desktop/gtk/gtk/theme/Default/Default-hc.scss`
- **Purpose:** Entry wrapper for high-contrast light variant.
- **Important symbols/config:** `$variant: 'light'`, `$contrast: 'high'`.
- **Dependencies:** Imports `colors`, `colors-public`, `drawing`, `common`.
- **Integration role:** Produces `Default-hc.css`.
- **Risks:** Same HC override caveats as hc-dark; tuning here affects accessibility-critical contrast globally.
- **Study notes:** Thin dispatcher; actual variant differences are in `_colors.scss` conditionals and `_common.scss` rules.

### `sources/desktop/gtk/gtk/theme/Default/Default-light.scss`
- **Purpose:** Entry wrapper for normal-contrast light variant, plus maintainer guidance comments.
- **Important symbols/config:** `$variant: 'light'`, `$contrast: 'normal'`; guidance says most edits should go to `_common.scss`.
- **Dependencies:** Imports `colors`, `drawing`, `common`, `colors-public`.
- **Integration role:** Produces `Default-light.css` (baseline theme flavor).
- **Risks:** Comments indicate color proliferation is discouraged; ad-hoc new color variables increase maintenance cost.
- **Study notes:** Acts as canonical “default” configuration for non-dark, non-HC behavior.

### `sources/desktop/gtk/gtk/theme/Default/README`
- **Purpose:** Build and maintenance instructions for Default theme SCSS.
- **Important symbols/config:** Explains 4 variants (`light`, `dark`, `hc`, `hc-dark`), output naming (`Default-$variant.css`, GTK wrapper `gtk-$variant.css`).
- **Dependencies:** Requires Sass tooling (`sassc`) and Meson build pipeline.
- **Integration role:** Documents that SCSS compiles to CSS then into GTK gresource for runtime.
- **Risks:** Generated CSS is not intended for manual editing; out-of-tree build can hide where artifacts appear if unfamiliar.
- **Study notes:** Clear module ownership: `_common.scss` (widget rules), `_colors.scss`, `_colors-public.scss`, `_drawing.scss`.

### `sources/desktop/gtk/gtk/theme/Default/_colors-public.scss`
- **Purpose:** Exports internal theme palette as GTK named colors via `@define-color` for app/WM consumption.
- **Important symbols/config:** Exposes `theme_*`, `insensitive_*`, `unfocused_*`, semantic colors (`warning`, `error`, `success`, `accent`), WM colors (`wm_*`), content/text view backgrounds.
- **Dependencies:** Relies on color variables from `_colors.scss` and variant state (`$variant`).
- **Integration role:** Public API surface for third-party app color mixing and WM integration.
- **Risks:** File itself warns this is effectively API; renaming/removing keys can break external themes/apps/WM expectations.
- **Study notes:** Uses `#{"" + $var}` pattern to avoid Sass string warnings; uses CSS Color 4 forms (`hsl(from ...)`, `rgb(from ...)`).

### `sources/desktop/gtk/gtk/theme/Default/_colors.scss`
- **Purpose:** Core design-token palette and derived state colors for all variants.
- **Important symbols/config:** Defines base tokens (`$base_color`, `$bg_color`, `$fg_color`, etc.), state tokens (selected/insensitive/backdrop), component tokens (scrollbar, switch, check/radio), semantic tokens (`$warning_color`, `$error_color`, etc.), and high-contrast override block (`@if $contrast == 'high'`).
- **Dependencies:** Requires `$variant` and `$contrast` from wrapper files; consumed broadly by `_drawing.scss` and `_common.scss`.
- **Integration role:** Single source of truth for color semantics across widgets and states.
- **Risks:** Small token changes cascade widely; HC override block mutates previously defined variables, so order and assumptions are critical.
- **Study notes:** Strong use of derivation (`mix`, `darken`, `lighten`, `transparentize`) keeps explicit color count low.

### `sources/desktop/gtk/gtk/theme/Default/_common.scss`
- **Purpose:** Main stylesheet logic for GTK widgets; largest behavior surface of the Default theme.
- **Important symbols/config:** Global timing/radius tokens, utility function `gtkalpha`, many placeholders (`%selected_items`, `%linked`, `%osd_button`, etc.), and extensive widget/state selectors (entries, buttons, lists, trees, popovers, headerbars, notebooks, scrollbars, dialogs, sidebars, file chooser, emoji picker, CSD/SSD window decorations).
- **Dependencies:** Heavy dependence on `_colors.scss` tokens and `_drawing.scss` mixins (`focus-ring`, `entry`, `button`, `check`, `headerbar_fill`, `overshoot`), plus GTK-specific CSS nodes/properties (`-gtk-icon-source`, `-gtk-scaled`, `-gtk-icontheme`).
- **Integration role:** Encodes final visual behavior and interaction states for nearly all GTK controls across variants.
- **Risks:** Very high coupling and selector complexity; regressions can be broad. Multiple `FIXME` markers indicate known technical debt. Asset naming (`$asset_prefix/$asset_suffix`) tightly couples CSS to generated icon/png inventory.
- **Study notes:** Architecture pattern is token-driven + mixin-driven + placeholders for reuse; best entry points for change are component-local blocks, not global wildcard rules.

### `sources/desktop/gtk/gtk/theme/Default/_drawing.scss`
- **Purpose:** Reusable drawing primitives/mixins/functions used by `_common.scss`.
- **Important symbols/config:** `focus-ring`, `_shadows`, `entry`, `button`, `headerbar_fill`, `overshoot`, `check`, helper `_border_color`, default button base `$_default_button_c`.
- **Dependencies:** Consumes palette/state tokens from `_colors.scss` and `$variant`-dependent logic.
- **Integration role:** Centralizes rendering recipes so component rules in `_common.scss` stay declarative.
- **Risks:** Mixin behavior changes are systemic; one tweak can alter all controls sharing that primitive.
- **Study notes:** Good abstraction boundary: `_colors.scss` chooses values, `_drawing.scss` defines paint logic, `_common.scss` maps logic to widgets/states.

