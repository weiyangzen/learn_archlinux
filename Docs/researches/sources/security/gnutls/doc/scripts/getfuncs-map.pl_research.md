# Research: sources/security/gnutls/doc/scripts/getfuncs-map.pl

Source group: `group-026538-3ce73f92d37c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/security/gnutls/doc/scripts/Makefile.am](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/Makefile.am)
- Purpose: Automake fragment that ensures documentation helper scripts are distributed in release tarballs.
- Important symbols/configuration: `EXTRA_DIST = gdoc sort2.pl split-texi.pl getfuncs.pl getfuncs-map.pl`.
- Dependencies: Automake build system; no runtime logic.
- Integration role: Connects doc tooling scripts to packaging so downstream builds/docs have required generators.
- Risks: `mytexi2latex`, `sort1.pl`, `split.pl` are not listed here, so distribution coverage depends on other `Makefile.am` entries.
- Study notes: This file is purely packaging metadata, not execution flow.

## [sources/security/gnutls/doc/scripts/gdoc](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/gdoc)
- Purpose: Main API doc extractor/generator; parses C comment blocks + prototypes and emits `man/html/docbook/tex/texinfo/text/listfunc`.
- Important symbols/configuration: CLI flags (`-man`, `-texinfo`, `-function`, `-include`, `-bugsto`, etc.); highlight regexes (`%CONST`, `func()`, `@param`, `#struct`, `$ENV`); parser state machine (`0..3`) for comment/prototype scanning.
- Dependencies: Perl runtime + `POSIX::strftime`; input C source layout must match expected doc-comment/prototype conventions.
- Integration role: Core producer for generated API reference fragments used by later sort/split/conversion scripts.
- Risks: Regex-based prototype parsing is brittle for complex C signatures/macros/attributes; heavy global mutable state; dynamic dispatch via `eval "output_$output_mode"`; strict parameter-doc enforcement can hard-fail generation.
- Study notes: Understand `dump_section`, `dump_function`, and state transitions first; these define correctness and failure behavior.

## [sources/security/gnutls/doc/scripts/getfuncs-map.pl](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/getfuncs-map.pl)
- Purpose: Extract exported symbol names (function-like API set) from map-like input, then normalize with allow/deny overrides.
- Important symbols/configuration: `%known_false_positives` (exclude exported non-functions/constants), `%known_false_negatives` (force-include macro APIs); prints names matching `^gnutls_` or `^dane_`.
- Dependencies: Perl; expects stdin lines like `symbol;`.
- Integration role: Produces API symbol list for documentation coverage checks or index generation.
- Risks: Manual exception lists can drift; same symbol appears in both lists (`gnutls_transport_set_int`), relying on “exclude then re-add” behavior; simplistic line parser.
- Study notes: Treat this as reconciliation logic between exported ABI symbols and documentable callable API names.

## [sources/security/gnutls/doc/scripts/getfuncs.pl](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/getfuncs.pl)
- Purpose: Parse header text from stdin and output candidate API function names.
- Important symbols/configuration: Parser states (`0..6`) for comments/typedef/inline/define/function accumulation; `function_print` regex cascade; accepted prefixes `gnutls_`, `dane_`, `xssl_`.
- Dependencies: Perl; intended for C headers with conventional formatting.
- Integration role: Alternative API discovery path (header-based) likely compared/merged with map-based extraction.
- Risks: Heuristic regexes may misclassify function pointers/macros/multiline constructs; state machine skips many syntactic forms intentionally.
- Study notes: Good for fast symbol harvesting, not an authoritative parser.

## [sources/security/gnutls/doc/scripts/mytexi2latex](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/mytexi2latex)
- Purpose: Custom Texinfo-to-LaTeX converter with many GnuTLS-specific command mappings.
- Important symbols/configuration: Mode constants (`NORMAL`, `ITEMIZE`, `MULTITABLE`, `FLOAT_TABLE`, etc.); stack-driven block parser; custom helpers (`funcref`, `showfunc`, `showenumdesc`); broad regex replacement pipeline.
- Dependencies: Perl; one input `.texi` file argument; assumes downstream LaTeX macros (`\funcref`, `\showfunc...`) exist.
- Integration role: Post-processes generated/manual Texinfo into LaTeX suited to project docs/PDF build path.
- Risks: Regex transformer is fragile for edge syntax/nesting; extensive escaping can over/under-escape; filename/label content handling is permissive.
- Study notes: Conversion correctness depends on mode transitions + order of substitutions more than individual regexes.

## [sources/security/gnutls/doc/scripts/sort1.pl](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/sort1.pl)
- Purpose: Sort LaTeX function-doc records.
- Important symbols/configuration: Record separator `$/="\n\\end{function}"`; key extraction searches early lines for `\functionTitle{...}`.
- Dependencies: Perl; input format must match gdoc TeX output.
- Integration role: Normalizes function order for deterministic docs/diffs.
- Risks: If title not found in first ~5 lines, sort key degrades; assumes exact end marker.
- Study notes: Tiny but important for reproducibility.

## [sources/security/gnutls/doc/scripts/sort2.pl](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/sort2.pl)
- Purpose: Sort Texinfo function-doc records.
- Important symbols/configuration: Record separator `$/="\@end deftypefun"`; key from `@deftypefun {type} {name}`.
- Dependencies: Perl; texinfo fragment structure from gdoc.
- Integration role: Deterministic ordering of Texinfo API entries before split/include stages.
- Risks: Limited scan window (first 5 lines) can miss malformed entries; empty keys may group unexpectedly.
- Study notes: Counterpart of `sort1.pl` for Texinfo path.

## [sources/security/gnutls/doc/scripts/split-texi.pl](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/split-texi.pl)
- Purpose: Split Texinfo API blocks into per-symbol files under a target directory.
- Important symbols/configuration: Args: output dir + optional enum flag; record separators `@end deftypefun` or `@end table`; keys from `@subheading` (functions) or `@c` comment (enums); functions are sorted before write, enums are not.
- Dependencies: Perl; writable filesystem; structured texinfo input.
- Integration role: Enables modular includes or per-function processing in doc build.
- Risks: Raw key used as filename without sanitization; `mkdir $dir` has no existence/error handling strategy; enum key extraction relies on comment convention.
- Study notes: Filename safety and deterministic enum ordering are potential hardening targets.

## [sources/security/gnutls/doc/scripts/split.pl](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/scripts/split.pl)
- Purpose: Split LaTeX API blocks into per-function or per-enum files, sorted by title.
- Important symbols/configuration: Args: output dir + optional enum flag; separators `\end{function}` or `\end{enum}`; keys from `\functionTitle{}` or `\enumTitle{}`; unescapes `\_` in filenames.
- Dependencies: Perl; input must follow expected generated LaTeX structure.
- Integration role: LaTeX-side analogue of `split-texi.pl` for granular doc assembly.
- Risks: Unsanitized filename generation; weak error handling around directory creation; key search limited to first lines.
- Study notes: Sorting + split stage is primarily about stable, composable documentation artifacts.

