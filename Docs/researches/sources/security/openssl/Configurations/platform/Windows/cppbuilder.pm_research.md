# Research: sources/security/openssl/Configurations/platform/Windows/cppbuilder.pm

Source group: `group-026789-282bb79e5038`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/Configurations/platform/Windows/MSVC.pm`

**Purpose**
- Defines Windows/MSVC-specific naming behavior for OpenSSL build artifacts, especially debug-symbol sidecar files and VC-style shared library naming.

**Important symbols / configuration**
- `@ISA = qw(platform::Windows)`: inherits generic Windows platform behavior.
- `use configdata;`: pulls generated build configuration (notably `%target`).
- `pdbext()`: returns `'.pdb'` (MSVC debug symbol extension).
- `sharedname($lib)`: overrides shared-library filename composition to include:
  - base shared name from `platform::BASE->sharedname(...)`
  - `shlib_version_as_filename()`
  - `($target{multilib} // '')`
  - `shlibvariant()` if set
- `staticlibpdb`, `sharedlibpdb`, `dsopdb`, `binpdb`: append `.pdb` to corresponding artifact names via `platform::BASE::__concat`.

**Dependencies**
- Perl core: `strict`, `warnings`, `Carp`.
- Internal modules: `platform::Windows`, `platform::BASE`, `configdata`.
- Relies on globally available `%target` from config context.

**Integration role**
- Used by OpenSSL’s Configure/build naming layer for MSVC targets.
- Ensures consistent derivation of debug database filenames for static libs, shared libs, DSOs, and binaries.
- Carries legacy VC-specific shared naming behavior (comment notes possible future relocation to `Windows.pm`).

**Risks / edge cases**
- Tight coupling to global config state (`%target`, `@INC` expectation).
- Naming logic duplication risk if similar behavior exists in broader Windows platform modules.
- Filename drift risk if `shlib_version_as_filename`, multilib, or variant rules change elsewhere.

**Study notes**
- Compare with `platform/Windows.pm` to map what is generic Windows vs VC-only.
- Trace where `%target{multilib}` is set in generated `configdata`.
- Verify artifact naming paths in generated makefiles/ninja files for MSVC builds.

---

## `sources/security/openssl/Configurations/platform/Windows/cppbuilder.pm`

**Purpose**
- Specializes MSVC Windows platform behavior for C++Builder toolchains.

**Important symbols / configuration**
- `@ISA = qw(platform::Windows::MSVC)`: inherits all MSVC naming logic.
- `pdbext()`: overridden to `'.tds'` (C++Builder debug-symbol format).
- `export2internal($name)`: returns `"_$name"` to match linker expectation for internal symbol names.

**Dependencies**
- Internal module: `platform::Windows::MSVC` (and transitively its dependencies).

**Integration role**
- Provides minimal delta layer for C++Builder targets while reusing MSVC platform behavior.
- Adjusts export-name mapping for `.def` generation and symbol resolution with Clang-based C++Builder conventions.

**Risks / edge cases**
- Assumes underscore-prefix rule is universally valid for relevant C++Builder/Clang variants.
- If calling convention defaults or linker expectations differ by version/arch, export mapping may break.
- `.tds` extension override must stay aligned with actual debug file generation tooling.

**Study notes**
- Check where `export2internal` is consumed in `.def` emission pipeline.
- Validate behavior against modern C++Builder versions and 32/64-bit targets.
- Confirm no conflict with other symbol-decoration logic (calling convention, extern "C", etc.).

