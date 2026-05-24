# Research: sources/base-system/coreutils/tests/pr/bounded-memory.sh

Source group: `group-001210-ebf4f325bb12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/tests/pr/0F`
- **Purpose/config:** Golden `pr` output for **FF at start-of-file** behavior, including empty leading pages and 3-column pagination/truncation cases.
- **Deps/integration/risks/study:** Compared by `tests/pr` harness against live `pr` output; highly sensitive to form-feed placement, page numbering, and trailing spaces.

### FILE: `sources/base-system/coreutils/tests/pr/0FF`
- **Purpose/config:** Variant of `0F` with one additional leading FF page shift (starts visible content later).
- **Deps/integration/risks/study:** Validates page-offset correctness when multiple leading FFs exist; risk is off-by-one page accounting.

### FILE: `sources/base-system/coreutils/tests/pr/0FFnt`
- **Purpose/config:** Raw FF fixture (`\f\f`) with explicit newline-separated text blocks (the `nt` form).
- **Deps/integration/risks/study:** Input-side control-char fixture for generating expected paged output files; study with `cat -v` to see literal FF/newline structure.

### FILE: `sources/base-system/coreutils/tests/pr/0FFt`
- **Purpose/config:** Similar to `0FFnt` but with tighter FF/text adjacency (no extra newline before first text after FF pair).
- **Deps/integration/risks/study:** Probes parser edge cases around FF immediately preceding content; whitespace-normalization bugs can break this.

### FILE: `sources/base-system/coreutils/tests/pr/0FnFnt`
- **Purpose/config:** FF + newline + FF + newline start-of-file sequence, then common body.
- **Deps/integration/risks/study:** Ensures `pr` handles mixed empty pages and blank lines consistently; risk is conflating blank line vs page break.

### FILE: `sources/base-system/coreutils/tests/pr/0FnFt`
- **Purpose/config:** Like `0FnFnt`, but with FF/text adjacency differences (`t` variant).
- **Deps/integration/risks/study:** Verifies lexing around FF boundaries; regression risk in state machine transitions.

### FILE: `sources/base-system/coreutils/tests/pr/0Fnt`
- **Purpose/config:** Single leading FF then newline before content.
- **Deps/integration/risks/study:** Baseline for one empty leading page semantics; useful control against multi-FF files.

### FILE: `sources/base-system/coreutils/tests/pr/0Ft`
- **Purpose/config:** Single leading FF directly before content (`t` adjacency case).
- **Deps/integration/risks/study:** Catches differences between `\f\ntext` and `\ftext` handling.

### FILE: `sources/base-system/coreutils/tests/pr/2-S_f-t_notab`
- **Purpose/config:** 2-column output with separator style (`-S`), form-feed mode, no TAB expansion baseline.
- **Deps/integration/risks/study:** Checks inter-column separator insertion and wrapping; risk is separator width miscalc.

### FILE: `sources/base-system/coreutils/tests/pr/2-Sf-t_notab`
- **Purpose/config:** Similar 2-column test but with fused formatting variant (`Sf`) affecting separator/spacing.
- **Deps/integration/risks/study:** Validates subtle spacing policy changes; easy to regress by trimming spaces.

### FILE: `sources/base-system/coreutils/tests/pr/2f-t_notab`
- **Purpose/config:** 2-column with plain spacing instead of custom separator.
- **Deps/integration/risks/study:** Reference for default gutter behavior; comparison target for `-S` variants.

### FILE: `sources/base-system/coreutils/tests/pr/2s_f-t_notab`
- **Purpose/config:** 2-column long-token stress with separator (`s_f`) and no tabs.
- **Deps/integration/risks/study:** Exercises overflow/truncation rules on long unbroken fields.

### FILE: `sources/base-system/coreutils/tests/pr/2s_w60f-t_nota`
- **Purpose/config:** Same family with width constraint (`w60`), reducing printable columns.
- **Deps/integration/risks/study:** Validates width budget distribution; risk is wrong split when width is tight.

### FILE: `sources/base-system/coreutils/tests/pr/2sf-t_notab`
- **Purpose/config:** Uses literal TAB-separated columns in input (`sf`), no tab expansion expected in output scenario.
- **Deps/integration/risks/study:** Ensures tab handling does not mutate token boundaries unexpectedly.

### FILE: `sources/base-system/coreutils/tests/pr/2sw60f-t_notab`
- **Purpose/config:** Long-token + width=60 case without explicit separator, showing hard truncation joins.
- **Deps/integration/risks/study:** Sensitive to wrap/truncation precedence; catches changes in clipping algorithm.

### FILE: `sources/base-system/coreutils/tests/pr/2w60f-t_notab`
- **Purpose/config:** Simpler width=60 two-column reference.
- **Deps/integration/risks/study:** Control fixture for width-only impact.

### FILE: `sources/base-system/coreutils/tests/pr/3-0F`
- **Purpose/config:** `+3` page-start subset of `0F` expected output.
- **Deps/integration/risks/study:** Verifies page selection/start offset logic; off-by-one errors are primary risk.

### FILE: `sources/base-system/coreutils/tests/pr/3-5l24f-t`
- **Purpose/config:** Start-at-3 with `-l24 -f`, includes EOF marker block.
- **Deps/integration/risks/study:** Checks interaction of custom page length, FF mode, and end-of-file handling.

### FILE: `sources/base-system/coreutils/tests/pr/3-FF`
- **Purpose/config:** `+3` selection on FF-in-text dataset, preserving FF-created empty pages.
- **Deps/integration/risks/study:** Confirms that page filtering respects FF-induced page structure.

### FILE: `sources/base-system/coreutils/tests/pr/3a2l17-FF`
- **Purpose/config:** 3-column across (`a`) two-column split style, `l17`, FF dataset.
- **Deps/integration/risks/study:** Validates across-fill ordering and truncation at narrow line length.

### FILE: `sources/base-system/coreutils/tests/pr/3a3f-0F`
- **Purpose/config:** 3-column across with FF mode on `0F` source.
- **Deps/integration/risks/study:** Combines across layout with leading FF pages; layout-state transitions are fragile.

### FILE: `sources/base-system/coreutils/tests/pr/3a3l15-t`
- **Purpose/config:** Across layout, `-l15`, non-FF input test output.
- **Deps/integration/risks/study:** Baseline for across pagination density at small page length.

### FILE: `sources/base-system/coreutils/tests/pr/3a3l15f-t`
- **Purpose/config:** Same as above but explicit FF delimiters between pages (`-f` path).
- **Deps/integration/risks/study:** Ensures page separators are emitted exactly where expected.

### FILE: `sources/base-system/coreutils/tests/pr/3b2l17-FF`
- **Purpose/config:** 3-column down (`b`) narrow-line FF case.
- **Deps/integration/risks/study:** Contrasts with `a` variant to verify fill-order semantics.

### FILE: `sources/base-system/coreutils/tests/pr/3b3f-0F`
- **Purpose/config:** 3-column down + FF mode on `0F`.
- **Deps/integration/risks/study:** Stress for combined fill-order and FF pagination.

### FILE: `sources/base-system/coreutils/tests/pr/3b3f-0FF`
- **Purpose/config:** Same family with double-leading-FF source.
- **Deps/integration/risks/study:** Ensures empty leading pages are preserved under 3-column down fill.

### FILE: `sources/base-system/coreutils/tests/pr/3b3f-FF`
- **Purpose/config:** 3-column down + FF-in-text dataset.
- **Deps/integration/risks/study:** Captures FF page breaks interleaved with columnized flow.

### FILE: `sources/base-system/coreutils/tests/pr/3b3l15-t`
- **Purpose/config:** 3-column down, `-l15` baseline.
- **Deps/integration/risks/study:** Reference for down-fill ordering at constrained page length.

### FILE: `sources/base-system/coreutils/tests/pr/3b3l15f-t`
- **Purpose/config:** `3b3l15-t` with explicit FF-separated pages.
- **Deps/integration/risks/study:** Ensures `-f` page splitting is stable in down-fill mode.

### FILE: `sources/base-system/coreutils/tests/pr/3f-0F`
- **Purpose/config:** `+3` with `-f` on start-of-file FF source.
- **Deps/integration/risks/study:** Verifies start page selection with forced FF separators.

### FILE: `sources/base-system/coreutils/tests/pr/3f-FF`
- **Purpose/config:** `+3 -f` on FF-in-text source.
- **Deps/integration/risks/study:** Cross-checks FF interpretation when both input and output paging use FF.

### FILE: `sources/base-system/coreutils/tests/pr/3l24-t`
- **Purpose/config:** `+3`, `-l24` baseline expected output.
- **Deps/integration/risks/study:** Core pagination control fixture.

### FILE: `sources/base-system/coreutils/tests/pr/3l24f-t`
- **Purpose/config:** `3l24-t` with explicit FF separators.
- **Deps/integration/risks/study:** Confirms consistent content plus FF delimiter behavior.

### FILE: `sources/base-system/coreutils/tests/pr/3ml24-FF`
- **Purpose/config:** Multi-file (`m`) 2-up side-by-side comparison of same FF dataset.
- **Deps/integration/risks/study:** Validates merge/multi-input alignment and duplicated stream formatting.

### FILE: `sources/base-system/coreutils/tests/pr/3ml24-t`
- **Purpose/config:** Multi-file merge for non-FF test input.
- **Deps/integration/risks/study:** Baseline for parallel file columns with identical datasets.

### FILE: `sources/base-system/coreutils/tests/pr/3ml24-t-FF`
- **Purpose/config:** Mixed multi-file: non-FF stream paired with FF stream.
- **Deps/integration/risks/study:** Tests heterogenous file synchronization across page boundaries.

### FILE: `sources/base-system/coreutils/tests/pr/3ml24f-t`
- **Purpose/config:** Multi-file + `-f` variant of l24 test.
- **Deps/integration/risks/study:** Ensures merge output remains aligned when explicit FFs are emitted.

### FILE: `sources/base-system/coreutils/tests/pr/4-7l24-FF`
- **Purpose/config:** Start-at-page 4 view over `7l24` slice in FF dataset.
- **Deps/integration/risks/study:** Page-windowing regression guard.

### FILE: `sources/base-system/coreutils/tests/pr/4l24-FF`
- **Purpose/config:** `+4` page start on l24 FF fixture.
- **Deps/integration/risks/study:** Similar page offset validation with more pages included.

### FILE: `sources/base-system/coreutils/tests/pr/FF`
- **Purpose/config:** Canonical expected output for **FFs in text** scenario.
- **Deps/integration/risks/study:** Anchor fixture used by many derived variants; changes here ripple widely.

### FILE: `sources/base-system/coreutils/tests/pr/FFn`
- **Purpose/config:** Raw input fixture with literal form feeds/newlines matching `FF` scenario.
- **Deps/integration/risks/study:** Source generator for FF-based expected outputs; inspect with control-char-aware tools.

### FILE: `sources/base-system/coreutils/tests/pr/FFtn`
- **Purpose/config:** FF input variant with tighter FF/text adjacency at page transitions.
- **Deps/integration/risks/study:** Distinguishes parser behavior around FF placement details.

### FILE: `sources/base-system/coreutils/tests/pr/FnFn`
- **Purpose/config:** Input fixture with repeated `FF newline FF newline` patterns between blocks.
- **Deps/integration/risks/study:** Stress for repeated empty-page generation.

### FILE: `sources/base-system/coreutils/tests/pr/Ja3l24f-lm`
- **Purpose/config:** `J`-style joined/annotated multi-column format (`<<< >>>`) with across mode.
- **Deps/integration/risks/study:** Tests custom join formatting and clipping; risk in delimiter placement/truncation.

### FILE: `sources/base-system/coreutils/tests/pr/Jb3l24f-lm`
- **Purpose/config:** `J` format for down-fill (`b`) variant.
- **Deps/integration/risks/study:** Confirms ordering differences under identical join delimiters.

### FILE: `sources/base-system/coreutils/tests/pr/Jml24f-lm-lo`
- **Purpose/config:** Joined multi-file output combining `lm` and `lo` styled streams.
- **Deps/integration/risks/study:** Validates simultaneous formatting pipelines in merged output.

### FILE: `sources/base-system/coreutils/tests/pr/W-72l24f-ll`
- **Purpose/config:** Width-limited (`W72`) left-margin/label style (`ll`) output.
- **Deps/integration/risks/study:** Ensures hard width clipping with marker preservation.

### FILE: `sources/base-system/coreutils/tests/pr/W20l24f-ll`
- **Purpose/config:** Very narrow width (`20`) variant of `ll` formatting.
- **Deps/integration/risks/study:** Extreme truncation stress; easy to break with Unicode/width assumptions.

### FILE: `sources/base-system/coreutils/tests/pr/W26l24f-ll`
- **Purpose/config:** Width 26 clipping reference.
- **Deps/integration/risks/study:** Midpoint regression fixture for width interpolation behavior.

### FILE: `sources/base-system/coreutils/tests/pr/W27l24f-ll`
- **Purpose/config:** Width 27 clipping reference.
- **Deps/integration/risks/study:** Adjacent-width differential check (26 vs 27 vs 28).

### FILE: `sources/base-system/coreutils/tests/pr/W28l24f-ll`
- **Purpose/config:** Width 28 clipping reference.
- **Deps/integration/risks/study:** Detects one-column boundary shifts from minimal width changes.

### FILE: `sources/base-system/coreutils/tests/pr/W35Ja3l24f-lm`
- **Purpose/config:** Width 35 + `J` across-format fixture.
- **Deps/integration/risks/study:** Combines width clipping with joined delimiters and column fill.

### FILE: `sources/base-system/coreutils/tests/pr/W35Jb3l24f-lm`
- **Purpose/config:** Width 35 + `J` down-fill fixture.
- **Deps/integration/risks/study:** Order and clipping interplay check.

### FILE: `sources/base-system/coreutils/tests/pr/W35Jml24f-lmlo`
- **Purpose/config:** Width 35 + joined multi-file mixed-format fixture.
- **Deps/integration/risks/study:** High-complexity merge of width rules and join styles.

### FILE: `sources/base-system/coreutils/tests/pr/W35a3l24f-lm`
- **Purpose/config:** Width 35 + across layout without `J` delimiters.
- **Deps/integration/risks/study:** Compares plain truncated across output against joined equivalents.

### FILE: `sources/base-system/coreutils/tests/pr/W35b3l24f-lm`
- **Purpose/config:** Width 35 + down layout plain style.
- **Deps/integration/risks/study:** Down-fill clipping reference at same width.

### FILE: `sources/base-system/coreutils/tests/pr/W35ml24f-lm-lo`
- **Purpose/config:** Width 35 multi-file plain+`lo` mixed output.
- **Deps/integration/risks/study:** Merge alignment under tight width and asymmetric content.

### FILE: `sources/base-system/coreutils/tests/pr/W72Jl24f-ll`
- **Purpose/config:** Width 72 + `J` label style.
- **Deps/integration/risks/study:** Wide clipping case to contrast with W20/26/27/28 variants.

### FILE: `sources/base-system/coreutils/tests/pr/a2l15-FF`
- **Purpose/config:** `-a` style, 2 columns, line length 15, FF dataset.
- **Deps/integration/risks/study:** Short-line across formatting with many page breaks.

### FILE: `sources/base-system/coreutils/tests/pr/a2l17-FF`
- **Purpose/config:** Same family with `l17`.
- **Deps/integration/risks/study:** Boundary comparison for narrow widths.

### FILE: `sources/base-system/coreutils/tests/pr/a3-0F`
- **Purpose/config:** Across 3-column output from `0F` source.
- **Deps/integration/risks/study:** Leading FF page handling plus 3-way split.

### FILE: `sources/base-system/coreutils/tests/pr/a3f-0F`
- **Purpose/config:** `a3-0F` with explicit FF separators.
- **Deps/integration/risks/study:** Page separator correctness in across mode.

### FILE: `sources/base-system/coreutils/tests/pr/a3f-0FF`
- **Purpose/config:** Same but with double-leading-FF source.
- **Deps/integration/risks/study:** Empty-page accounting under across+FF.

### FILE: `sources/base-system/coreutils/tests/pr/a3f-FF`
- **Purpose/config:** Across 3-column, FF-in-text source, explicit FF output.
- **Deps/integration/risks/study:** Ensures input FF and output FF semantics compose cleanly.

### FILE: `sources/base-system/coreutils/tests/pr/a3l15-t`
- **Purpose/config:** Across 3-column, line length 15 baseline from test-input text.
- **Deps/integration/risks/study:** Core small-page across fixture.

### FILE: `sources/base-system/coreutils/tests/pr/a3l15f-t`
- **Purpose/config:** `a3l15-t` with explicit FF delimiters.
- **Deps/integration/risks/study:** Separator insertion parity with non-`f` version.

### FILE: `sources/base-system/coreutils/tests/pr/a3l24f-lm`
- **Purpose/config:** Across 3-column, l24, `lm` marker style with FF output.
- **Deps/integration/risks/study:** Formatting-marker + page-break integration test.

### FILE: `sources/base-system/coreutils/tests/pr/b2l15-FF`
- **Purpose/config:** Down-fill (`b`) 2-column `l15`, FF source.
- **Deps/integration/risks/study:** Pair to `a2l15-FF` for fill-order regression detection.

### FILE: `sources/base-system/coreutils/tests/pr/b2l17-FF`
- **Purpose/config:** Down-fill 2-column `l17`.
- **Deps/integration/risks/study:** Width boundary in down-fill mode.

### FILE: `sources/base-system/coreutils/tests/pr/b3-0F`
- **Purpose/config:** Down-fill 3-column from start-of-file FF source.
- **Deps/integration/risks/study:** Tests 3-way down ordering with leading empty pages.

### FILE: `sources/base-system/coreutils/tests/pr/b3f-0F`
- **Purpose/config:** `b3-0F` with explicit FF separators.
- **Deps/integration/risks/study:** Page boundary rendering in down mode.

### FILE: `sources/base-system/coreutils/tests/pr/b3f-0FF`
- **Purpose/config:** Same with extra leading FF.
- **Deps/integration/risks/study:** Off-by-one empty page risk.

### FILE: `sources/base-system/coreutils/tests/pr/b3f-FF`
- **Purpose/config:** Down-fill 3-column with FF-in-text source.
- **Deps/integration/risks/study:** Full FF + down-fill + multi-page stress.

### FILE: `sources/base-system/coreutils/tests/pr/b3l15-t`
- **Purpose/config:** Down-fill 3-column l15 baseline.
- **Deps/integration/risks/study:** Mirrors `a3l15-t` to validate `-a` vs `-b` behavior.

### FILE: `sources/base-system/coreutils/tests/pr/b3l15f-t`
- **Purpose/config:** `b3l15-t` with `-f` delimiters.
- **Deps/integration/risks/study:** Ensures FF output doesn’t alter column ordering.

### FILE: `sources/base-system/coreutils/tests/pr/b3l24f-lm`
- **Purpose/config:** Down-fill 3-column l24 with `lm` marker style.
- **Deps/integration/risks/study:** Marker truncation and alignment check.

### FILE: `sources/base-system/coreutils/tests/pr/bounded-memory.sh`
- **Purpose/config:** Runtime test script ensuring `pr` handles huge input without unbounded memory growth.
- **Important symbols:** `get_min_ulimit_v_`, `ulimit -v $(($vm+6000))`, `timeout 0.5 pr < /dev/zero`, expected `ret=124`.
- **Deps/integration/risks/study:** Depends on `tests/init.sh` helpers and `timeout`; integrated as regression for memory usage. Risk: platform-specific `ulimit` behavior and timing flakiness.

### FILE: `sources/base-system/coreutils/tests/pr/l24-FF`
- **Purpose/config:** Canonical `-l24` expected output for FF-in-text dataset.
- **Deps/integration/risks/study:** Foundational fixture for many derived `+N`, `m`, `n` variants.

### FILE: `sources/base-system/coreutils/tests/pr/l24-t`
- **Purpose/config:** Canonical non-FF test-input output with `-l24` and explanatory header lines.
- **Deps/integration/risks/study:** Base fixture for `t` family; typo preservation (e.g., “nwe”) indicates golden exactness requirement.

### FILE: `sources/base-system/coreutils/tests/pr/l24f-t`
- **Purpose/config:** `l24-t` with explicit FF page separators.
- **Deps/integration/risks/study:** Used to verify `-f` output mode without changing content stream.

### FILE: `sources/base-system/coreutils/tests/pr/loli`
- **Purpose/config:** `lo`-style line-object/annotated stream (`N:::` prefixes), flattened full output.
- **Deps/integration/risks/study:** Helper baseline for merged `lm/lo` tests.

### FILE: `sources/base-system/coreutils/tests/pr/ml20-FF-t`
- **Purpose/config:** Multi-file merge: FF dataset + test-input dataset, likely width/line-length 20 path.
- **Deps/integration/risks/study:** Complex synchronization fixture; catches page desync and EOF alignment issues.

### FILE: `sources/base-system/coreutils/tests/pr/ml24-FF`
- **Purpose/config:** Multi-file merge of two identical FF datasets.
- **Deps/integration/risks/study:** Ensures mirrored columns stay perfectly aligned.

### FILE: `sources/base-system/coreutils/tests/pr/ml24-t`
- **Purpose/config:** Multi-file merge of two test-input (`t`) datasets.
- **Deps/integration/risks/study:** Baseline for symmetric merge behavior.

### FILE: `sources/base-system/coreutils/tests/pr/ml24-t-FF`
- **Purpose/config:** Mixed merge: `t` on left and `FF` on right.
- **Deps/integration/risks/study:** Validates merge when source page structures differ.

### FILE: `sources/base-system/coreutils/tests/pr/ml24f-0F`
- **Purpose/config:** Multi-file + FF output mode using start-of-file FF data.
- **Deps/integration/risks/study:** Tests duplicated leading-empty-page handling in merged streams.

### FILE: `sources/base-system/coreutils/tests/pr/ml24f-lm-lo`
- **Purpose/config:** Multi-file FF output combining `lm` and `lo` formatted representations.
- **Deps/integration/risks/study:** High-density formatting compatibility test.

### FILE: `sources/base-system/coreutils/tests/pr/ml24f-t`
- **Purpose/config:** Multi-file `t` dataset with explicit FF separators.
- **Deps/integration/risks/study:** Confirms merge alignment remains stable under `-f`.

### FILE: `sources/base-system/coreutils/tests/pr/ml24f-t-0F`
- **Purpose/config:** Mixed multi-file (`t` + `0F`) with explicit FF separators.
- **Deps/integration/risks/study:** Strong integration case for heterogeneous stream paging.

### FILE: `sources/base-system/coreutils/tests/pr/n+2-5l24f-0FF`
- **Purpose/config:** Numbered output (`-n`) with start-page offset `+2`, limited slice.
- **Deps/integration/risks/study:** Tests line-number prefixing plus pagination offset.

### FILE: `sources/base-system/coreutils/tests/pr/n+2l24f-0FF`
- **Purpose/config:** `-n +2 -l24 -f` on `0FF` dataset including next data block.
- **Deps/integration/risks/study:** Checks number continuity across FF-induced pages.

### FILE: `sources/base-system/coreutils/tests/pr/n+2l24f-bl`
- **Purpose/config:** Numbered blank-line (`bl`) behavior with +2 offset.
- **Deps/integration/risks/study:** Critical for whether blank lines receive numbers; many intentionally empty numbered rows.

### FILE: `sources/base-system/coreutils/tests/pr/n+3-7l24-FF`
- **Purpose/config:** Numbered +3 page-start subset of FF dataset.
- **Deps/integration/risks/study:** Validates combined start-page and numbering offset.

### FILE: `sources/base-system/coreutils/tests/pr/n+3l24f-0FF`
- **Purpose/config:** Numbered +3 with FF output mode on `0FF`.
- **Deps/integration/risks/study:** Ensures line numbers and page numbering both shift correctly.

### FILE: `sources/base-system/coreutils/tests/pr/n+3l24f-bl`
- **Purpose/config:** Numbered blank-line variant of previous case.
- **Deps/integration/risks/study:** Detects regressions in skip/number blank policy across pages.

### FILE: `sources/base-system/coreutils/tests/pr/n+3ml20f-bl-FF`
- **Purpose/config:** Numbered multi-file merge, line-length ~20, blank-line mode, FF dataset.
- **Deps/integration/risks/study:** Complex matrix of numbering + merging + FF; fragile whitespace expectations.

### FILE: `sources/base-system/coreutils/tests/pr/n+3ml24f-bl-tn`
- **Purpose/config:** Numbered multi-file (`bl`) mixing base and `tn` style streams.
- **Deps/integration/risks/study:** Ensures numbering continuity despite asymmetric stream content.

### FILE: `sources/base-system/coreutils/tests/pr/n+3ml24f-tn-bl`
- **Purpose/config:** Same participants as above but column order reversed (`tn` then `bl`).
- **Deps/integration/risks/study:** Verifies that ordering affects only placement, not numbering logic.

### FILE: `sources/base-system/coreutils/tests/pr/n+4-8a2l17-FF`
- **Purpose/config:** Numbered +4 start, across 2-column l17 FF slice.
- **Deps/integration/risks/study:** Checks deep-page offsets in narrow across mode.

### FILE: `sources/base-system/coreutils/tests/pr/n+4b2l17f-0FF`
- **Purpose/config:** Numbered +4, down 2-column, `-f`, `0FF`.
- **Deps/integration/risks/study:** Tests combined offsets and down-fill at narrow widths.

### FILE: `sources/base-system/coreutils/tests/pr/n+5-8b3l17f-FF`
- **Purpose/config:** Numbered +5 start, down 3-column l17 FF slice.
- **Deps/integration/risks/study:** Regression guard for deep offsets in 3-column down mode.

### FILE: `sources/base-system/coreutils/tests/pr/n+5a3l13f-0FF`
- **Purpose/config:** Numbered +5, across 3-column, very narrow l13, `0FF`.
- **Deps/integration/risks/study:** Extreme truncation + numbering; high sensitivity to column-width rounding.

### FILE: `sources/base-system/coreutils/tests/pr/n+6a2l17-FF`
- **Purpose/config:** Numbered +6 start, across 2-column l17 FF.
- **Deps/integration/risks/study:** Tail-section offset validation.

### FILE: `sources/base-system/coreutils/tests/pr/n+6b3l13f-FF`
- **Purpose/config:** Numbered +6, down 3-column l13, `-f`.
- **Deps/integration/risks/study:** Deep offset with severe clipping and dense numbering.

### FILE: `sources/base-system/coreutils/tests/pr/n+7l24-FF`
- **Purpose/config:** Numbered +7 page start l24 FF.
- **Deps/integration/risks/study:** Tests near-end page windows with numbering.

### FILE: `sources/base-system/coreutils/tests/pr/n+8l20-FF`
- **Purpose/config:** Numbered +8 start, l20 FF, spanning late pages.
- **Deps/integration/risks/study:** Confirms late-page truncation and numbering continuity.

### FILE: `sources/base-system/coreutils/tests/pr/nJml24f-lmlmlo`
- **Purpose/config:** Numbered `J` multi-file output combining `lm + lm + lo` representations.
- **Deps/integration/risks/study:** Very high combinatorial fixture; useful for diagnosing formatter pipeline integration.

### FILE: `sources/base-system/coreutils/tests/pr/nJml24f-lmlolm`
- **Purpose/config:** Same components reordered (`lm + lo + lm`).
- **Deps/integration/risks/study:** Ensures pipeline order only changes column placement, not content semantics.

### FILE: `sources/base-system/coreutils/tests/pr/nN1+3l24f-bl`
- **Purpose/config:** Numbered with non-default starting line number (`N1` family) and +3 page offset, blank-line mode.
- **Deps/integration/risks/study:** Tests custom numbering seed + blank-line numbering behavior.

### FILE: `sources/base-system/coreutils/tests/pr/nN15l24f-bl`
- **Purpose/config:** Numbering begins at 15 (`N15`), `-n` explanatory content and blank-line tracking.
- **Deps/integration/risks/study:** Explicitly documents skipped/blank numbered lines; critical behavioral spec fixture.

### FILE: `sources/base-system/coreutils/tests/pr/nSml20-bl-FF`
- **Purpose/config:** Numbered + custom separator (`S`) multi-file l20 with blank-line mode and FF.
- **Deps/integration/risks/study:** Separator insertion plus numbering alignment across merged streams.

### FILE: `sources/base-system/coreutils/tests/pr/nSml20-t-t-FF`
- **Purpose/config:** Triple-stream merge (`t`, `t`, `FF`) with numbering and separator markers.
- **Deps/integration/risks/study:** Stress test for synchronized paging among three columns.

### FILE: `sources/base-system/coreutils/tests/pr/nSml20-t-tFFFF`
- **Purpose/config:** Four-stream merge variant (`t`,`t`,`FF`,`FF`) with compact clipping.
- **Deps/integration/risks/study:** Maximum-density fixture; catches alignment drift and separator truncation.

### FILE: `sources/base-system/coreutils/tests/pr/nSml24-bl-FF`
- **Purpose/config:** `nS` multi-file blank-line mode at l24 with FF counterpart.
- **Deps/integration/risks/study:** Wider-line analogue of l20 case for width-sensitive differences.

### FILE: `sources/base-system/coreutils/tests/pr/nSml24-t-t-FF`
- **Purpose/config:** l24 triple-stream numbered separator test (`t`,`t`,`FF`).
- **Deps/integration/risks/study:** Primary wide-format reference for n+separator+merge behavior.

### FILE: `sources/base-system/coreutils/tests/pr/nSml24-t-tFFFF`
- **Purpose/config:** l24 four-stream maximum merge with numbering/separators.
- **Deps/integration/risks/study:** Integration stress case; vulnerable to any column-width or parser tweaks.

### FILE: `sources/base-system/coreutils/tests/pr/nl24f-bl`
- **Purpose/config:** Core numbered l24 FF output with blank-line numbering.
- **Deps/integration/risks/study:** Baseline for many `n+...` derivations; blank-line policy is the key risk axis.

### FILE: `sources/base-system/coreutils/tests/pr/o3Jml24f-lm-lo`
- **Purpose/config:** `o3` style (3 output columns/blocks) joined `J` merge of `lm` and `lo`.
- **Deps/integration/risks/study:** Tests alternate output arrangement logic plus marker formatting.

### FILE: `sources/base-system/coreutils/tests/pr/o3a3Sl24f-tn`
- **Purpose/config:** `o3` + across (`a3`) + separator (`S`) with `tn` source.
- **Deps/integration/risks/study:** Dense delimiter-laden fixture for clipped multi-block presentation.

### FILE: `sources/base-system/coreutils/tests/pr/o3a3Snl24f-tn`
- **Purpose/config:** Same as above with numbering (`n`) enabled.
- **Deps/integration/risks/study:** Confirms numbering prefixes coexist with `:--:` separators and `o3` layout.

### FILE: `sources/base-system/coreutils/tests/pr/o3a3l24f-tn`
- **Purpose/config:** `o3` across layout without separator markers.
- **Deps/integration/risks/study:** Control case for `o3a3S...` fixtures.

### FILE: `sources/base-system/coreutils/tests/pr/o3b3Sl24f-tn`
- **Purpose/config:** `o3` down-fill (`b3`) with separators on `tn`.
- **Deps/integration/risks/study:** Fill-order contrast to `o3a3S...`.

### FILE: `sources/base-system/coreutils/tests/pr/o3b3Snl24f-tn`
- **Purpose/config:** Numbered version of `o3b3Sl24f-tn`.
- **Deps/integration/risks/study:** Checks number alignment under down-fill and separator mode.

### FILE: `sources/base-system/coreutils/tests/pr/o3b3l24f-tn`
- **Purpose/config:** `o3` down-fill without separator markers.
- **Deps/integration/risks/study:** Baseline for separated `o3b3S...` variants.

### FILE: `sources/base-system/coreutils/tests/pr/o3mSl24f-bl-tn`
- **Purpose/config:** `o3` merged (`m`) separator style, blank-line numbered stream paired with `tn`.
- **Deps/integration/risks/study:** Cross-format integration where one side has many blank-number entries.

### FILE: `sources/base-system/coreutils/tests/pr/o3mSnl24fbltn`
- **Purpose/config:** Numbered counterpart to `o3mSl24f-bl-tn` (explicit `n` with same blend).
- **Deps/integration/risks/study:** Validates explicit numbering tokenization in the same mixed-layout scenario.

### FILE: `sources/base-system/coreutils/tests/pr/o3ml24f-bl-tn`
- **Purpose/config:** `o3` merged plain style (no `S` markers), blank-line stream with `tn`.
- **Deps/integration/risks/study:** Control fixture for `o3mS...` separator variants; useful to isolate separator-related failures.

**Cross-cutting study note for this work item:** almost all non-`.sh` files are golden fixtures for `pr` behavior under combinations of `-a/-b`, `-m`, `-n`, `-S`, `-w`, `-l`, `-f`, and `+page`. Main risk surface is exact formatting (spaces, FF bytes, page headers, truncation boundaries). Use byte-level diff tools (`cmp`, `od -c`, `cat -vet`) when investigating failures.

