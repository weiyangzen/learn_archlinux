# Research: sources/base-system/bash/examples/functions/whence
- Purpose: Near-ksh `whence` implementation returning either verbose classification (`-v`) or path/name resolution.
- Important symbols/config: Option `-v`; otherwise prefers `type -path` and falls back to function/builtin name checks.
- Dependencies: Bash `type` builtin, `sed` for first-line extraction.
- Integration role: Command origin inspector for compatibility-oriented shell setups.
- Risks: Behavior depends on parsing `type` output and executable checks; limited option set compared with ksh.
- Study notes: Simpler standalone version; a richer variant is embedded in `kshenv`.
