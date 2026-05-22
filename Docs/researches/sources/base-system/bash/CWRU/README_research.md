# Research: sources/base-system/bash/CWRU/README

## Purpose
Catalog file for the `CWRU` supplemental patch directory in historical Bash sources. It identifies which artifacts are official notes/tools versus unsupported diffs that require manual adaptation.

## Important Symbols / Config
- Mentions core entries: `changelog`, `POSIX.NOTES`, `misc`, and `README`.
- Marks three diffs as distributed "as-is": `sh-redir-hack`, `empty-for-wordlist`, `mh-folder-comp`.
- States these patch files are not guaranteed to apply cleanly without modification.

## Dependencies
- Documentation-level dependency on surrounding Bash source tree, especially `parse.y` for parser patches.
- Implied workflow dependency on manual patching/rebuilding process.

## Integration Role
Acts as the operator entry point for this directory: tells maintainers/researchers what each file is and sets expectation that listed hacks are compatibility experiments, not production-ready upstream patches.

## Risks
- High drift risk: users may incorrectly assume listed diffs are directly applicable to modern Bash.
- No version pinning in this README section for each patch can lead to misapplication.

## Study Notes
- Treat this file as provenance/context metadata, not implementation logic.
- Use it to classify `mh-folder-comp` and `sh-redir-hack` as historical optional hacks during analysis.
