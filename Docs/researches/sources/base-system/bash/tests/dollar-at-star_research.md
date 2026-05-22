# Research: sources/base-system/bash/tests/dollar-at-star

- Purpose: Main orchestrator for positional-parameter expansion tests around dollar-at and dollar-star behavior.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: IFS; shell toggles: none detected; set flags: set -v,set -u,set -u.
- Dependencies: references: dollar-at-star1.sub,dollar-at-star10.sub dollar-at-star11.sub,dollar-at-star2.sub dollar-at-star3.sub,dollar-at-star4.sub dollar-at-star5.sub,dollar-at-star6.sub dollar-at-star7.sub,dollar-at-star8.sub dollar-at-star9.sub,dollar-at1.sub dollar-at2.sub,dollar-at3.sub dollar-at4.sub,dollar-at5.sub dollar-at6.sub,dollar-at7.sub dollar-star1.sub,dollar-star10.sub dollar-star11.sub,dollar-star2.sub dollar-star3.sub,dollar-star4.sub dollar-star5.sub,dollar-star6.sub dollar-star7.sub,dollar-star8.sub dollar-star9.sub; invoked utilities: echo,eval exit,test unset.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: dollar-at-star,dollar-at-star1.sub dollar-at-star10.sub,dollar-at-star11.sub dollar-at-star2.sub,dollar-at-star3.sub dollar-at-star4.sub,dollar-at-star5.sub dollar-at-star6.sub,dollar-at-star7.sub dollar-at-star8.sub,dollar-at-star9.sub.
- Risks: Test intent may be subtle; misreading quoting or expansion order can lead to incorrect maintenance edits.
- Study notes: File stats: 335 lines, 6691 bytes, type ASCII text. Study quoting matrix for positional-parameter expansion across empty and non-empty argument lists.
