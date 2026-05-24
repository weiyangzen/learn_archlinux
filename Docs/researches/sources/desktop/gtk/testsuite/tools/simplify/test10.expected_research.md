# Research: sources/desktop/gtk/testsuite/tools/simplify/test10.expected

Source group: `group-010805-01df2432960b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/tools/simplify/test1.expected`
- **Purpose:** Golden output for simplifying a `GtkWindow` UI where default `visible=False` is removed.
- **Important symbols/config:** Canonical XML prolog added; only `<object class="GtkWindow"/>` remains.
- **Dependencies/integration:** Compared by tests against simplify-tool output for `test1.ui`.
- **Risks/study notes:** If GTK default values change, this expectation can become stale; confirms default-property stripping behavior.

### `sources/desktop/gtk/testsuite/tools/simplify/test1.ui`
- **Purpose:** Input fixture proving default property removal.
- **Important symbols/config:** `<property name="visible">False</property>` on `GtkWindow`.
- **Dependencies/integration:** Fed to simplify tool, expected to match `test1.expected`.
- **Risks/study notes:** Depends on `visible=False` being recognized as default; good baseline for default-elision logic.

### `sources/desktop/gtk/testsuite/tools/simplify/test10.expected`
- **Purpose:** Golden output for child-to-property canonicalization on `GtkWindow`.
- **Important symbols/config:** `<child>` rewritten to `<property name="child">...</property>`.
- **Dependencies/integration:** Validates simplify mapping for container-child relationship.
- **Risks/study notes:** Breaks if child-property naming conventions change in GTK metadata.

### `sources/desktop/gtk/testsuite/tools/simplify/test10.ui`
- **Purpose:** Input fixture with legacy/alternative child syntax.
- **Important symbols/config:** `GtkWindow` contains `<child><object class="GtkLabel">...`.
- **Dependencies/integration:** Expected transform target is `test10.expected`.
- **Risks/study notes:** Confirms parser handles structural child nodes and rewrites canonically.

### `sources/desktop/gtk/testsuite/tools/simplify/test11.expected`
- **Purpose:** Golden output for `GtkPaned` two-slot child mapping.
- **Important symbols/config:** Children become `start-child` and `end-child` properties.
- **Dependencies/integration:** Tests positional/default slot assignment for paned children.
- **Risks/study notes:** Ordering and slot inference are sensitive; regressions could swap semantic positions.

### `sources/desktop/gtk/testsuite/tools/simplify/test11.ui`
- **Purpose:** Input fixture with two untyped `GtkPaned` children.
- **Important symbols/config:** Two sequential `<child>` blocks (`start`, then `end` expected by position).
- **Dependencies/integration:** Simplified output must match `test11.expected`.
- **Risks/study notes:** Assumes deterministic positional mapping; good coverage for implicit slot resolution.

### `sources/desktop/gtk/testsuite/tools/simplify/test12.expected`
- **Purpose:** Golden output for explicit typed paned children.
- **Important symbols/config:** `type="end"`/`type="start"` become `end-child`/`start-child` properties.
- **Dependencies/integration:** Verifies typed child attribute translation.
- **Risks/study notes:** Property order in output is normalization-sensitive; tests enforce stable canonical form.

### `sources/desktop/gtk/testsuite/tools/simplify/test12.ui`
- **Purpose:** Input fixture with typed `GtkPaned` children.
- **Important symbols/config:** `<child type="end">` and `<child type="start">`.
- **Dependencies/integration:** Should normalize to `test12.expected`.
- **Risks/study notes:** Validates that explicit type beats positional inference.

### `sources/desktop/gtk/testsuite/tools/simplify/test13.expected`
- **Purpose:** Golden output for multi-slot `GtkCenterBox` child mapping.
- **Important symbols/config:** `type=end/center/start` mapped to `end-widget`, `center-widget`, `start-widget`.
- **Dependencies/integration:** Exercises widget-specific slot/property mapping table.
- **Risks/study notes:** High coupling to GTK child-type metadata; catches regressions in complex slot canonicalization.

### `sources/desktop/gtk/testsuite/tools/simplify/test13.ui`
- **Purpose:** Input fixture for typed center-box children.
- **Important symbols/config:** Three typed child nodes (`end`, `center`, `start`) each holding labels.
- **Dependencies/integration:** Simplifier output compared to `test13.expected`.
- **Risks/study notes:** Useful for verifying non-binary container mappings.

### `sources/desktop/gtk/testsuite/tools/simplify/test2.expected`
- **Purpose:** Golden output showing non-default property is preserved.
- **Important symbols/config:** `visible=True` normalized to numeric `1`.
- **Dependencies/integration:** Paired with `test2.ui` for value normalization + retention.
- **Risks/study notes:** Ensures simplify does not over-strip meaningful state.

### `sources/desktop/gtk/testsuite/tools/simplify/test2.ui`
- **Purpose:** Input fixture for non-default property retention.
- **Important symbols/config:** `<property name="visible">True</property>`.
- **Dependencies/integration:** Must produce `test2.expected`.
- **Risks/study notes:** Confirms boolean textual forms are canonicalized, not removed.

### `sources/desktop/gtk/testsuite/tools/simplify/test3.expected`
- **Purpose:** Golden output proving translation metadata prevents stripping.
- **Important symbols/config:** `visible` kept as `0`; `translatable="1"` retained.
- **Dependencies/integration:** Tests interaction between default-value stripping and i18n attributes.
- **Risks/study notes:** If simplifier ignores translation flags, it could drop required localization context.

### `sources/desktop/gtk/testsuite/tools/simplify/test3.ui`
- **Purpose:** Input fixture with translatable default-like property.
- **Important symbols/config:** `translatable="yes"` plus `visible=False`.
- **Dependencies/integration:** Should normalize to `test3.expected`.
- **Risks/study notes:** Covers attribute canonicalization (`yes` -> `1`) and preservation rule precedence.

### `sources/desktop/gtk/testsuite/tools/simplify/test4.expected`
- **Purpose:** Golden output preserving message metadata.
- **Important symbols/config:** `comments="foo"` and `context="bla"` remain on property; value `True` -> `1`.
- **Dependencies/integration:** Verifies non-value attributes survive simplification.
- **Risks/study notes:** Dropping context/comments would hurt translation tooling and reviewer context.

### `sources/desktop/gtk/testsuite/tools/simplify/test4.ui`
- **Purpose:** Input fixture for comments/context preservation.
- **Important symbols/config:** `visible=True` with `comments` and `context`.
- **Dependencies/integration:** Expected conversion in `test4.expected`.
- **Risks/study notes:** Ensures simplifier does not treat metadata as disposable noise.

### `sources/desktop/gtk/testsuite/tools/simplify/test5.expected`
- **Purpose:** Golden output for placeholder preservation within nested container.
- **Important symbols/config:** `GtkWindow` child rewritten to `property name="child"`; `<placeholder/>` retained.
- **Dependencies/integration:** Validates simplify behavior for UI-builder placeholders.
- **Risks/study notes:** Removing placeholders can break designer round-tripping.

### `sources/desktop/gtk/testsuite/tools/simplify/test5.ui`
- **Purpose:** Input fixture containing a placeholder node.
- **Important symbols/config:** `GtkBox` child includes `<placeholder/>`.
- **Dependencies/integration:** Simplified output compared against `test5.expected`.
- **Risks/study notes:** Confirms placeholders are structural artifacts that must survive.

### `sources/desktop/gtk/testsuite/tools/simplify/test6.expected`
- **Purpose:** Golden output showing default-width elision with retained non-default height.
- **Important symbols/config:** Only `default_height=200` remains.
- **Dependencies/integration:** Tests canonical property handling where one property is default sentinel.
- **Risks/study notes:** Depends on interpreting `default_width=-1` as default; metadata mismatch can alter behavior.

### `sources/desktop/gtk/testsuite/tools/simplify/test6.ui`
- **Purpose:** Input fixture for non-canonical/default-value handling.
- **Important symbols/config:** `default_width=-1` and `default_height=200`.
- **Dependencies/integration:** Expected reduction to `test6.expected`.
- **Risks/study notes:** Good probe for numeric default detection and selective stripping.

### `sources/desktop/gtk/testsuite/tools/simplify/test7.expected`
- **Purpose:** Golden output for layout property cleanup in `GtkGrid` child layout.
- **Important symbols/config:** `column-span=1` removed (default), `row-span=2` preserved.
- **Dependencies/integration:** Exercises simplification inside nested `<layout>` blocks.
- **Risks/study notes:** Layout defaults are easy to regress because they are not top-level object properties.

### `sources/desktop/gtk/testsuite/tools/simplify/test7.ui`
- **Purpose:** Input fixture with both default and non-default layout properties.
- **Important symbols/config:** `<layout>` has `column-span` and `row-span`.
- **Dependencies/integration:** Output compared to `test7.expected`.
- **Risks/study notes:** Ensures deep traversal logic applies same default-stripping rules in layout scopes.

### `sources/desktop/gtk/testsuite/tools/simplify/test8.expected`
- **Purpose:** Golden output for `GtkAspectFrame` child canonicalization.
- **Important symbols/config:** `<child>` mapped to `<property name="child">`.
- **Dependencies/integration:** Confirms per-widget child-property mapping support.
- **Risks/study notes:** Mapping tables must include non-window containers consistently.

### `sources/desktop/gtk/testsuite/tools/simplify/test8.ui`
- **Purpose:** Input fixture with `GtkAspectFrame` child syntax.
- **Important symbols/config:** Child label under raw `<child>` element.
- **Dependencies/integration:** Should simplify to `test8.expected`.
- **Risks/study notes:** Catches regressions in container-specific canonical rewrite paths.

### `sources/desktop/gtk/testsuite/tools/simplify/test9.expected`
- **Purpose:** Golden output for `GtkComboBox` child canonicalization.
- **Important symbols/config:** Child wrapped as `property name="child"`.
- **Dependencies/integration:** Another container mapping case to ensure tool consistency.
- **Risks/study notes:** Helpful for widgets with historically special child handling.

### `sources/desktop/gtk/testsuite/tools/simplify/test9.ui`
- **Purpose:** Input fixture for combo box child rewrite behavior.
- **Important symbols/config:** `GtkComboBox` contains one label child via `<child>`.
- **Dependencies/integration:** Must normalize to `test9.expected`.
- **Risks/study notes:** Confirms simplify pass applies across varied GTK widget classes, not just core containers.

