# Research: sources/desktop/gtk/testsuite/gtk/ui/filefilter10.expected

Source group: `group-010780-748b0913031c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gtk/ui/a11y1.expected`
- **Purpose/role:** Golden output asserting `a11y1.ui` parses successfully.
- **Important signals:** Single token `SUCCESS`; no runtime payload beyond pass/fail.
- **Risks/study notes:** Any parser normalization change for accessibility state values will flip this to failure.

### `sources/desktop/gtk/testsuite/gtk/ui/a11y1.ui`
- **Purpose:** Validates `<accessibility><state>` parsing on `GtkButton` with mixed boolean/enum-like inputs.
- **Important symbols/config:** States include `busy`, `checked=mixed`, `disabled=true`, `expanded=undefined`, `invalid=grammar`, `selected=0`.
- **Dependencies/integration/risk:** Exercises GtkBuilder accessibility-state coercion rules; risk is ambiguous truthy/falsy strings (`t`, `True`, `0`) changing semantics across parser updates.

### `sources/desktop/gtk/testsuite/gtk/ui/a11y2.expected`
- **Purpose/role:** Expected successful parse for accessibility property coverage.
- **Important signals:** `SUCCESS` indicates all listed accessibility properties are accepted.
- **Risks/study notes:** Acts as compatibility guard for accepted value formats and aliases.

### `sources/desktop/gtk/testsuite/gtk/ui/a11y2.ui`
- **Purpose:** Tests `<accessibility><property>` parsing breadth on a `GtkButton`.
- **Important symbols/config:** Properties like `autocomplete=both`, `has-popup=1`, `orientation=horizontal`, `sort=ascending`, numeric `value-*`, translatable strings.
- **Dependencies/integration/risk:** Depends on AT-SPI/GTK accessibility property mapping; risk from tightened type validation on booleans/enums/string numerics.

### `sources/desktop/gtk/testsuite/gtk/ui/a11y3.expected`
- **Purpose/role:** Golden success result for accessibility relation parsing.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Protects object-ID relation resolution behavior.

### `sources/desktop/gtk/testsuite/gtk/ui/a11y3.ui`
- **Purpose:** Verifies `<relation>` parsing (`labelled-by`, `controls`) with ID reference.
- **Important symbols/config:** `GtkButton` relations target `GtkLabel id="label"`.
- **Dependencies/integration/risk:** Depends on builder object table and relation resolver; risk from ID lookup ordering/regressions.

### `sources/desktop/gtk/testsuite/gtk/ui/binding1.expected`
- **Purpose/role:** Confirms constant expression with explicit `gchararray` type is valid.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for expression constant type parsing.

### `sources/desktop/gtk/testsuite/gtk/ui/binding1.ui`
- **Purpose:** Tests `GtkDropDown:expression` assignment via `<constant type="gchararray">`.
- **Important symbols/config:** Literal `"bla"` with string type.
- **Dependencies/integration/risk:** Depends on expression AST builder; risk if expression property type contract changes.

### `sources/desktop/gtk/testsuite/gtk/ui/binding2.expected`
- **Purpose/role:** Negative oracle for invalid integer constant coercion.
- **Important signals:** `gtk-builder-error-quark 6`, message `Could not parse integer 'bla'`.
- **Risks/study notes:** Locks in error domain/code/message shape for bad scalar parsing.

### `sources/desktop/gtk/testsuite/gtk/ui/binding2.ui`
- **Purpose:** Forces parse failure with `<constant type="gint">bla</constant>`.
- **Important symbols/config:** Mismatch: non-numeric text for `gint`.
- **Dependencies/integration/risk:** Exercises strict numeric parser path; risk if implicit coercion gets added/removed.

### `sources/desktop/gtk/testsuite/gtk/ui/binding3.expected`
- **Purpose/role:** Negative oracle for unresolved object-ID lookup in expression context.
- **Important signals:** `gtk-builder-error-quark 13`, `Object with ID bla not found`.
- **Risks/study notes:** Guards object-resolution failure mode and diagnostic.

### `sources/desktop/gtk/testsuite/gtk/ui/binding3.ui`
- **Purpose:** Uses `<constant>bla</constant>` without explicit type, expecting ID lookup semantics.
- **Important symbols/config:** `GtkDropDown:expression` constant content `bla`.
- **Dependencies/integration/risk:** Depends on default constant interpretation; risk from parser behavior changes between literal vs object-ref resolution.

### `sources/desktop/gtk/testsuite/gtk/ui/binding4.expected`
- **Purpose/role:** Negative oracle for unknown GType in expression constant.
- **Important signals:** `gtk-builder-error-quark 6`, `Invalid type 'nosuchtype'`.
- **Risks/study notes:** Prevents silent acceptance of unregistered type names.

### `sources/desktop/gtk/testsuite/gtk/ui/binding4.ui`
- **Purpose:** Triggers invalid type handling with `<constant type="nosuchtype">`.
- **Important symbols/config:** Fake type identifier.
- **Dependencies/integration/risk:** Depends on type registry lookup path; risk from changed error categorization.

### `sources/desktop/gtk/testsuite/gtk/ui/binding5.expected`
- **Purpose/role:** Confirms simple `<lookup>` expression resolves successfully.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for property lookup by object ID.

### `sources/desktop/gtk/testsuite/gtk/ui/binding5.ui`
- **Purpose:** Tests `<lookup name="label">bla</lookup>` against `GtkLabel id="bla"`.
- **Important symbols/config:** `GtkDropDown:expression`, referenced object property `label`.
- **Dependencies/integration/risk:** Depends on object map and property introspection; risk if lookup resolution order changes.

### `sources/desktop/gtk/testsuite/gtk/ui/binding6.expected`
- **Purpose/role:** Confirms typed lookup variant works.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Guards `type="GtkLabel"` hint acceptance.

### `sources/desktop/gtk/testsuite/gtk/ui/binding6.ui`
- **Purpose:** Same as binding5 but with explicit lookup type constraint.
- **Important symbols/config:** `<lookup name="label" type="GtkLabel">bla</lookup>`.
- **Dependencies/integration/risk:** Depends on GType checking during expression creation; risk from stricter subtype rules.

### `sources/desktop/gtk/testsuite/gtk/ui/binding7.expected`
- **Purpose/role:** Confirms nested constant-in-lookup form parses.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Protects alternate XML expression syntax compatibility.

### `sources/desktop/gtk/testsuite/gtk/ui/binding7.ui`
- **Purpose:** Tests `<lookup>` target supplied by nested `<constant type="GtkLabel">bla</constant>`.
- **Important symbols/config:** Mixed lookup + constant expression nodes.
- **Dependencies/integration/risk:** Exercises recursive expression parsing; risk is parser rejecting legacy nesting form.

### `sources/desktop/gtk/testsuite/gtk/ui/binding8.expected`
- **Purpose/role:** Confirms closure expression with arguments is accepted.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Acts as regression check for function-call expression node handling.

### `sources/desktop/gtk/testsuite/gtk/ui/binding8.ui`
- **Purpose:** Tests `<closure function="strcmp" type='gchararray'>` combining constants and lookup.
- **Important symbols/config:** Args: string constant `"File size:"` and `GtkLabel.max-width-chars`.
- **Dependencies/integration/risk:** Depends on closure function binding and argument type conversion; risk from function signature validation changes.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout1.expected`
- **Purpose/role:** Validates accepted `GtkCellLayout` child markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for renderer attributes + cell packing parsing.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout1.ui`
- **Purpose:** Exercises valid `<attributes>` and `<cell-packing>` blocks under `GtkIconView` child renderer.
- **Important symbols/config:** `attribute name="text">1`, packing properties `align=True`, `expand=False`.
- **Dependencies/integration/risk:** Depends on model-column index parsing and child packing property parser; risk from stricter translatable/property metadata handling.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout2.expected`
- **Purpose/role:** Negative oracle for invalid integer column index in attribute mapping.
- **Important signals:** `Could not parse integer 'blue'`.
- **Risks/study notes:** Guards type checking for attribute payload text.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout2.ui`
- **Purpose:** Intentionally invalid attribute value for renderer mapping.
- **Important symbols/config:** `<attribute name="text">blue</attribute>`.
- **Dependencies/integration/risk:** Exercises integer parse path for model column refs.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout3.expected`
- **Purpose/role:** Negative oracle for illegal XML attribute on `<attribute>` element.
- **Important signals:** `g-markup-error-quark 4`, invalid attribute `food`.
- **Risks/study notes:** Guards strict markup schema enforcement.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout3.ui`
- **Purpose:** Tests rejection of unexpected XML attribute in cell attribute tag.
- **Important symbols/config:** `food="text"` on `<attribute>`.
- **Dependencies/integration/risk:** Depends on GMarkup validation layer before GTK semantic parsing.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout4.expected`
- **Purpose/role:** Negative oracle for unsupported child tag inside `<attributes>`.
- **Important signals:** `Unsupported tag for GtkCellLayout: <warbl>`.
- **Risks/study notes:** Distinguishes semantic unsupported-tag errors from XML syntax errors.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout4.ui`
- **Purpose:** Injects invalid element in valid `GtkCellLayout` subcontext.
- **Important symbols/config:** `<warbl/>` under `<attributes>`.
- **Dependencies/integration/risk:** Exercises specialized GtkCellLayout parser.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout5.expected`
- **Purpose/role:** Negative oracle for unhandled sibling tag after valid `<attributes>`.
- **Important signals:** `Unhandled tag: <warbl>`.
- **Risks/study notes:** Tests global object-child parser state transitions.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout5.ui`
- **Purpose:** Places invalid `<warbl/>` as sibling to `<attributes>` inside `<child>`.
- **Important symbols/config:** Empty `<attributes>` then rogue tag.
- **Dependencies/integration/risk:** Captures difference between context-specific and generic unhandled-tag errors.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout6.expected`
- **Purpose/role:** Negative oracle for invalid XML attribute on `<property>` inside `<cell-packing>`.
- **Important signals:** `attribute 'food' invalid for element 'property'`.
- **Risks/study notes:** Schema strictness guard at markup level.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout6.ui`
- **Purpose:** Tests illegal attribute handling in cell-packing property tag.
- **Important symbols/config:** `<property name="name" food="food">1</property>`.
- **Dependencies/integration/risk:** Depends on generic property tag validator.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout7.expected`
- **Purpose/role:** Negative oracle for unsupported tag within `<cell-packing>`.
- **Important signals:** `Unsupported tag for GtkCellLayout: <warbl>`.
- **Risks/study notes:** Complements celllayout4 for packing branch.

### `sources/desktop/gtk/testsuite/gtk/ui/celllayout7.ui`
- **Purpose:** Invalid custom element under `cell-packing`.
- **Important symbols/config:** `<warbl/>` child of `<cell-packing>`.
- **Dependencies/integration/risk:** Exercises cell-packing parser whitelist.

### `sources/desktop/gtk/testsuite/gtk/ui/constraints.expected`
- **Purpose/role:** Golden success for complex `GtkConstraintLayout` markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** High-value regression test for constraint parser breadth.

### `sources/desktop/gtk/testsuite/gtk/ui/constraints.ui`
- **Purpose:** End-to-end validation of `<constraints>`, `<guide>`, and multiple `<constraint>` relationships.
- **Important symbols/config:** IDs `button1/2/3`, pseudo-target `super`, guide `space`, attributes (`start/end/top/bottom/center-y/baseline`), relations (`eq`, `le`), strengths (`required/strong/medium/weak`), constants/multipliers.
- **Dependencies/integration/risk:** Depends on constraint layout grammar and attribute enum mapping; risk from attribute-name alias changes (`left/right/center-x`) or solver API evolution.

### `sources/desktop/gtk/testsuite/gtk/ui/container1.expected`
- **Purpose/role:** Baseline success for basic container-child markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Minimal smoke test for `<child><object>` parsing.

### `sources/desktop/gtk/testsuite/gtk/ui/container1.ui`
- **Purpose:** Validates standard `GtkBox` child embedding.
- **Important symbols/config:** `GtkLabel id="widget1"` inside `<child>`.
- **Dependencies/integration/risk:** Exercises core object-tree builder path; low risk but broad blast radius if broken.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog1.expected`
- **Purpose/role:** Golden success for valid `GtkDialog` action-widget markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for dialog response binding behavior.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog1.ui`
- **Purpose:** Tests `child type="action"` plus `<action-widgets>` mapping.
- **Important symbols/config:** IDs `button_cancel`, `button_ok`; responses `-3` and `ok`; `default="true"` support.
- **Dependencies/integration/risk:** Depends on response enum/integer parsing and ID resolution.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog2.expected`
- **Purpose/role:** Negative oracle for missing required `response` attribute.
- **Important signals:** `element 'action-widget' requires attribute 'response'`.
- **Risks/study notes:** Ensures required-attribute schema checks fire before runtime.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog2.ui`
- **Purpose:** Deliberately omits `response` in `<action-widget>`.
- **Important symbols/config:** Action widget references `button_ok` only by text content.
- **Dependencies/integration/risk:** Tests GMarkup-required attribute enforcement for dialog-specific tag.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog3.expected`
- **Purpose/role:** Negative oracle for invalid response enum token.
- **Important signals:** `Could not parse enum: 'warbl'`.
- **Risks/study notes:** Guards response value parser strictness.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog3.ui`
- **Purpose:** Supplies unsupported textual response identifier.
- **Important symbols/config:** `<action-widget response="warbl">button_ok</action-widget>`.
- **Dependencies/integration/risk:** Depends on GtkResponseType parser alias table.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog4.expected`
- **Purpose/role:** Negative oracle for unsupported tag in `<action-widgets>`.
- **Important signals:** `Unsupported tag for GtkDialog: <warbl>`.
- **Risks/study notes:** Context-sensitive parser whitelist coverage.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog4.ui`
- **Purpose:** Injects invalid element under dialog action-widgets.
- **Important symbols/config:** `<warbl/>` replacing expected `<action-widget>`.
- **Dependencies/integration/risk:** Confirms dialog custom parser rejects unknown elements.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog5.expected`
- **Purpose/role:** Negative oracle for unhandled sibling tag at object level.
- **Important signals:** `Unhandled tag: <warbl>`.
- **Risks/study notes:** Distinguishes general object tag handling from dialog-internal parsing.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog5.ui`
- **Purpose:** Adds rogue `<warbl/>` after empty `<action-widgets>`.
- **Important symbols/config:** Invalid tag is sibling, not nested in action-widgets.
- **Dependencies/integration/risk:** Exercises parser state after known custom blocks.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog6.expected`
- **Purpose/role:** Negative oracle for unresolved action-widget target ID.
- **Important signals:** `Object with ID xyzzy not found`.
- **Risks/study notes:** Guards late-reference resolution and error reporting path.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog6.ui`
- **Purpose:** References nonexistent button in `<action-widget>`.
- **Important symbols/config:** `response="ok"` with text `xyzzy`.
- **Dependencies/integration/risk:** Depends on ID map completeness across object scope.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog7.expected`
- **Purpose/role:** Confirms dialog without `<action-widgets>` remains valid.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Defines optionality of action-widget block.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog7.ui`
- **Purpose:** Minimal action-area child declaration only.
- **Important symbols/config:** Single `child type="action"` button.
- **Dependencies/integration/risk:** Ensures parser does not require explicit response mapping.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog8.expected`
- **Purpose/role:** Negative oracle for invalid property on `GtkButton`.
- **Important signals:** `gtk-builder-error-quark 11`, `Invalid property: GtkButton.cantdefault`.
- **Risks/study notes:** Tracks object property introspection/compatibility breakages.

### `sources/desktop/gtk/testsuite/gtk/ui/dialog8.ui`
- **Purpose:** Tests property validation inside dialog child object.
- **Important symbols/config:** Invalid `<property name="cantdefault">1</property>`.
- **Dependencies/integration/risk:** Depends on class property metadata; risk from renamed/removed properties across GTK versions.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter1.expected`
- **Purpose/role:** Golden success for full `GtkFileFilter` custom markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for mime/pattern/suffix parsing coverage.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter1.ui`
- **Purpose:** Validates `<mime-types>`, `<patterns>`, `<suffixes>` sections.
- **Important symbols/config:** `text/plain`, `image/*`, `*.txt`, `*.png`, `txt`, `png`.
- **Dependencies/integration/risk:** Depends on GtkFileFilter parser branch; risk from format validation tightening.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter10.expected`
- **Purpose/role:** Negative oracle for unknown direct child of `GtkFileFilter`.
- **Important signals:** `Unhandled tag: <warbl>`.
- **Risks/study notes:** Complements nested unsupported-tag tests with top-level case.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter10.ui`
- **Purpose:** Inserts invalid top-level tag under file filter object.
- **Important symbols/config:** `<warbl/>` direct child.
- **Dependencies/integration/risk:** Tests object-level custom tag whitelist.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter2.expected`
- **Purpose/role:** Negative oracle for invalid XML attribute on `<mime-types>`.
- **Important signals:** `attribute 'food' invalid for element 'mime-types'`.
- **Risks/study notes:** GMarkup schema strictness check.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter2.ui`
- **Purpose:** Supplies unsupported attribute in mime-types container.
- **Important symbols/config:** `food="good"`.
- **Dependencies/integration/risk:** Parser should reject before semantic processing.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter3.expected`
- **Purpose/role:** Negative oracle for invalid attribute on `<patterns>`.
- **Important signals:** `attribute 'food' invalid for element 'patterns'`.
- **Risks/study notes:** Ensures consistent schema handling across sibling sections.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter3.ui`
- **Purpose:** Invalid attribute injection on patterns section.
- **Important symbols/config:** `patterns food="good"`.
- **Dependencies/integration/risk:** Same markup validator path as filefilter2.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter4.expected`
- **Purpose/role:** Negative oracle for invalid attribute on `<mime-type>`.
- **Important signals:** `attribute 'food' invalid for element 'mime-type'`.
- **Risks/study notes:** Guards leaf-element attribute schema.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter4.ui`
- **Purpose:** Invalid per-entry attribute test in mime list.
- **Important symbols/config:** `<mime-type food="good">text/plain</mime-type>`.
- **Dependencies/integration/risk:** Catches accidental attribute permissiveness at entry level.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter5.expected`
- **Purpose/role:** Negative oracle for invalid attribute on `<pattern>`.
- **Important signals:** `attribute 'food' invalid for element 'pattern'`.
- **Risks/study notes:** Parallel to filefilter4 for pattern entries.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter5.ui`
- **Purpose:** Invalid per-pattern attribute coverage.
- **Important symbols/config:** `<pattern food="good">*.txt</pattern>`.
- **Dependencies/integration/risk:** Validates strict parser contracts for pattern children.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter6.expected`
- **Purpose/role:** Negative oracle for unsupported nested element under `<mime-types>`.
- **Important signals:** `Unsupported tag for GtkFileFilter: <warbl>`.
- **Risks/study notes:** Exercises custom GtkFileFilter semantic parser.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter6.ui`
- **Purpose:** Invalid element injection in mime-types block.
- **Important symbols/config:** `<warbl/>` inside `<mime-types>`.
- **Dependencies/integration/risk:** Confirms only `<mime-type>` children accepted.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter7.expected`
- **Purpose/role:** Negative oracle for unsupported nested element under `<patterns>`.
- **Important signals:** `Unsupported tag for GtkFileFilter: <warbl>`.
- **Risks/study notes:** Sibling branch of filefilter6.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter7.ui`
- **Purpose:** Invalid element in patterns block.
- **Important symbols/config:** `<warbl/>` under `<patterns>`.
- **Dependencies/integration/risk:** Confirms only `<pattern>` is valid child.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter8.expected`
- **Purpose/role:** Negative oracle for unsupported child inside `<mime-type>` content.
- **Important signals:** `Unsupported tag for GtkFileFilter: <warbl>`.
- **Risks/study notes:** Ensures text-only leaf expectations are enforced.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter8.ui`
- **Purpose:** Invalid nested tag in mime-type leaf node.
- **Important symbols/config:** `<mime-type><warbl/></mime-type>`.
- **Dependencies/integration/risk:** Tests leaf-content parser strictness.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter9.expected`
- **Purpose/role:** Negative oracle for unsupported child inside `<pattern>` leaf.
- **Important signals:** `Unsupported tag for GtkFileFilter: <warbl>`.
- **Risks/study notes:** Mirrors filefilter8 for pattern branch.

### `sources/desktop/gtk/testsuite/gtk/ui/filefilter9.ui`
- **Purpose:** Invalid nested tag in pattern leaf.
- **Important symbols/config:** `<pattern><warbl/></pattern>`.
- **Dependencies/integration/risk:** Ensures pattern entries remain plain text.

### `sources/desktop/gtk/testsuite/gtk/ui/fontbutton.expected`
- **Purpose/role:** Golden success for font descriptor property parsing.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Guards font-desc textual parser compatibility.

### `sources/desktop/gtk/testsuite/gtk/ui/fontbutton.ui`
- **Purpose:** Tests `GtkFontDialogButton` with `font-desc`.
- **Important symbols/config:** `Cantarell Bold 11px`.
- **Dependencies/integration/risk:** Depends on Pango font description parser; risk if unit/weight grammar changes.

### `sources/desktop/gtk/testsuite/gtk/ui/image1.expected`
- **Purpose/role:** Negative oracle for unresolved object ID in object reference property.
- **Important signals:** `Object with ID xyzzy not found`.
- **Risks/study notes:** Tracks reference resolution for `GtkMenuButton:popover`.

### `sources/desktop/gtk/testsuite/gtk/ui/image1.ui`
- **Purpose:** Invalid reference binding in standard property.
- **Important symbols/config:** `GtkMenuButton` property `popover=xyzzy`.
- **Dependencies/integration/risk:** Requires ID-backed object resolution; risk from deferred reference policy changes.

### `sources/desktop/gtk/testsuite/gtk/ui/image2.expected`
- **Purpose/role:** Negative oracle for unresolved `bind-source`.
- **Important signals:** `Object with ID xyzzy not found`.
- **Risks/study notes:** Protects property-binding source lookup path diagnostics.

### `sources/desktop/gtk/testsuite/gtk/ui/image2.ui`
- **Purpose:** Tests bind-source failure on `GtkButton:visible`.
- **Important symbols/config:** `bind-source="xyzzy" bind-property="ooo"`.
- **Dependencies/integration/risk:** Depends on builder binding setup; risk from change in when binding resolution occurs.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar1.expected`
- **Purpose/role:** Golden success for `GtkInfoBar` action-widget syntax.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for infobar response linkage.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar1.ui`
- **Purpose:** Valid infobar children plus `<action-widgets>` mapping.
- **Important symbols/config:** IDs `button_cancel`, `button_ok`; responses `-3`, `ok`.
- **Dependencies/integration/risk:** Similar parsing path to dialog but class-specific branch.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar2.expected`
- **Purpose/role:** Negative oracle for invalid response enum in infobar.
- **Important signals:** `Could not parse enum: 'xyz'`.
- **Risks/study notes:** Confirms infobar response parser rejects unknown tokens.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar2.ui`
- **Purpose:** Provides bad response value in action-widget.
- **Important symbols/config:** `response="xyz"`.
- **Dependencies/integration/risk:** Depends on shared enum parsing from GtkResponseType.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar3.expected`
- **Purpose/role:** Negative oracle for unexpected attribute on `<action-widget>`.
- **Important signals:** `attribute 'food' invalid for element 'action-widget'`.
- **Risks/study notes:** XML schema strictness for infobar custom tags.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar3.ui`
- **Purpose:** Tests invalid attribute rejection.
- **Important symbols/config:** `food="egg"` on action-widget.
- **Dependencies/integration/risk:** GMarkup validation before semantic parse.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar4.expected`
- **Purpose/role:** Negative oracle for invalid element under infobar action-widgets.
- **Important signals:** `Unsupported tag for GtkInfoBar: <worbl>`.
- **Risks/study notes:** Class-specific whitelist enforcement.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar4.ui`
- **Purpose:** Inserts rogue `<worbl/>` inside `<action-widgets>`.
- **Important symbols/config:** Invalid child tag.
- **Dependencies/integration/risk:** Tests infobar custom parser branch.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar5.expected`
- **Purpose/role:** Negative oracle for unhandled sibling tag after action-widgets block.
- **Important signals:** `Unhandled tag: <worbl>`.
- **Risks/study notes:** Validates parser state handling beyond custom sub-block.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar5.ui`
- **Purpose:** Adds invalid tag at object level after empty action-widgets.
- **Important symbols/config:** `<worbl/>` sibling.
- **Dependencies/integration/risk:** Distinguishes context errors from generic tag errors.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar6.expected`
- **Purpose/role:** Negative oracle for unresolved action-widget ID in infobar.
- **Important signals:** `Object with ID xyzzy not found`.
- **Risks/study notes:** Guards late ID resolution behavior.

### `sources/desktop/gtk/testsuite/gtk/ui/infobar6.ui`
- **Purpose:** References nonexistent widget `xyzzy` in action-widgets.
- **Important symbols/config:** `response="ok">xyzzy`.
- **Dependencies/integration/risk:** Depends on builder symbol table.

### `sources/desktop/gtk/testsuite/gtk/ui/inscription.expected`
- **Purpose/role:** Golden success for `GtkInscription` attribute string parsing.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for multiline text-attribute DSL support.

### `sources/desktop/gtk/testsuite/gtk/ui/inscription.ui`
- **Purpose:** Tests `GtkInscription` `attributes` property using textual spans.
- **Important symbols/config:** Span directives for `foreground`, `weight`, `font-desc`; `text` payload.
- **Dependencies/integration/risk:** Depends on Pango attribute list parser; risk from DSL grammar changes.

### `sources/desktop/gtk/testsuite/gtk/ui/label1.expected`
- **Purpose/role:** Golden success for XML-form label attribute list.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Comprehensive compatibility gate for many Pango attribute names/values.

### `sources/desktop/gtk/testsuite/gtk/ui/label1.ui`
- **Purpose:** Validates `<attributes><attribute .../>` syntax on `GtkLabel`.
- **Important symbols/config:** Attributes include `language/style/weight/variant/stretch/underline/colors/scale` plus optional `start/end`.
- **Dependencies/integration/risk:** Depends on GTK-to-Pango attribute converters and enum parsers.

### `sources/desktop/gtk/testsuite/gtk/ui/label2.expected`
- **Purpose/role:** Negative oracle for missing required `value` on label attribute entry.
- **Important signals:** `element 'attribute' requires attribute 'value'`.
- **Risks/study notes:** Guards schema-required field enforcement.

### `sources/desktop/gtk/testsuite/gtk/ui/label2.ui`
- **Purpose:** Minimal invalid case for missing `value`.
- **Important symbols/config:** `<attribute name="style"/>`.
- **Dependencies/integration/risk:** GMarkup required-attribute path.

### `sources/desktop/gtk/testsuite/gtk/ui/label3.expected`
- **Purpose/role:** Negative oracle for unsupported attribute name.
- **Important signals:** `Could not parse enum: 'warbl'`.
- **Risks/study notes:** Indicates unknown names are routed through enum parse failure path.

### `sources/desktop/gtk/testsuite/gtk/ui/label3.ui`
- **Purpose:** Invalid label attribute name handling test.
- **Important symbols/config:** `name="warbl" value="true"`.
- **Dependencies/integration/risk:** Depends on attribute name dispatch table.

### `sources/desktop/gtk/testsuite/gtk/ui/label4.expected`
- **Purpose/role:** Negative oracle for unsupported tag under `<attributes>`.
- **Important signals:** `Unsupported tag for GtkWidget: <blarg>`.
- **Risks/study notes:** Confirms strict child-element whitelist.

### `sources/desktop/gtk/testsuite/gtk/ui/label4.ui`
- **Purpose:** Invalid tag insertion in label attributes block.
- **Important symbols/config:** `<blarg/>` inside `<attributes>`.
- **Dependencies/integration/risk:** Exercises widget attribute parser path.

### `sources/desktop/gtk/testsuite/gtk/ui/label5.expected`
- **Purpose/role:** Negative oracle for unhandled sibling tag in label object.
- **Important signals:** `Unhandled tag: <warbl>`.
- **Risks/study notes:** Covers object-level tag validation after known block.

### `sources/desktop/gtk/testsuite/gtk/ui/label5.ui`
- **Purpose:** Adds rogue `<warbl/>` after empty `<attributes>`.
- **Important symbols/config:** Invalid sibling element.
- **Dependencies/integration/risk:** Parser state transition test.

### `sources/desktop/gtk/testsuite/gtk/ui/label6.expected`
- **Purpose/role:** Golden success for text DSL form of label attributes.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Protects parser for compact `start end attr value` syntax.

### `sources/desktop/gtk/testsuite/gtk/ui/label6.ui`
- **Purpose:** Tests `property name="attributes"` multiline DSL on `GtkLabel`.
- **Important symbols/config:** Multiple ranges and attributes including quoted font/family.
- **Dependencies/integration/risk:** Depends on tokenizer/lexer for attribute DSL; risk from whitespace/quote handling changes.

### `sources/desktop/gtk/testsuite/gtk/ui/label7.expected`
- **Purpose/role:** Golden success for inline attribute DSL + tab stops parsing.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Guards comma-separated attribute syntax and tab grammar.

### `sources/desktop/gtk/testsuite/gtk/ui/label7.ui`
- **Purpose:** Validates compact one-line `attributes` plus `tabs`.
- **Important symbols/config:** `weight 666`, `family Cantarell`; tabs `left/right/center/decimal` with pixel values.
- **Dependencies/integration/risk:** Depends on parsers accepting nonstandard but valid values (e.g., numeric weight).

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar1.expected`
- **Purpose/role:** Golden success for levelbar offsets custom markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for named offset registration.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar1.ui`
- **Purpose:** Validates `<offsets><offset name value/>` syntax.
- **Important symbols/config:** Single offset `name="one" value="1"`.
- **Dependencies/integration/risk:** Depends on double parsing and offset-name handling.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar2.expected`
- **Purpose/role:** Negative oracle for missing `value` attribute.
- **Important signals:** `element 'offset' requires attribute 'value'`.
- **Risks/study notes:** Required-field validation.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar2.ui`
- **Purpose:** Invalid offset definition missing numeric value.
- **Important symbols/config:** `<offset name="one"/>`.
- **Dependencies/integration/risk:** GMarkup schema enforcement.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar3.expected`
- **Purpose/role:** Negative oracle for missing `name` attribute.
- **Important signals:** `element 'offset' requires attribute 'name'`.
- **Risks/study notes:** Complements levelbar2 with other required field.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar3.ui`
- **Purpose:** Invalid offset missing symbolic key.
- **Important symbols/config:** `<offset value="1"/>`.
- **Dependencies/integration/risk:** Required-attribute check path.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar4.expected`
- **Purpose/role:** Negative oracle for invalid numeric parse.
- **Important signals:** `Could not parse double 'xyzzy'`.
- **Risks/study notes:** Locks value coercion strictness.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar4.ui`
- **Purpose:** Invalid offset numeric payload.
- **Important symbols/config:** `value="xyzzy"`.
- **Dependencies/integration/risk:** Double parser behavior test.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar5.expected`
- **Purpose/role:** Negative oracle for unsupported child under `<offsets>`.
- **Important signals:** `Unsupported tag for GtkLevelBar: <warbl>`.
- **Risks/study notes:** Context whitelist coverage.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar5.ui`
- **Purpose:** Inserts invalid `<warbl/>` inside offsets.
- **Important symbols/config:** Non-`offset` child.
- **Dependencies/integration/risk:** GtkLevelBar custom markup parser.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar6.expected`
- **Purpose/role:** Negative oracle for unhandled sibling tag at object scope.
- **Important signals:** `Unhandled tag: <warbl>`.
- **Risks/study notes:** Differentiates object-level tag validation from offsets-subparser.

### `sources/desktop/gtk/testsuite/gtk/ui/levelbar6.ui`
- **Purpose:** Rogue sibling tag after empty offsets block.
- **Important symbols/config:** `<warbl/>` after `<offsets/>`.
- **Dependencies/integration/risk:** Parser state guard.

### `sources/desktop/gtk/testsuite/gtk/ui/paintable1.expected`
- **Purpose/role:** Golden success for direct paintable resource URI in property.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for URI-to-paintable conversion path.

### `sources/desktop/gtk/testsuite/gtk/ui/paintable1.ui`
- **Purpose:** Tests `GtkImage:paintable` set to resource URI string.
- **Important symbols/config:** `resource:///org/gtk/libgtk/icons/dialog-warning-symbolic.svg`.
- **Dependencies/integration/risk:** Depends on resource loader and paintable property converter.

### `sources/desktop/gtk/testsuite/gtk/ui/paintable2.expected`
- **Purpose/role:** Golden success for object-valued paintable property.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Confirms nested object assignment works for paintable type.

### `sources/desktop/gtk/testsuite/gtk/ui/paintable2.ui`
- **Purpose:** Assigns `GtkIconPaintable` object to `GtkImage:paintable`.
- **Important symbols/config:** Nested object property `file` with same resource URI.
- **Dependencies/integration/risk:** Depends on object construction and interface/type compatibility checks.

### `sources/desktop/gtk/testsuite/gtk/ui/picture.expected`
- **Purpose/role:** Golden success for relative file and file-URI parsing in `GtkPicture`.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Guards path resolution semantics for builder base path.

### `sources/desktop/gtk/testsuite/gtk/ui/picture.ui`
- **Purpose:** Tests two `GtkPicture:file` forms: relative path and relative `file://` URI.
- **Important symbols/config:** IDs `relative_path`, `relative_uri`; target `../../gdk/image-data/image.png`.
- **Dependencies/integration/risk:** Depends on URI parser plus builder file-base context; risk from path normalization/security hardening.

### `sources/desktop/gtk/testsuite/gtk/ui/scale1.expected`
- **Purpose/role:** Golden success for valid `GtkScale` marks markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for mark creation with translated labels.

### `sources/desktop/gtk/testsuite/gtk/ui/scale1.ui`
- **Purpose:** Tests `<marks><mark ...>` syntax including text label and unlabeled mark.
- **Important symbols/config:** `value`, `position=top`, `translatable/comments/context`.
- **Dependencies/integration/risk:** Depends on enum parsing for position and double parsing for value.

### `sources/desktop/gtk/testsuite/gtk/ui/scale2.expected`
- **Purpose/role:** Negative oracle for invalid attribute name on `<mark>`.
- **Important signals:** `attribute 'nosuchattribute' invalid for element 'mark'`.
- **Risks/study notes:** Schema enforcement for mark attributes.

### `sources/desktop/gtk/testsuite/gtk/ui/scale2.ui`
- **Purpose:** Injects unsupported attribute on mark element.
- **Important symbols/config:** `nosuchattribute=""`.
- **Dependencies/integration/risk:** GMarkup validator path.

### `sources/desktop/gtk/testsuite/gtk/ui/scale3.expected`
- **Purpose/role:** Negative oracle for invalid boolean string.
- **Important signals:** `translatable ... value 'foobar' cannot be parsed as a boolean`.
- **Risks/study notes:** Guards strict boolean lexical set.

### `sources/desktop/gtk/testsuite/gtk/ui/scale3.ui`
- **Purpose:** Invalid boolean parsing test for `translatable`.
- **Important symbols/config:** `translatable="foobar"`.
- **Dependencies/integration/risk:** Boolean parser branch.

### `sources/desktop/gtk/testsuite/gtk/ui/scale4.expected`
- **Purpose/role:** Negative oracle for invalid enum token in mark `position`.
- **Important signals:** `Could not parse enum: 'between'`.
- **Risks/study notes:** Ensures position enum remains constrained.

### `sources/desktop/gtk/testsuite/gtk/ui/scale4.ui`
- **Purpose:** Supplies unsupported position value.
- **Important symbols/config:** `position="between"`.
- **Dependencies/integration/risk:** Enum parse path for `GtkPositionType`.

### `sources/desktop/gtk/testsuite/gtk/ui/scale5.expected`
- **Purpose/role:** Negative oracle for invalid numeric mark value.
- **Important signals:** `Could not parse double 'abc'`.
- **Risks/study notes:** Value coercion strictness.

### `sources/desktop/gtk/testsuite/gtk/ui/scale5.ui`
- **Purpose:** Non-numeric `value` test in mark.
- **Important symbols/config:** `value="abc"`.
- **Dependencies/integration/risk:** Double parser path.

### `sources/desktop/gtk/testsuite/gtk/ui/scale6.expected`
- **Purpose/role:** Negative oracle for unsupported child tag under `<marks>`.
- **Important signals:** `Unsupported tag for GtkScale: <foo>`.
- **Risks/study notes:** Custom tag whitelist guard.

### `sources/desktop/gtk/testsuite/gtk/ui/scale6.ui`
- **Purpose:** Invalid nested element in marks block.
- **Important symbols/config:** `<foo/>`.
- **Dependencies/integration/risk:** GtkScale custom parser path.

### `sources/desktop/gtk/testsuite/gtk/ui/scale7.expected`
- **Purpose/role:** Negative oracle for unhandled sibling tag after marks.
- **Important signals:** `Unhandled tag: <foo>`.
- **Risks/study notes:** Object-level parser state transition check.

### `sources/desktop/gtk/testsuite/gtk/ui/scale7.ui`
- **Purpose:** Inserts rogue sibling element after empty `<marks>`.
- **Important symbols/config:** `<foo/>`.
- **Dependencies/integration/risk:** General object child-tag validation.

### `sources/desktop/gtk/testsuite/gtk/ui/test1.expected`
- **Purpose/role:** Negative oracle for unsupported top-level `<style>` tag in this context.
- **Important signals:** `Unhandled tag: <style>`.
- **Risks/study notes:** Guards strict `<interface>` child tag set.

### `sources/desktop/gtk/testsuite/gtk/ui/test1.ui`
- **Purpose:** Valid object followed by disallowed top-level style block.
- **Important symbols/config:** `<style></style>` sibling to object.
- **Dependencies/integration/risk:** Interface-level parser whitelist behavior.

### `sources/desktop/gtk/testsuite/gtk/ui/test10.expected`
- **Purpose/role:** Golden success for menu item with empty `target` attribute body.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Prevents regressions where empty target is treated as error.

### `sources/desktop/gtk/testsuite/gtk/ui/test10.ui`
- **Purpose:** Minimal menu model validity test with `<attribute name="target"></attribute>`.
- **Important symbols/config:** Item label `_Quit`, empty target payload.
- **Dependencies/integration/risk:** Depends on GMenu model parser tolerance for empty string target.

### `sources/desktop/gtk/testsuite/gtk/ui/test2.expected`
- **Purpose/role:** Negative oracle for invalid `object` attribute `get-type`.
- **Important signals:** `attribute 'get-type' invalid for element 'object'`.
- **Risks/study notes:** Enforces modern object declaration schema (`class`-based).

### `sources/desktop/gtk/testsuite/gtk/ui/test2.ui`
- **Purpose:** Uses unsupported legacy-like `get-type` field.
- **Important symbols/config:** `<object get-type="gtk_window_get_type">`.
- **Dependencies/integration/risk:** Markup validator catches unsupported attributes early.

### `sources/desktop/gtk/testsuite/gtk/ui/test3.expected`
- **Purpose/role:** Negative oracle for missing required class-name attribute in style class tag.
- **Important signals:** `element 'class' requires attribute 'name'`.
- **Risks/study notes:** Defines expected style subgrammar.

### `sources/desktop/gtk/testsuite/gtk/ui/test3.ui`
- **Purpose:** Invalid style class declaration using text node instead of `name` attribute.
- **Important symbols/config:** `<style><class>name</class></style>`.
- **Dependencies/integration/risk:** Style parser required-attribute behavior.

### `sources/desktop/gtk/testsuite/gtk/ui/test4.expected`
- **Purpose/role:** Negative oracle for invalid nested tag in scalar property content.
- **Important signals:** `Unhandled tag: <random>`.
- **Risks/study notes:** Protects property-value parsing from unexpected XML subtrees.

### `sources/desktop/gtk/testsuite/gtk/ui/test4.ui`
- **Purpose:** Supplies object content under `orientation` property where text/enum expected.
- **Important symbols/config:** `<property name="orientation"><random></random></property>`.
- **Dependencies/integration/risk:** Property parser robustness and tag filtering.

### `sources/desktop/gtk/testsuite/gtk/ui/test5.expected`
- **Purpose/role:** Golden success for property binding with combined bind flags.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Baseline for multi-flag parsing (`invert-boolean|sync-create`).

### `sources/desktop/gtk/testsuite/gtk/ui/test5.ui`
- **Purpose:** Validates inter-object property binding in builder XML.
- **Important symbols/config:** `bar.visible` bound to `foo.visible`; flags `invert-boolean|sync-create`.
- **Dependencies/integration/risk:** Depends on binding-flag parser and post-build binding hookup.

### `sources/desktop/gtk/testsuite/gtk/ui/test6.expected`
- **Purpose/role:** Negative oracle for duplicate object IDs.
- **Important signals:** `gtk-builder-error-quark 8`, duplicate `foo` with previous line reference.
- **Risks/study notes:** Guards uniqueness invariant in builder symbol table.

### `sources/desktop/gtk/testsuite/gtk/ui/test6.ui`
- **Purpose:** Defines two objects with identical `id="foo"`.
- **Important symbols/config:** Duplicate ID collision case.
- **Dependencies/integration/risk:** Object registry conflict handling.

### `sources/desktop/gtk/testsuite/gtk/ui/test7.expected`
- **Purpose/role:** Negative oracle for invalid nested `<object>` placement.
- **Important signals:** `<object> is not a valid tag here`.
- **Risks/study notes:** Ensures structural rules for object containment are enforced.

### `sources/desktop/gtk/testsuite/gtk/ui/test7.ui`
- **Purpose:** Puts `<object>` directly inside another object without `<child>`.
- **Important symbols/config:** Invalid nesting pattern.
- **Dependencies/integration/risk:** Tree-structure grammar validation.

### `sources/desktop/gtk/testsuite/gtk/ui/test8.expected`
- **Purpose/role:** Golden success for standalone menu model markup.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Regression guard for menu/submenu/section/item attribute grammar.

### `sources/desktop/gtk/testsuite/gtk/ui/test8.ui`
- **Purpose:** Rich menu definition with accelerators and actions.
- **Important symbols/config:** `menu id="menubar"`, nested `submenu/section/item`, attributes `label/action/accel`.
- **Dependencies/integration/risk:** Depends on GMenu XML parser and accelerator string handling.

### `sources/desktop/gtk/testsuite/gtk/ui/test9.expected`
- **Purpose/role:** Golden success for inline menu model embedded in a widget property.
- **Important signals:** `SUCCESS`.
- **Risks/study notes:** Ensures menu subtrees are valid both top-level and property-embedded.

### `sources/desktop/gtk/testsuite/gtk/ui/test9.ui`
- **Purpose:** Assigns a full `<menu>` model inside `GtkLabel` `extra-menu` property.
- **Important symbols/config:** Same menu structure as test8, nested under property.
- **Dependencies/integration/risk:** Depends on parser support for embedded model values and correct ownership/lifecycle wiring.

