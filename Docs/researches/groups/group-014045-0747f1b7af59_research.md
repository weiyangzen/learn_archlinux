## FILE: `sources/desktop/qtbase/src/3rdparty/tinycbor/tests/.gitignore`

### Purpose
Defines test-build artifacts in TinyCBOR’s `tests` subtree that should not be tracked by Git (local/generated outputs only).

### Important symbols / configuration
- Build system artifacts:
  - `Makefile`
  - `debug`
  - `release`
  - `moc_predefs.h`
  - `target_wrapper.*`
- Ignored test executables (both Unix and Windows forms):
  - `c90/c90`, `c90/c90.exe`
  - `cpp/cpp`, `cpp/cpp.exe`
  - `encoder/encoder`, `encoder/encoder.exe`
  - `parser/parser`, `parser/parser.exe`
  - `tojson/tojson`, `tojson/tojson.exe`

### Dependencies
- Implicitly tied to:
  - Qt/qmake-style build outputs (`debug`, `release`, `moc_predefs.h`)
  - Makefile-generated test layouts
  - Platform-specific executable naming (`.exe`)

### Integration role
- Keeps vendored third-party test directory clean in repo-wide status/diffs.
- Prevents accidental commits of generated binaries and temporary wrappers from local or CI test builds.

### Risks
- `Makefile` is ignored broadly; if a hand-maintained `Makefile` were ever needed in this folder, it could be silently untracked.
- Pattern set is explicit for known test binaries; newly added test targets may be missed until `.gitignore` is updated.
- `target_wrapper.*` may hide files beyond intended generated wrappers if naming overlaps.

### Study notes
- This file reflects mixed-toolchain support (C90/C++, encoder/parser/tojson test apps, cross-platform outputs).
- Useful signal that TinyCBOR tests are built in-place and produce per-subdir executables rather than centralized build outputs.
