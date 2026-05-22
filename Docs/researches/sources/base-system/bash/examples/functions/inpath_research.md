# Research: sources/base-system/bash/examples/functions/inpath
- Purpose: Checks whether an executable exists somewhere on `PATH`.
- Important symbols/config: `inpath prog`; normalizes `PATH` empty segments to `.` via `sed`, scans each directory, sets `PROG` on first hit.
- Dependencies: External `sed`, test `-x`.
- Integration role: Predicate helper for feature/prog detection in shell startup scripts.
- Risks: Uses global `path` variable (not local) and unquoted expansions; whitespace in path elements can break scanning.
- Study notes: Simple classic approach predating modern `command -v` usage.
