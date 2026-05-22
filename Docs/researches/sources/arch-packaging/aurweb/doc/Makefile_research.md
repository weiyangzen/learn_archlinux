# Research: sources/arch-packaging/aurweb/doc/Makefile

## Purpose
Tiny documentation build helper for the `doc/` subtree. It only defines how to generate `rpc.html` from `rpc.txt` via AsciiDoc and how to clean generated HTML.

## Important Symbols / Config
- `all: rpc.html`: default target builds only RPC HTML doc.
- Pattern rule `%.html: %.txt` invokes `asciidoc $<`.
- `clean` removes `*.html` in the current directory.
- `.PHONY: all clean` prevents target/file name collisions.

## Dependencies
- External tool: `asciidoc` CLI must be available in PATH.
- Source dependency: `rpc.txt` (and any future `*.txt` files matched by the rule).

## Integration Role
- Provides a minimal conversion entrypoint for maintainers to produce static documentation artifacts, primarily for RPC documentation.
- Used independently from the main Python app/runtime flow.

## Risks
- Build is incomplete by design (`all` only includes `rpc.html`), so maintainers may wrongly assume all docs are generated.
- `clean` is broad (`*.html`) and can remove unrelated local HTML files if run in this directory.
- No version pinning/check for AsciiDoc renderer differences.

## Study Notes
- This file signals legacy AsciiDoc-based documentation handling; most other docs in this folder are Markdown/TXT and not wired into this Make target.
