# Research: sources/security/openssl/Configurations/platform/Windows.pm

Source group: `group-026788-4a82a2eabb64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/Configurations/platform/AIX.pm`

- **Purpose**: AIX-specific platform override on top of `platform::Unix`, mainly resolving AIX archive-vs-solib naming/install behavior.
- **Key symbols/config**:
  - `dsoext => '.so'`
  - `shlibextsimple`: `.so` for `shared_target == "aix-solib"`, else `.a`
  - `staticname`: appends `'_a'` for installed static libs when shared builds are enabled (except `aix-solib`)
  - `sharedlib_simple` vs `sharedlib_import`: mutually switched by `shared_target`
- **Dependencies**: Inherits `platform::Unix`; reads `configdata` globals `%target`, `%disabled`, `%unified_info`; calls `platform::BASE` helpers.
- **Integration role**: Prevents name collisions between static archives and shared artifacts in default AIX mode; changes which artifact type is installed (`simple` symlink vs import lib).
- **Risks/notes**:
  - Behavior hinges on `shared_target`; wrong target setting changes install outputs.
  - `noinst` libraries are treated specially and bypass installed-name rewriting.
  - Good file to trace when AIX package contents differ from Unix defaults.

## FILE: `sources/security/openssl/Configurations/platform/BASE.pm`

- **Purpose**: Core cross-platform naming/conversion layer. Defines internal extension model and generic filename transformers.
- **Key symbols/config**:
  - Base naming: `binname`, `dsoname`, `sharedname`, `staticname`
  - Convenience builders: `bin`, `dso`, `sharedlib`, `staticlib`, `obj`, `dep`, `asm`, etc.
  - Type checks/conversion: `isdef/isobj/isres/isasm/iscppasm/isstaticlib`, `convertext`
  - Helpers: `__base` (strip suffix), `__isshared` (shared eligibility via `%disabled` and `.a`), `__concat` (undef-safe concatenation)
- **Dependencies**: Only `configdata`; consumed by all platform subclasses.
- **Integration role**: Contract surface for all platform modules; subclasses override extension/name methods while reusing these combinators.
- **Risks/notes**:
  - `sharedname` returns `undef` when shared is disabled or input ends with `.a`; downstream must handle undef paths.
  - `__base` uses Perl special `$`` (pre-match), which can have performance side effects in Perl regex-heavy code.
  - Central file for understanding how “internal” names map to emitted build artifacts.

## FILE: `sources/security/openssl/Configurations/platform/Cygwin.pm`

- **Purpose**: Minimal Cygwin specialization over MinGW naming.
- **Key symbols/config**:
  - Overrides `sharedname`: rewrites `lib*` prefix to `cyg*` after calling `platform::mingw->sharedname`.
- **Dependencies**: Inherits `platform::mingw`; uses `configdata` (implicitly via parent behavior).
- **Integration role**: Aligns DLL/shared naming with Cygwin conventions while reusing MinGW version-suffix logic.
- **Risks/notes**:
  - Prefix rewrite assumes names start with `lib`; if upstream naming changes, rewrite may no-op.
  - Very thin layer; most behavior debugging should start in `mingw.pm`.

## FILE: `sources/security/openssl/Configurations/platform/Unix.pm`

- **Purpose**: Primary Unix platform implementation extending `BASE`; provides standard Unix extension/naming semantics plus shared-library variant handling.
- **Key symbols/config**:
  - Extensions from `%target` with defaults: `binext`, `dsoext`, `shlibext`, `libext`, `defext`, `objext`, `depext`
  - `shlibext` substitutes `$(SHLIB_VERSION_NUMBER)` with `%config->{shlib_version}`
  - `shlibextsimple`, `shlibvariant`, `makedepcmd`
  - `staticname` preserves `noinst` behavior
  - `sharedname`, `sharedname_simple`, `sharedlib_simple`, `sharedlib_import(undef)`
- **Dependencies**: Inherits `platform::BASE`; uses `%target`, `%config`, `%disabled`, `%unified_info`.
- **Integration role**: Default parent for Unix-like descendants (`AIX`, `mingw`), and baseline shared/static naming policy.
- **Risks/notes**:
  - `sharedlib_simple` returns `undef` when no simplified artifact is needed; install scripts must branch correctly.
  - Version/variant composition is spread across several methods; subtle override interactions in children are common failure points.

## FILE: `sources/security/openssl/Configurations/platform/VMS.pm`

- **Purpose**: VMS-specific naming/extensions with strong installed-name conventions.
- **Key symbols/config**:
  - VMS extensions: `.EXE`, `.OLB`, `.OPT`, `.OBJ`, `.D`, `.ASM`
  - `osslprefix => 'OSSL$'` for installed libraries
  - `staticname`: includes prefix and `pointer_size` for installed static libs
  - `shlib_version_as_filename`: zero-padded numeric form of `shlib_version`
  - `sharedname`: includes prefix + version token + variant + `_shr${pointer_size}`
- **Dependencies**: Inherits `platform::BASE`; uses `%target`, `%config`, `%unified_info`.
- **Integration role**: Enables side-by-side compatibility and ABI differentiation (pointer size, versioned naming) on VMS.
- **Risks/notes**:
  - Name construction is dense; mis-set `pointer_size` or version format can break lookup/installation expectations.
  - Non-installed libs deliberately bypass installed naming conventions.

## FILE: `sources/security/openssl/Configurations/platform/Windows.pm`

- **Purpose**: Native Windows platform naming for executables, DLLs, import libs, static libs, and resources.
- **Key symbols/config**:
  - Extensions: `.exe`, `.dll`, `.lib`, `.def`, `.obj`, `.d`, `.asm`, `.res`
  - `staticname`: appends `'_static'` for installed static libs when shared builds are enabled (to avoid import-lib collisions)
  - `shlib_version_as_filename`: `shlib_version` with `.` replaced by `_`
  - `sharedname`: `<base>-<version><variant>`
  - `sharedname_import` and `sharedlib_import`: explicit import-lib naming path
- **Dependencies**: Inherits `platform::BASE`; uses `%config`, `%target`, `%disabled`, `%unified_info`.
- **Integration role**: Encodes Windows dual-artifact model (DLL + import `.lib`) and collision-safe static naming.
- **Risks/notes**:
  - Shared/static collision avoidance depends on shared-build flag; toggling build mode changes installed static names.
  - Consumers must distinguish `sharedlib` (DLL) vs `sharedlib_import` (import lib).

## FILE: `sources/security/openssl/Configurations/platform/mingw.pm`

- **Purpose**: MinGW platform adapter combining Unix inheritance with Windows-like binary formats.
- **Key symbols/config**:
  - Overrides extensions: `.exe`, `.obj`, `.a`, `.dll`, `.def`
  - `resext => '.res.obj'`
  - `shlibextimport`: `%target->{shared_import_extension}` or `.dll.a`
  - `shlibextsimple => undef` (no simplified shared-name variant)
  - `sharedname`: adds `-<version>` and optional `-x64` when `target == mingw64`
  - `sharedlib_import`: builds static import library name
- **Dependencies**: Inherits `platform::Unix`; uses `%config`, `%target`, `%disabled`.
- **Integration role**: Bridges GNU toolchain conventions and Windows DLL/import-lib ecosystem.
- **Risks/notes**:
  - Architecture suffix logic is hardcoded to `mingw64`; other target naming schemes may not get expected suffixes.
  - Since `sharedlib_simple` is always `undef`, downstream install logic must rely on import-lib path for “extra” shared artifacts.

