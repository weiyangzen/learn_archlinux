# Research: sources/input/librime/src/rime/gear/key_binding_processor_impl.h

Source group: `group-022710-f331913a9391`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/librime/src/rime/gear/abc_segmentor.cc`
- **Purpose:** Segments alphabetic spelling input into an `abc` segment, enforcing initial/final sequencing rules.
- **Key symbols/config:** `AbcSegmentor::Proceed`; config keys `speller/alphabet`, `speller/delimiter`, `speller/initials`, `speller/finals`, `abc_segmentor/extra_tags`.
- **Dependencies:** `Segmentation`, `Segment`, `Schema/Config`.
- **Integration role:** Early segmentor in pipeline; emits tagged segments consumed by translators/filters.
- **Risks/study notes:** Character-class checks are linear `string::find`; behavior is strict when `initials_/finals_` are configured inconsistently.

### `sources/input/librime/src/rime/gear/abc_segmentor.h`
- **Purpose:** Declares `AbcSegmentor` stateful segmentor.
- **Key symbols/config:** `alphabet_`, `delimiter_`, `initials_`, `finals_`, `extra_tags_`.
- **Dependencies:** Inherits `Segmentor`.
- **Integration role:** Configuration-backed lexical segment boundary detector.
- **Risks/study notes:** All behavior is data-driven by schema strings/lists.

### `sources/input/librime/src/rime/gear/affix_segmentor.cc`
- **Purpose:** Rewrites an already-tagged segment into `prefix` + `code` (+ optional `suffix`) subsegments.
- **Key symbols/config:** `tag_`, `prefix_`, `suffix_`, `tips_`, `closing_tips_`, `extra_tags_`; reads `<namespace>/*`.
- **Dependencies:** `boost::starts_with/ends_with`, `Segmentation`.
- **Integration role:** Supports modes like reverse lookup by reserving delimiters and marking phony wrapper segments.
- **Risks/study notes:** Mutates existing segmentation (`pop_back`, `Forward`); ordering-sensitive and can remove empty code segment when suffix consumes all payload.

### `sources/input/librime/src/rime/gear/affix_segmentor.h`
- **Purpose:** Declares `AffixSegmentor`.
- **Key symbols/config:** per-affix metadata fields and extra tags.
- **Dependencies:** `Segmentor`.
- **Integration role:** Generic affix-aware wrapper segmentor.
- **Risks/study notes:** Namespace-driven config means wrong namespace silently yields no-op behavior.

### `sources/input/librime/src/rime/gear/ascii_composer.cc`
- **Purpose:** Keyboard processor that toggles/handles `ascii_mode`, including CapsLock and modifier-tap toggles.
- **Key symbols/config:** switch-style enum mapping; `ascii_composer/switch_key`; `good_old_caps_lock`; `SwitchAsciiMode`, `ProcessCapsLock`.
- **Dependencies:** `Context`, `Engine`, `KeyEvent`, notifier connections.
- **Integration role:** Central mode gate affecting downstream processors/segmentors (`ascii_segmentor`, speller behavior).
- **Risks/study notes:** Timing-based modifier release window (500ms) is platform/input-method sensitive; CapsLock behavior differs across OSes (explicitly noted in comments).

### `sources/input/librime/src/rime/gear/ascii_composer.h`
- **Purpose:** Declares `AsciiComposer` and switch styles.
- **Key symbols/config:** `AsciiModeSwitchStyle`, `bindings_`, modifier state flags, notifier `connection_`.
- **Dependencies:** `Processor`, chrono.
- **Integration role:** Stateful per-session mode controller.
- **Risks/study notes:** Many transient booleans; correctness depends on robust key up/down sequencing.

### `sources/input/librime/src/rime/gear/ascii_segmentor.cc`
- **Purpose:** In `ascii_mode`, turns remaining input into one `raw` segment and stops further segmentation.
- **Key symbols/config:** `Proceed` checks `context()->get_option("ascii_mode")`.
- **Dependencies:** `Engine/Context`, `Segmentation`.
- **Integration role:** Fast path for direct ASCII input handling.
- **Risks/study notes:** Exclusive return `false` ends segmentation round; placement in segmentor chain matters.

### `sources/input/librime/src/rime/gear/ascii_segmentor.h`
- **Purpose:** Declares `AsciiSegmentor`.
- **Key symbols/config:** `Proceed`.
- **Dependencies:** `Segmentor`.
- **Integration role:** Minimal mode-dependent segmentor.
- **Risks/study notes:** No local config; entirely context-option driven.

### `sources/input/librime/src/rime/gear/charset_filter.cc`
- **Purpose:** Filters out candidates containing CJK extension/compatibility ideographs unless extended charset is enabled.
- **Key symbols/config:** `is_extended_cjk`, `contains_extended_cjk`, `CharsetFilterTranslation`, `FilterText`.
- **Dependencies:** `utf8::unchecked`, `Translation`, `Context`.
- **Integration role:** Post-translation sanitization gate for character set scope.
- **Risks/study notes:** Hardcoded Unicode ranges require updates as standards evolve; unchecked UTF-8 iteration assumes valid input.

### `sources/input/librime/src/rime/gear/charset_filter.h`
- **Purpose:** Declares filter and translation wrapper.
- **Key symbols/config:** `Apply`, `AppliesToSegment`, static `FilterText/FilterDictEntry`.
- **Dependencies:** `Filter`, `TagMatching`.
- **Integration role:** Can be tag-scoped via shared tag matcher.
- **Risks/study notes:** `name_space_` parameterization currently logs unsupported in basic implementation.

### `sources/input/librime/src/rime/gear/chord_composer.cc`
- **Purpose:** Implements chord typing (simultaneous-key composition), formatting, and emission as synthetic key sequence.
- **Key symbols/config:** chording alphabet, `algebra_`, `output_format_`, `prompt_format_`, `finish_chord_on_first_key_release`.
- **Dependencies:** `KeyBindingProcessor`, `Context` notifiers, key normalization map.
- **Integration role:** Alternative input modality layered before normal transliteration.
- **Risks/study notes:** QWERTY-only base-layer mapping; interplay of `raw_sequence_`, `sending_chord_`, and composition lifecycle is subtle.

### `sources/input/librime/src/rime/gear/chord_composer.h`
- **Purpose:** Declares chord state machine and composer processor.
- **Key symbols/config:** `ChordingState`, `KeySequence chording_keys_`, formatting projections.
- **Dependencies:** `Processor`, `KeyBindingProcessor`.
- **Integration role:** Exposes `CommitRawInput` action and chord editing methods.
- **Risks/study notes:** Header declares `DeleteLastSyllable()` but no implementation shown here; worth checking usage/build references.

### `sources/input/librime/src/rime/gear/contextual_translation.cc`
- **Purpose:** Reorders/evaluates phrase-like candidates with grammar context and caches top results.
- **Key symbols/config:** `kContextualSearchLimit`, `Evaluate`, `AppendToCache`.
- **Dependencies:** `Grammar::Evaluate`, `Phrase`, `PrefetchTranslation`.
- **Integration role:** Optional ranking layer used by translators with contextual suggestions.
- **Risks/study notes:** Groups by `(end,type)` boundary before sorting; mixed candidate types bypass contextual rerank.

### `sources/input/librime/src/rime/gear/contextual_translation.h`
- **Purpose:** Declares prefetch translation wrapper for contextual weighting.
- **Key symbols/config:** ctor captures `input`, `preceding_text`, `Grammar*`.
- **Dependencies:** `PrefetchTranslation`.
- **Integration role:** Lightweight adapter around existing `Translation`.
- **Risks/study notes:** Raw `Grammar*` lifetime assumed external/stable.

### `sources/input/librime/src/rime/gear/echo_translator.cc`
- **Purpose:** Provides fallback raw-input candidate (`type=raw`) with very low priority.
- **Key symbols/config:** `EchoTranslation::Compare`, `candidate->set_quality(-100)`.
- **Dependencies:** `UniqueTranslation`, `SimpleCandidate`.
- **Integration role:** Ensures non-empty candidate stream when others fail.
- **Risks/study notes:** Compare logic exhausts self when others/candidates exist, so it yields only as fallback.

### `sources/input/librime/src/rime/gear/echo_translator.h`
- **Purpose:** Declares `EchoTranslator`.
- **Key symbols/config:** `Query`.
- **Dependencies:** `Translator`.
- **Integration role:** Minimal safety-net translator.
- **Risks/study notes:** No config knobs; always constructs raw echo when input non-empty.

### `sources/input/librime/src/rime/gear/editor.cc`
- **Purpose:** Core editing processor for confirm/commit/revert/delete/cancel actions, with fluid vs express modes.
- **Key symbols/config:** action map via `KeyBindingProcessor`; `char_handler` (`direct_commit` vs `add_to_input`); `FluidEditor`/`ExpressEditor` defaults.
- **Dependencies:** `Context`, `Composition`, `Phrase`, key tables.
- **Integration role:** Main IME edit behavior layer after key recognition.
- **Risks/study notes:** Behavior differs materially by editor variant; fallback options in key processing can change shortcut semantics.

### `sources/input/librime/src/rime/gear/editor.h`
- **Purpose:** Declares `Editor` base and two presets.
- **Key symbols/config:** handler typedefs and bound actions.
- **Dependencies:** `Processor`, `KeyBindingProcessor`.
- **Integration role:** Reusable action-driven editor framework.
- **Risks/study notes:** `char_handler_` default null means non-bound printable chars pass through.

### `sources/input/librime/src/rime/gear/fallback_segmentor.cc`
- **Purpose:** Last-resort segmentor that creates/extends `raw` segments one character at a time.
- **Key symbols/config:** `GetCurrentSegmentLength`, merge with previous raw segment.
- **Dependencies:** `Segmentation`.
- **Integration role:** Guarantees progress when no other segmentor claims input.
- **Risks/study notes:** Assumes it runs last; clears and retags extended raw segment to force retranslation.

### `sources/input/librime/src/rime/gear/fallback_segmentor.h`
- **Purpose:** Declares fallback segmentor.
- **Key symbols/config:** `Proceed`.
- **Dependencies:** `Segmentor`.
- **Integration role:** Segmentation safety net.
- **Risks/study notes:** None beyond chain-order dependence.

### `sources/input/librime/src/rime/gear/filter_commons.cc`
- **Purpose:** Shared tag matching utility for filters.
- **Key symbols/config:** `TagMatching::TagMatching` loads `<namespace>/tags`; `TagsMatch`.
- **Dependencies:** `Ticket`, `Config`, `Segment`.
- **Integration role:** Standardized segment applicability checks.
- **Risks/study notes:** Empty tag list means “match all”.

### `sources/input/librime/src/rime/gear/filter_commons.h`
- **Purpose:** Declares `TagMatching`.
- **Key symbols/config:** `vector<string> tags_`.
- **Dependencies:** minimal forward declarations.
- **Integration role:** Mix-in for tag-scoped filters.
- **Risks/study notes:** No virtual destructor needed since not polymorphic by itself.

### `sources/input/librime/src/rime/gear/gears_module.cc`
- **Purpose:** Registers gear components (processors/segmentors/translators/filters/formatters) into global `Registry`.
- **Key symbols/config:** `rime_gears_initialize`, `RIME_REGISTER_MODULE(gears)`.
- **Dependencies:** all component headers plus `Registry`.
- **Integration role:** Module entry point wiring names in schema to concrete classes.
- **Risks/study notes:** Aliases (`fluency_editor`, `r10n_translator`, `cjk_minifier`) can hide actual implementation; `charset_filter` registration is conditional.

### `sources/input/librime/src/rime/gear/grammar.h`
- **Purpose:** Abstract grammar scoring interface and shared `Evaluate` helper.
- **Key symbols/config:** `Grammar::Query`, `Evaluate` with penalty `log(1e-6)`.
- **Dependencies:** `Class<Grammar, Config*>`.
- **Integration role:** Used by poet/contextual translation for context-aware ranking.
- **Risks/study notes:** Missing grammar imposes heavy fixed penalty, affecting sentence composition fallback quality.

### `sources/input/librime/src/rime/gear/history_translator.cc`
- **Purpose:** Emits recent commit-history entries as candidates when special trigger input/tag matches.
- **Key symbols/config:** `tag_`, `input_`, `size_`, `initial_quality_`.
- **Dependencies:** `Context::commit_history`, `FifoTranslation`.
- **Integration role:** Quick recall/clipboard-like translator.
- **Risks/study notes:** Skips `"thru"` records; quality default very high (`1000`) can dominate menus.

### `sources/input/librime/src/rime/gear/history_translator.h`
- **Purpose:** Declares history translator settings/state.
- **Key symbols/config:** protected fields above.
- **Dependencies:** `Translator`.
- **Integration role:** Configurable by namespace (`history` fallback for `translator` ns).
- **Risks/study notes:** Exact `input_` match requirement can surprise users if trigger misconfigured.

### `sources/input/librime/src/rime/gear/key_binder.cc`
- **Purpose:** Configurable conditional key remapping and option/schema toggling.
- **Key symbols/config:** binding list `key_binder/bindings` with `when`, `accept`, and one of `send/send_sequence/toggle/set_option/unset_option/select`.
- **Dependencies:** `Switches`, `Switcher`, `Context`, `KeySequence`.
- **Integration role:** User-level macro and switch hotkey system.
- **Risks/study notes:** Condition ordering uses `whence` sort; `redirecting_` prevents recursion but chain side effects still possible.

### `sources/input/librime/src/rime/gear/key_binder.h`
- **Purpose:** Declares `KeyBinder`.
- **Key symbols/config:** `key_bindings_`, `redirecting_`, `last_key_` (paging reinterpret state).
- **Dependencies:** `Processor`.
- **Integration role:** Hotkey intercept/dispatch processor.
- **Risks/study notes:** Internal last-key heuristic modifies period behavior in specific typing patterns.

### `sources/input/librime/src/rime/gear/key_binding_processor.h`
- **Purpose:** Templated reusable keymap/action framework for processors.
- **Key symbols/config:** `ActionDef`, `FallbackOptions`, `LoadConfig`.
- **Dependencies:** `KeyEvent`, `Context`, `Config`.
- **Integration role:** Base for editor/navigator/selector/chord actions.
- **Risks/study notes:** Typo in parameter name (`kemap_selector`) is harmless but indicates API rough edge.

### `sources/input/librime/src/rime/gear/key_binding_processor_impl.h`
- **Purpose:** Implementation of template matching, fallback behavior, and config-driven key binding.
- **Key symbols/config:** exact match then shift fallbacks (`ShiftAsControl`, `IgnoreShift`); `Accept`.
- **Dependencies:** template instantiations from users.
- **Integration role:** Shared action dispatch semantics across processors.
- **Risks/study notes:** Ctrl/Alt present disables fallback path; action returns bool to consume or pass through.

### `sources/input/librime/src/rime/gear/matcher.cc`
- **Purpose:** Segmentor that applies recognizer regex patterns to active input and injects tagged segments.
- **Key symbols/config:** `patterns_.LoadConfig`; namespace fallback `segmentor -> recognizer`.
- **Dependencies:** `RecognizerPatterns`, `Segmentation`.
- **Integration role:** Bridges recognizer patterns into segmentation stage.
- **Risks/study notes:** May `pop_back` segments to align start with match; order with other segmentors affects outcome.

### `sources/input/librime/src/rime/gear/matcher.h`
- **Purpose:** Declares `Matcher`.
- **Key symbols/config:** `RecognizerPatterns patterns_`.
- **Dependencies:** `Segmentor`, recognizer header.
- **Integration role:** Regex-driven tag segment creator.
- **Risks/study notes:** Tight compile coupling to recognizer types.

### `sources/input/librime/src/rime/gear/memory.cc`
- **Purpose:** Shared commit-memory subsystem linking commit/delete/unhandled-key events to user dictionary updates.
- **Key symbols/config:** `CommitEntry`, `StartSession/FinishSession/DiscardSession`, notifier handlers.
- **Dependencies:** `Dictionary`, `UserDictionary`, `Language`, `Context` notifiers.
- **Integration role:** Base class for translators that learn from commits.
- **Risks/study notes:** Transaction lifecycle depends on unhandled key stream; incorrect notifier order could affect undo/discard behavior.

### `sources/input/librime/src/rime/gear/memory.h`
- **Purpose:** Declares abstract memory interface and commit entry accumulator.
- **Key symbols/config:** virtual `Memorize`, overridable `ProcessSegmentOnCommit`.
- **Dependencies:** dictionary vocab types.
- **Integration role:** Reused by `ScriptTranslator` and `TableTranslator`.
- **Risks/study notes:** Stores raw pointers to `DictEntry` elements; lifetimes rely on source phrase ownership during commit processing.

### `sources/input/librime/src/rime/gear/navigator.cc`
- **Purpose:** Caret navigation processor across composition by char/syllable/home/end with orientation-specific keymaps.
- **Key symbols/config:** `spans_` cache, delimiter-aware jump helpers, `syllable_jump_position`.
- **Dependencies:** `Composition`, `Phrase::spans`, `KeyBindingProcessor`.
- **Integration role:** Editing UX for moving within uncommitted input.
- **Risks/study notes:** Delimiter boundary logic is nuanced; stale span cache avoided via input/caret checks and select-notifier reset.

### `sources/input/librime/src/rime/gear/navigator.h`
- **Purpose:** Declares `Navigator` actions and movement helpers.
- **Key symbols/config:** enums for orientation and syllable jump mode.
- **Dependencies:** `Processor`, `KeyBindingProcessor`.
- **Integration role:** Keyboard navigation abstraction layer.
- **Risks/study notes:** Private delimiter-skip helpers are central to expected movement semantics.

### `sources/input/librime/src/rime/gear/poet.cc`
- **Purpose:** Sentence composition/ranking engine over word graph using grammar-aware beam search or DP.
- **Key symbols/config:** internal `Line`, `BeamSearch`, `DynamicProgramming`; `MakeSentence`, `MakeSentences`.
- **Dependencies:** `Grammar`, `DictEntry`, `Sentence`, `WordGraph`.
- **Integration role:** Core for script/table sentence generation and multi-candidate sentence output.
- **Risks/study notes:** Beam width/cutoff heuristics trade quality vs cost; text-hash dedup in multi-sentence path may collide theoretically.

### `sources/input/librime/src/rime/gear/poet.h`
- **Purpose:** Declares sentence builder API and contextual-weight wrapper.
- **Key symbols/config:** `CompareWeight`, `LeftAssociateCompare`, `ContextualWeighted`.
- **Dependencies:** `ContextualTranslation`, translator commons.
- **Integration role:** Shared ranking utility injected into translators.
- **Risks/study notes:** Contextual weighting no-ops unless both translator option and grammar are enabled.

### `sources/input/librime/src/rime/gear/punctuator.cc`
- **Purpose:** Handles punctuation key processing, segmentation, and translation including full/half shape, alternates, pairs, and numeric separators.
- **Key symbols/config:** `PunctConfig` maps (`half_shape/full_shape/symbols`), `digit_separators`, `digit_separator_action`.
- **Dependencies:** `Context`, `CommitHistory`, `Menu`, `ShapeFormatter`, UTF-8 classification.
- **Integration role:** End-to-end punctuation subsystem: processor + segmentor + translator.
- **Risks/study notes:** Stateful odd/even pair toggling keyed by config item pointer; numeric-separator reconversion logic is context-sensitive and easy to regress.

### `sources/input/librime/src/rime/gear/punctuator.h`
- **Purpose:** Declares punctuation config and three gears (`Punctuator`, `PunctSegmentor`, `PunctTranslator`).
- **Key symbols/config:** helper methods for conversion/confirmation/pairing.
- **Dependencies:** processor/segmentor/translator interfaces.
- **Integration role:** Unified punctuation pipeline surface.
- **Risks/study notes:** `GetPunctDefinition` prefers shape map then symbols; shape sync done at runtime per event.

### `sources/input/librime/src/rime/gear/recognizer.cc`
- **Purpose:** Regex recognizer for active input; can pre-accept keystrokes that complete special patterns.
- **Key symbols/config:** `RecognizerPatterns::LoadConfig/GetMatch`, `recognizer/use_space`.
- **Dependencies:** `boost::regex`, `Context/Composition`.
- **Integration role:** Early key processor and shared pattern source for `Matcher`.
- **Risks/study notes:** Regex must match to input end; malformed patterns log errors but continue.

### `sources/input/librime/src/rime/gear/recognizer.h`
- **Purpose:** Declares recognizer structures and processor.
- **Key symbols/config:** `RecognizerMatch`, map of tag->regex.
- **Dependencies:** boost regex.
- **Integration role:** Pattern-based tagging mechanism.
- **Risks/study notes:** `found()` depends on `start<end`; empty-string matches intentionally ignored.

### `sources/input/librime/src/rime/gear/reverse_lookup_filter.cc`
- **Purpose:** Adds reverse-lookup codes to candidate comments.
- **Key symbols/config:** lazy `Initialize`; `overwrite_comment`, `append_comment`, `comment_format`.
- **Dependencies:** `ReverseLookupDictionary`, `TagMatching`, `CacheTranslation`.
- **Integration role:** Presentation-layer enhancement for phrase candidates.
- **Risks/study notes:** Mutates underlying phrase comment; potential interaction with other comment-writing filters.

### `sources/input/librime/src/rime/gear/reverse_lookup_filter.h`
- **Purpose:** Declares reverse lookup comment filter.
- **Key symbols/config:** `Process`, `Initialize`, applicability via tags.
- **Dependencies:** `Filter`, `Projection`.
- **Integration role:** Optional annotation filter.
- **Risks/study notes:** Initialization-on-first-apply means first call includes setup cost.

### `sources/input/librime/src/rime/gear/reverse_lookup_translator.cc`
- **Purpose:** Translator for reverse lookup mode with optional prefix/suffix and completion handling.
- **Key symbols/config:** `tag_`, `prefix_`, `suffix_`, `tips_`, `enable_completion`.
- **Dependencies:** `Dictionary`, `ReverseLookupDictionary`, `Syllabifier`, `TranslatorOptions`, `TableTranslation`.
- **Integration role:** Produces text candidates with reverse-code comments for code queries.
- **Risks/study notes:** Initialization is one-shot (`initialized_=true` no retry); failure in first load disables future attempts.

### `sources/input/librime/src/rime/gear/reverse_lookup_translator.h`
- **Purpose:** Declares reverse lookup translator state.
- **Key symbols/config:** dictionaries/options and affix strings.
- **Dependencies:** `Translator`, algebra headers.
- **Integration role:** Configurable special translator.
- **Risks/study notes:** Namespace fallback from `translator` to `reverse_lookup` in ctor logic.

### `sources/input/librime/src/rime/gear/schema_list_translator.cc`
- **Purpose:** Emits schema-switch candidates for switcher UI, with recency ordering and command composition.
- **Key symbols/config:** `SchemaSelection`, `SchemaAction`, `SchemaListTranslation`.
- **Dependencies:** `Switcher`, schema config, user config timestamps.
- **Integration role:** Candidate-based schema selection interface.
- **Risks/study notes:** Uses `time(NULL)` and stored timestamps; ordering can vary with invalid/future times.

### `sources/input/librime/src/rime/gear/schema_list_translator.h`
- **Purpose:** Declares schema list translator.
- **Key symbols/config:** `Query`.
- **Dependencies:** `Translator`.
- **Integration role:** Only meaningful when engine is `Switcher`.
- **Risks/study notes:** Returns null outside switcher context.

### `sources/input/librime/src/rime/gear/script_translator.cc`
- **Purpose:** Full script translator: syllabification, system/user phrase lookup, correction, sentence generation, contextual ranking, and memory learning.
- **Key symbols/config:** `ScriptSyllabifier`, `ScriptTranslation`, correction limits, sentence knobs (`max_sentences`, cutoff), memory overrides.
- **Dependencies:** `Dictionary`, `UserDictionary`, `Corrector`, `Poet`, `Syllabifier`, `Memory`, `TranslatorOptions`.
- **Integration role:** Primary transliteration engine for phonetic/script schemas.
- **Risks/study notes:** Complex candidate-source arbitration (user/system/sentence/correction) is delicate; many quality heuristics (`exp(weight)`, bonuses) can shift ranking unexpectedly.

### `sources/input/librime/src/rime/gear/script_translator.h`
- **Purpose:** Declares script translator API/options and memory hooks.
- **Key symbols/config:** config-backed fields (`max_homophones_`, `spelling_hints_`, correction/completion flags).
- **Dependencies:** multiple subsystems via inheritance.
- **Integration role:** Core translator contract for script-based IMEs.
- **Risks/study notes:** Multiple inheritance increases coupling; option interactions are nontrivial.

### `sources/input/librime/src/rime/gear/selector.cc`
- **Purpose:** Candidate selection/paging processor with orientation+layout-specific keymaps and numeric/select-key selection.
- **Key symbols/config:** actions `previous/next/page/home/end`; `select_keys`; page cycling behavior.
- **Dependencies:** `Menu`, `Context`, `KeyBindingProcessor`.
- **Integration role:** Main candidate list navigation/selection layer.
- **Risks/study notes:** In linear layout, some arrows intentionally defer to navigator; behavior depends on caret-at-end check.

### `sources/input/librime/src/rime/gear/selector.h`
- **Purpose:** Declares selector processor and modes.
- **Key symbols/config:** orientation/layout bitmask enums.
- **Dependencies:** `Processor`, templated key binding.
- **Integration role:** Candidate UI control abstraction.
- **Risks/study notes:** Bitwise enum composition (`Vertical|Linear`) is part of keymap indexing contract.

### `sources/input/librime/src/rime/gear/shape.cc`
- **Purpose:** Full-shape formatter and processor converting ASCII to full-width forms.
- **Key symbols/config:** `ShapeFormatter::Format`, `ShapeProcessor::ProcessKeyEvent`.
- **Dependencies:** `Context option full_shape`, sink output.
- **Integration role:** Formatting and direct commit path for full-width typing.
- **Risks/study notes:** Byte-level UTF-8 construction for full-width ASCII should be preserved carefully; only ASCII range converted.

### `sources/input/librime/src/rime/gear/shape.h`
- **Purpose:** Declares shape formatter/processor classes.
- **Key symbols/config:** `formatter_` member in processor.
- **Dependencies:** `Formatter`, `Processor`.
- **Integration role:** Reusable formatter plus key processor wrapper.
- **Risks/study notes:** Header guard comment typo (`RIME_FORMATTER_H_`) vs macro name could confuse readers (not functional issue).

### `sources/input/librime/src/rime/gear/simplifier.cc`
- **Purpose:** OpenCC-based conversion filter (e.g., traditional/simplified), with optional random conversion and tips/comment modes.
- **Key symbols/config:** `Opencc` helper class, `Simplifier::Convert`, `option_name_`, `excluded_types`, `opencc_config`.
- **Dependencies:** OpenCC converter/dicts, `Service` deployer paths, `TagMatching`.
- **Integration role:** Post-translation text conversion and annotation.
- **Risks/study notes:** Conversion-chain behavior is complex (partial matches, multiple forms); random mode is nondeterministic and seeds with `time(NULL)`.

### `sources/input/librime/src/rime/gear/simplifier.h`
- **Purpose:** Declares simplifier filter and component cache for OpenCC instances.
- **Key symbols/config:** `TipsLevel`, `Convert`, `PushBack`, `opencc_map_`.
- **Dependencies:** `Filter`, algebra `Projection`, tag matching.
- **Integration role:** Configurable conversion filter factory.
- **Risks/study notes:** Shared weak-cache keyed by config string assumes identical configs can reuse converter safely.

### `sources/input/librime/src/rime/gear/single_char_filter.cc`
- **Purpose:** Reorders early table/user_table candidates to prioritize single-character entries.
- **Key symbols/config:** `SingleCharFirstTranslation::Rearrange`, UTF-8 codepoint length helper.
- **Dependencies:** `PrefetchTranslation`, `Phrase`.
- **Integration role:** Candidate ranking tweak without dropping entries.
- **Risks/study notes:** Stops rearrangement once non-table-like candidate encountered; only front slice is affected.

### `sources/input/librime/src/rime/gear/single_char_filter.h`
- **Purpose:** Declares single-char prioritization filter.
- **Key symbols/config:** `Apply`.
- **Dependencies:** `Filter`.
- **Integration role:** Lightweight ranking post-filter.
- **Risks/study notes:** No tag scoping; applies wherever inserted.

### `sources/input/librime/src/rime/gear/speller.cc`
- **Purpose:** Handles spelling-key input, auto-select, auto-clear, and earlier-match splitting logic.
- **Key symbols/config:** `alphabet_/initials_/finals_/delimiters_`, `max_code_length_`, `auto_select_`, `auto_select_pattern_`, `auto_clear_`.
- **Dependencies:** `Context`, `Composition`, candidate/menu APIs, regex.
- **Integration role:** Primary character intake processor for alphabetic IMEs.
- **Risks/study notes:** Auto-select and fallback splitting mutate input/composition aggressively; interactions with `_auto_commit` and delimiters are sensitive.

### `sources/input/librime/src/rime/gear/speller.h`
- **Purpose:** Declares speller processor and auto-clear modes.
- **Key symbols/config:** helper methods for auto select/clear path.
- **Dependencies:** `Processor`, boost regex.
- **Integration role:** Encapsulates spelling-input policy.
- **Risks/study notes:** Behavior mostly config-driven; invalid patterns likely fail silently at runtime matching stage.

### `sources/input/librime/src/rime/gear/switch_translator.cc`
- **Purpose:** Builds switcher option candidates (toggles/radio groups/folded summaries) as translation output.
- **Key symbols/config:** `Switch`, `RadioGroup/RadioOption`, `FoldedOptions`, autosave via switcher/user config.
- **Dependencies:** `Switches`, `Switcher`, `Context`, config labels.
- **Integration role:** Candidate-based UI for runtime option management.
- **Risks/study notes:** Folded mode can replace full option list with summary candidate; depends on `_fold_options` context option.

### `sources/input/librime/src/rime/gear/switch_translator.h`
- **Purpose:** Declares switch translator.
- **Key symbols/config:** override `Query`.
- **Dependencies:** `Translator`.
- **Integration role:** Switcher-only translator.
- **Risks/study notes:** Null return when engine is not switcher.

### `sources/input/librime/src/rime/gear/table_translator.cc`
- **Purpose:** Table-code translator with lazy fetching, user/system merge, optional sentence composition, charset filtering, and user-memory encoding.
- **Key symbols/config:** `TableTranslation`, `LazyTableTranslation`, sentence path via `Poet`, `UnityTableEncoder`, multiple config toggles (`enable_sentence`, `enable_encoder`, etc.).
- **Dependencies:** `Dictionary`, `UserDictionary`, `CharsetFilter`, `Memory`, `TranslatorOptions`, `Poet`.
- **Integration role:** Core translator for table-based schemas and phrase learning.
- **Risks/study notes:** Many ranking heuristics and fallback branches; sentence-over-completion and homograph limits are key tuning points.

### `sources/input/librime/src/rime/gear/table_translator.h`
- **Purpose:** Declares `TableTranslator` and base `TableTranslation`.
- **Key symbols/config:** options for sentence/encoder/charset behavior.
- **Dependencies:** translator + memory + options inheritance.
- **Integration role:** Shared API for table lookup and candidate iteration.
- **Risks/study notes:** `TableTranslation::PreferUserPhrase` policy strongly influences perceived personalization.

### `sources/input/librime/src/rime/gear/translator_commons.cc`
- **Purpose:** Shared translator utilities: regex patterns loader, span math, `Sentence` extension, and `TranslatorOptions` config ingestion.
- **Key symbols/config:** `Patterns::Load`, `Spans`, `Sentence::Extend`, options (`tags`, delimiters, completion, contextual, blacklist, formatters).
- **Dependencies:** `Config`, regex, translator structs.
- **Integration role:** Foundation layer used by multiple translators and navigation components.
- **Risks/study notes:** `tags_` invariant (non-empty, default `abc`) is important; max sentences clamped to `[1,100]`.

### `sources/input/librime/src/rime/gear/translator_commons.h`
- **Purpose:** Declares shared data types (`Patterns`, `Spans`, `Phrase`, `Sentence`, `TranslatorOptions`).
- **Key symbols/config:** phrase metadata accessors, syllabifier abstraction, blacklist/pattern options.
- **Dependencies:** candidate/translation/dict and regex headers.
- **Integration role:** Common contract across translator implementations.
- **Risks/study notes:** `Phrase` mutates underlying `DictEntry` comment/preedit/weight directly; side effects are intentional.

### `sources/input/librime/src/rime/gear/uniquifier.cc`
- **Purpose:** Filter that deduplicates candidates by `text()`, combining duplicates into `UniquifiedCandidate`.
- **Key symbols/config:** `UniquifiedTranslation::Uniquify`, linear `find_text_match`.
- **Dependencies:** `CacheTranslation`, `CandidateList`.
- **Integration role:** Removes visual duplicate clutter while preserving alternatives under one umbrella candidate.
- **Risks/study notes:** Dedup key is only surface text, so semantically distinct candidates with same text are merged.

### `sources/input/librime/src/rime/gear/uniquifier.h`
- **Purpose:** Declares `Uniquifier` filter.
- **Key symbols/config:** `Apply`.
- **Dependencies:** `Filter`.
- **Integration role:** Generic post-translation dedup stage.
- **Risks/study notes:** Header guard typo (`RIME_UNIFIER_H_`) name mismatch from class spelling is cosmetic but notable.

### `sources/input/librime/src/rime/gear/unity_table_encoder.cc`
- **Purpose:** Rule-based phrase encoder for table translators, storing encoded entries in user dict with hidden prefix.
- **Key symbols/config:** `kEncodedPrefix`, `Load` via `ReverseLookupDictionary` settings, `CreateEntry`, `LookupPhrases`, prefix add/remove helpers.
- **Dependencies:** `UserDictionary`, `ReverseLookupDictionary`, dict settings.
- **Integration role:** Powers constructed phrase recall and commit-history phrase encoding in `TableTranslator`.
- **Risks/study notes:** Requires reverse dictionary with rule-based encoder enabled; prefixed keys must be stripped on memorize to avoid leaking internal markers.

