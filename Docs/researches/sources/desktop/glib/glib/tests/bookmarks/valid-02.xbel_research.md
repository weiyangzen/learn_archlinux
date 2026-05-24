# Research: sources/desktop/glib/glib/tests/bookmarks/valid-02.xbel

Source group: `group-009892-af66f3dda39b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/tests/bookmarks/fail-01.xbel`
- **Purpose:** Empty-file negative fixture; checks rejection when no XML/XBEL content exists.
- **Important symbols/config:** None (zero-byte input).
- **Dependencies/integration role:** Used by GLib bookmarks parser tests as a hard parse-failure case.
- **Risks/study notes:** Guards against accidental “empty means empty bookmarks DB” behavior.

### `sources/desktop/glib/glib/tests/bookmarks/fail-02.xbel`
- **Purpose:** Reject wrong root element (`<fail/>`) even with valid XML prolog.
- **Important symbols/config:** XML declaration present; non-XBEL root.
- **Dependencies/integration role:** Schema/root validation path in parser.
- **Risks/study notes:** Ensures parser does not accept arbitrary XML documents.

### `sources/desktop/glib/glib/tests/bookmarks/fail-03.xbel`
- **Purpose:** Invalid bookmark item missing required `href`.
- **Important symbols/config:** Namespaced `bookmark:`/`mime:` metadata structure otherwise plausible.
- **Dependencies/integration role:** Tests semantic validation beyond XML well-formedness.
- **Risks/study notes:** Prevents creating bookmark entries with no URI key.

### `sources/desktop/glib/glib/tests/bookmarks/fail-04.xbel`
- **Purpose:** Reject unknown attribute (`fail="attr"`) on `<bookmark>`.
- **Important symbols/config:** Includes DOCTYPE + namespaces + required timestamp-like attrs.
- **Dependencies/integration role:** Attribute whitelist/strictness behavior.
- **Risks/study notes:** Detects silent acceptance of unsupported extension attrs.

### `sources/desktop/glib/glib/tests/bookmarks/fail-05.xbel`
- **Purpose:** Reject malformed XML text entity in `<desc>` (`&` unescaped).
- **Important symbols/config:** Otherwise valid-looking XBEL structure.
- **Dependencies/integration role:** XML lexer/parser error handling.
- **Risks/study notes:** Confirms parser surfaces XML syntax errors early.

### `sources/desktop/glib/glib/tests/bookmarks/fail-06.xbel`
- **Purpose:** Reject invalid element nesting (`metadata` directly under `bookmark`, missing `<info>` wrapper).
- **Important symbols/config:** Correct namespaces and attrs, wrong hierarchy.
- **Dependencies/integration role:** Structural grammar validation.
- **Risks/study notes:** Ensures strict tree shape, not just tag presence.

### `sources/desktop/glib/glib/tests/bookmarks/fail-07.xbel`
- **Purpose:** Reject `<metadata>` without required `owner`.
- **Important symbols/config:** `metadata` exists but owner URI omitted.
- **Dependencies/integration role:** Required-attribute validation for metadata blocks.
- **Risks/study notes:** Prevents ambiguous metadata ownership semantics.

### `sources/desktop/glib/glib/tests/bookmarks/fail-08.xbel`
- **Purpose:** Reject unknown namespaced child `<bookmark:fail/>` inside metadata.
- **Important symbols/config:** Proper `owner`, but unsupported namespaced element.
- **Dependencies/integration role:** Freedesktop bookmark extension element filtering.
- **Risks/study notes:** Blocks undeclared extension payload from being accepted unintentionally.

### `sources/desktop/glib/glib/tests/bookmarks/fail-09.xbel`
- **Purpose:** Reject incomplete `<bookmark:application/>` missing required attributes.
- **Important symbols/config:** Empty application element under `bookmark:applications`.
- **Dependencies/integration role:** Application-entry field validation.
- **Risks/study notes:** Avoids null/empty application records.

### `sources/desktop/glib/glib/tests/bookmarks/fail-10.xbel`
- **Purpose:** Reject application item missing `name` (has `exec/timestamp/count` only).
- **Important symbols/config:** Partially valid application fields.
- **Dependencies/integration role:** Per-application required key checks.
- **Risks/study notes:** Ensures identity field is mandatory.

### `sources/desktop/glib/glib/tests/bookmarks/fail-11.xbel`
- **Purpose:** Reject malformed XML entity in `<bookmark><title>` (`&` unescaped).
- **Important symbols/config:** Valid outer structure; invalid textual content.
- **Dependencies/integration role:** XML content parsing in nested elements.
- **Risks/study notes:** Verifies failures inside child nodes are not ignored.

### `sources/desktop/glib/glib/tests/bookmarks/fail-12.xbel`
- **Purpose:** Reject incomplete icon extension (`bookmark:icon` without required `href`).
- **Important symbols/config:** `type="image/png"` provided, URI missing.
- **Dependencies/integration role:** Optional extension validation for icon records.
- **Risks/study notes:** Prevents partially defined icon metadata.

### `sources/desktop/glib/glib/tests/bookmarks/fail-13.xbel`
- **Purpose:** Reject unknown unnamespaced element `<fail/>` inside metadata.
- **Important symbols/config:** Valid mime/app entries plus invalid extra node.
- **Dependencies/integration role:** Metadata child element whitelist enforcement.
- **Risks/study notes:** Catches permissive parsing that may hide malformed data.

### `sources/desktop/glib/glib/tests/bookmarks/fail-14.xbel`
- **Purpose:** Reject invalid child inside `<bookmark:groups>` (`<fail>` instead of `<bookmark:group>`).
- **Important symbols/config:** Tests group-list schema.
- **Dependencies/integration role:** Nested extension container validation.
- **Risks/study notes:** Ensures group list only contains canonical entries.

### `sources/desktop/glib/glib/tests/bookmarks/fail-15.xbel`
- **Purpose:** Reject unclosed/mismatched tags (`bookmark:groups`/`metadata` closure broken).
- **Important symbols/config:** XML well-formedness failure in groups block.
- **Dependencies/integration role:** Low-level XML parser robustness.
- **Risks/study notes:** Important for malformed truncation handling.

### `sources/desktop/glib/glib/tests/bookmarks/fail-16.xbel`
- **Purpose:** Reject namespace-closing mismatch (`<bookmark:group>` closed by `</group>`).
- **Important symbols/config:** Prefixed tag mismatch.
- **Dependencies/integration role:** Namespace-aware XML name matching.
- **Risks/study notes:** Prevents accidental prefix stripping bugs.

### `sources/desktop/glib/glib/tests/bookmarks/fail-17.xbel`
- **Purpose:** Reject unexpected `<invalid/>` child under `<info>`.
- **Important symbols/config:** Valid metadata sibling plus extraneous node.
- **Dependencies/integration role:** `info`-level child constraints.
- **Risks/study notes:** Stops silent acceptance of unknown info payloads.

### `sources/desktop/glib/glib/tests/bookmarks/fail-18.xbel`
- **Purpose:** Stress malformed/truncated XML token stream.
- **Important symbols/config:** Broken prolog/doctype, unterminated elements, partial attrs.
- **Dependencies/integration role:** Fuzz-style parser failure path.
- **Risks/study notes:** Exercises crash resistance on garbage input.

### `sources/desktop/glib/glib/tests/bookmarks/fail-19.xbel`
- **Purpose:** Malformed compact corpus with mixed namespaces and truncation.
- **Important symbols/config:** Partial `mime`/`bookmark` structures; cut-off closing syntax.
- **Dependencies/integration role:** Parser resilience to namespace + truncation combos.
- **Risks/study notes:** Useful for regression against past parser overreads.

### `sources/desktop/glib/glib/tests/bookmarks/fail-20.xbel`
- **Purpose:** Purely broken XML punctuation corpus.
- **Important symbols/config:** Invalid `DOCTYPE` and bracket noise.
- **Dependencies/integration role:** Lexer-level rejection.
- **Risks/study notes:** Quick smoke for “never accept random symbols.”

### `sources/desktop/glib/glib/tests/bookmarks/fail-21.xbel`
- **Purpose:** Invalid compact case with unknown attr (`e`) and truncation.
- **Important symbols/config:** Partial application tags.
- **Dependencies/integration role:** Combined semantic + syntax failure path.
- **Risks/study notes:** Ensures unknown attrs don’t mask syntax errors.

### `sources/desktop/glib/glib/tests/bookmarks/fail-22.xbel`
- **Purpose:** Similar to fail-21 but different cut point (open tag not closed).
- **Important symbols/config:** Unterminated `<bookmark:application ...>`.
- **Dependencies/integration role:** EOF-in-tag handling.
- **Risks/study notes:** Detects incomplete-buffer edge behavior.

### `sources/desktop/glib/glib/tests/bookmarks/fail-23.xbel`
- **Purpose:** Minimal malformed closing tag fragment.
- **Important symbols/config:** Input is just `</`.
- **Dependencies/integration role:** Earliest parser error state handling.
- **Risks/study notes:** Ensures graceful failure with tiny invalid buffers.

### `sources/desktop/glib/glib/tests/bookmarks/fail-24.xbel`
- **Purpose:** Compact malformed input with unknown short attr (`n`) and unclosed tags.
- **Important symbols/config:** Partial application elements.
- **Dependencies/integration role:** Same error family as 21/22, variant seed.
- **Risks/study notes:** Corpus diversity for parser branch coverage.

### `sources/desktop/glib/glib/tests/bookmarks/fail-25.xbel`
- **Purpose:** Truncated nested groups structure ending in stray `<`.
- **Important symbols/config:** `bookmark:applications` + `bookmark:groups` partially emitted.
- **Dependencies/integration role:** Nested-container truncation handling.
- **Risks/study notes:** Checks state-machine unwind on abrupt termination.

### `sources/desktop/glib/glib/tests/bookmarks/fail-26.xbel`
- **Purpose:** Invalid `DOCTYPE` token sequence variant.
- **Important symbols/config:** Broken bracket pattern only.
- **Dependencies/integration role:** Lexer/parser hard failure.
- **Risks/study notes:** Another minimal malformed grammar seed.

### `sources/desktop/glib/glib/tests/bookmarks/fail-27.xbel`
- **Purpose:** Unknown root attr (`f`) plus malformed compact stream.
- **Important symbols/config:** Root namespace + illegal attr + truncation.
- **Dependencies/integration role:** Root-attribute validation under malformed conditions.
- **Risks/study notes:** Ensures strict root parsing and robust recovery.

### `sources/desktop/glib/glib/tests/bookmarks/fail-28.xbel`
- **Purpose:** Additional `DOCTYPE` corruption variant.
- **Important symbols/config:** Repeated invalid angle-bracket groups.
- **Dependencies/integration role:** Parser fuzz corpus breadth.
- **Risks/study notes:** Prevents narrow “one malformed pattern only” testing.

### `sources/desktop/glib/glib/tests/bookmarks/fail-29.xbel`
- **Purpose:** Broken declaration + truncated close.
- **Important symbols/config:** Input `<?></`.
- **Dependencies/integration role:** Prolog/tokenization error path.
- **Risks/study notes:** Very short malformed stream robustness.

### `sources/desktop/glib/glib/tests/bookmarks/fail-30.xbel`
- **Purpose:** Highly malformed doctype bracket sequence.
- **Important symbols/config:** Mixed `<<>>` patterns.
- **Dependencies/integration role:** Syntax rejection coverage.
- **Risks/study notes:** Corpus mutation variant for parser hardening.

### `sources/desktop/glib/glib/tests/bookmarks/fail-31.xbel`
- **Purpose:** Similar malformed doctype variant with nested `<<>>`.
- **Important symbols/config:** No valid document tree.
- **Dependencies/integration role:** Grammar rejection path.
- **Risks/study notes:** Prevents fragile assumptions in tokenizer.

### `sources/desktop/glib/glib/tests/bookmarks/fail-32.xbel`
- **Purpose:** Incomplete declaration/doctype form.
- **Important symbols/config:** `<?><!DOCTYPE></`.
- **Dependencies/integration role:** Incomplete header handling.
- **Risks/study notes:** EOF and malformed declaration corner case.

### `sources/desktop/glib/glib/tests/bookmarks/fail-33.xbel`
- **Purpose:** Another noisy `DOCTYPE` corruption sample.
- **Important symbols/config:** Repetitive malformed angle groups.
- **Dependencies/integration role:** Fuzz-case variety.
- **Risks/study notes:** Supports broad failure-path regression.

### `sources/desktop/glib/glib/tests/bookmarks/fail-34.xbel`
- **Purpose:** Short malformed `DOCTYPE` + bracket mismatch input.
- **Important symbols/config:** `<!DOCTYPE<<>>></`.
- **Dependencies/integration role:** Lexer/parser defensive behavior.
- **Risks/study notes:** Tiny invalid sample for deterministic error handling.

### `sources/desktop/glib/glib/tests/bookmarks/fail-35.xbel`
- **Purpose:** Root has unknown attr (`m`), plus duplicate/unfinished `mime:mime-type`.
- **Important symbols/config:** `xmlns:mime` present; second mime tag unclosed.
- **Dependencies/integration role:** Combined structural and attribute validation.
- **Risks/study notes:** Detects parser ambiguity with duplicate typed children.

### `sources/desktop/glib/glib/tests/bookmarks/fail-36.xbel`
- **Purpose:** Namespaced context but wrong unprefixed `<application>` element.
- **Important symbols/config:** Expected `bookmark:application`, got bare `application`.
- **Dependencies/integration role:** Namespace-qualified element matching.
- **Risks/study notes:** Prevents accepting lookalike tags in wrong namespace.

### `sources/desktop/glib/glib/tests/bookmarks/fail-37.xbel`
- **Purpose:** Like fail-36 but with correct prefixed element and truncation.
- **Important symbols/config:** Unterminated `<bookmark:application ...>`.
- **Dependencies/integration role:** EOF-in-valid-prefix path.
- **Risks/study notes:** Distinguishes namespace correctness from syntax completeness.

### `sources/desktop/glib/glib/tests/bookmarks/fail-38.xbel`
- **Purpose:** Invalid split-root style (`<xbel .../><o ...>...`) plus malformed application tags.
- **Important symbols/config:** Unknown root attr `x`, orphan secondary element `o`.
- **Dependencies/integration role:** Single-root and root-schema enforcement.
- **Risks/study notes:** Blocks multi-root/fragment acceptance.

### `sources/desktop/glib/glib/tests/bookmarks/fail-39.xbel`
- **Purpose:** Non-namespaced `<mime-type/>` elements and truncated duplicate.
- **Important symbols/config:** Uses `metadata owner` but wrong mime element form.
- **Dependencies/integration role:** Legacy/plain tag compatibility limits.
- **Risks/study notes:** Clarifies parser expectations for mime tags in this mode.

### `sources/desktop/glib/glib/tests/bookmarks/fail-40.xbel`
- **Purpose:** Non-namespaced `applications/application` pair with truncation.
- **Important symbols/config:** Duplicate `<application .../>` then incomplete close.
- **Dependencies/integration role:** Application list parsing and EOF handling.
- **Risks/study notes:** Ensures robust failure on partially complete app lists.

### `sources/desktop/glib/glib/tests/bookmarks/fail-41.xbel`
- **Purpose:** Invalid bookmark datetime in `added` (`2T0+...` malformed/overflow-like).
- **Important symbols/config:** `href` + malformed timestamp attribute.
- **Dependencies/integration role:** Date-time parser validation.
- **Risks/study notes:** Prevents accepting nonsensical or overflow-prone dates.

### `sources/desktop/glib/glib/tests/bookmarks/fail-42.xbel`
- **Purpose:** Invalid numeric range for application `timestamp` (very large negative).
- **Important symbols/config:** `timestamp="-77873021800189"`.
- **Dependencies/integration role:** Integer parsing/range checks for metadata fields.
- **Risks/study notes:** Important for overflow/underflow hardening.

### `sources/desktop/glib/glib/tests/bookmarks/valid-01.xbel`
- **Purpose:** Canonical valid namespaced XBEL sample with groups and application metadata.
- **Important symbols/config:** Root version `1.0`, `bookmark:` and `mime:` namespaces, ISO8601 timestamps with hyphens, `bookmark:groups`, `bookmark:applications`.
- **Dependencies/integration role:** Positive baseline for parser acceptance and field extraction.
- **Risks/study notes:** Useful reference schema for strict freedesktop-style metadata.

### `sources/desktop/glib/glib/tests/bookmarks/valid-02.xbel`
- **Purpose:** Valid legacy/non-namespaced variant.
- **Important symbols/config:** Unprefixed `mime-type`, `applications`, `application`; compact datetime format (`20050930T...`); Unix-like `timestamp`.
- **Dependencies/integration role:** Backward-compatibility acceptance path.
- **Risks/study notes:** Demonstrates parser supports both namespaced and legacy element naming.

### `sources/desktop/glib/glib/tests/bookmarks/valid-03.xbel`
- **Purpose:** Valid namespaced sample including optional icon metadata.
- **Important symbols/config:** DOCTYPE, namespaced mime/app blocks, `bookmark:icon type+href`, application `modified` timestamp.
- **Dependencies/integration role:** Positive coverage for optional extension fields.
- **Risks/study notes:** Good model for complete metadata payloads (mime, app history, icon).

