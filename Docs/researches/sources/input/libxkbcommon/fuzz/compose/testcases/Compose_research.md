# Research: sources/input/libxkbcommon/fuzz/compose/testcases/Compose

Source group: `group-022733-c0959b01b2af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/fuzz/compose/testcases/Compose`

### Purpose
This appears to be a **fuzz/parser testcase** for libxkbcommon Compose-file handling.  
It exercises parsing of Compose sequences, modifiers, quoting/escaping, and trailing comments in a tiny high-signal sample.

### Important symbols / configuration in this chunk
- Rule 1:
  - `<dead_tilde> <space> : "~" asciitilde # X`
  - Sequence maps `dead_tilde + space` to literal output `"~"`.
  - Includes a symbolic keysym token (`asciitilde`) after the string and a comment (`# X`), useful for parser behavior checks.
- Rule 2:
  - `Meta <Multi_key> !Alt ~Shift <apostrophe> <apostrophe> : "\"\'\x43\123abc" acute # Y`
  - Mixes:
    - Modifier syntax: `Meta`, `!Alt`, `~Shift`
    - Multi-key sequence tokens (`<Multi_key>`, `<apostrophe>`)
    - Dense escaped output string:
      - escaped quote/backslash forms (`\"`, `\'`)
      - hex escape (`\x43`)
      - octal escape (`\123`)
      - plain suffix text (`abc`)
    - trailing symbolic name (`acute`) and comment (`# Y`).

### Dependencies
- Depends on Compose grammar support in libxkbcommon’s compose parser/fuzz harness:
  - key sequence token parsing (`<...>`)
  - modifier state parsing (`Meta`, `!`, `~`)
  - RHS string unescaping (C-like escapes, hex/octal)
  - handling of optional trailing tokens/comments.

### Integration role
- Serves as an input corpus artifact for fuzzing/regression in `fuzz/compose`.
- Likely intended to catch tokenizer/state-machine bugs where complex modifier + escape combinations interact.

### Risks / edge cases highlighted
- Ambiguity or incorrect precedence between modifiers and key sequence tokens.
- Escape decoding bugs (`\xNN`, `\NNN`, mixed escaped quotes) causing wrong output bytes or parser desync.
- Potential inconsistency in accepting/rejecting trailing symbolic tokens (`asciitilde`, `acute`) after quoted output.
- Comment handling after complex lines (`# X`, `# Y`) could mask parsing boundary issues.

### Study notes
- Good minimal sample for validating:
  1. lexer token boundaries,
  2. modifier negation/disable semantics (`!`, `~`),
  3. exact byte output from mixed escape forms.
- If extending research, compare parser behavior on this file against nearby testcase variants to isolate whether failures come from escapes, modifiers, or post-string tokens.

