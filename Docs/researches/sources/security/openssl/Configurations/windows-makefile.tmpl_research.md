# Research: sources/security/openssl/Configurations/windows-makefile.tmpl

Source group: `group-026787-72fdcd843a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/Configurations/descrip.mms.tmpl`

- **Purpose:** OpenVMS-specific template for generating `descrip.mms` (MMS/MMK build script). It translates OpenSSL’s unified build graph into VMS-native build/install/test/clean rules.
- **Important symbols/config:** Heavy use of `%config`, `%target`, `%disabled`, `%unified_info`; precomputes install/build sets (`@libs`, `@shlibs`, `@install_*`); defines per-artifact flag families (`lib_*`, `dso_*`, `bin_*`); VMS path/logical-name handling (`OPENSSLDIR_C`, `MODULESDIR_C`, `.FIRST/.LAST`).
- **Dependencies:** Perl modules (`File::Spec`, `File::Basename`, `OpenSSL::Util`), generated `configdata.pm`, VMS toolchain commands (`MMS`, `CC`, `LINK`, `LIBRARY`, DCL commands), helper scripts (`util/dofile.pl`, `util/add-depends.pl`, VMS `.com.in` templates).
- **Integration role:** Backend renderer for OpenVMS in the Configure pipeline; consumes emitted recipe calls (`src2obj`, `obj2lib`, `obj2shlib`, `obj2dso`, `obj2bin`, etc.) from `gentemplate.pm` and materializes concrete MMS rules.
- **Risks:** Complex VMS include-path hacks (`includes_extra`) are fragile and regex-driven; command-line length workarounds and logical-name overrides can break with unusual layouts; many conditionals (`shared`, `fips`, `tests`, `makedepend`) create high branch complexity.
- **Study notes:** Read this with `gentemplate.pm` side-by-side: emitted function calls there map to concrete rule bodies here; focus on `.FIRST/.LAST`, dependency recomputation (`dependmagic`), and generated-file pipelines.

## `sources/security/openssl/Configurations/gentemplate.pm`

- **Purpose:** Central rule-emission engine that walks `unified_info` and emits abstract build actions into target templates.
- **Important symbols/config:** Entry `gentemplate(%opts)`; class `OpenSSL::GenTemplate`; emission API `emit(name, %opts)`; recursion/cache (`our %cache`); dependency normalization (`collectdepends`, `expanddepends`, `reducedepends`, `resolvedepends`).
- **Dependencies:** `OpenSSL::Util` (notably `dump_data`), structure from `configdata.pm` / unified build metadata, plus template-side implementations of emitted function names.
- **Integration role:** Middle layer between Configure metadata and platform templates. It decides *what* to build and in what dependency order; templates decide *how*.
- **Risks:** Recursive dependency handling is subtle (weak deps, cycle prevention, extensionless lib matching); global `%cache` lifetime can surprise reuse scenarios; debug behavior controlled by env vars (`BUILDFILE_DEBUG_DEPENDS`, `BUILDFILE_DEBUG_RULES`).
- **Study notes:** Understand order of operations: mandatory generated headers -> targets/libraries/modules/programs/scripts/docs/dirs. This file is the best place to reason about graph semantics independent of platform syntax.

## `sources/security/openssl/Configurations/platform.pm`

- **Purpose:** Dynamic platform adapter loader selecting `platform::<module>` implementation from `%target`.
- **Important symbols/config:** `$target{perl_platform}` fallback to `Unix`; `require "platform/$module_path.pm"`; inheritance via `@ISA`.
- **Dependencies:** `configdata.pm` must already be in `@INC`; selected platform module must exist under `Configurations/platform/`.
- **Integration role:** Polymorphic dispatch root for naming/path/rule helpers used throughout templates (`platform->sharedlib`, `platform->objext`, etc.).
- **Risks:** Misconfigured `perl_platform` or missing module fails at runtime; tight coupling to Configure-generated `%target`.
- **Study notes:** For any platform-specific behavior in templates, trace into the loaded `platform/*` module first.

## `sources/security/openssl/Configurations/shared-info.pl`

- **Purpose:** Defines shared-library linker flag presets keyed by shared-target families (GNU/Linux/BSD/Darwin/Windows/SVR/AIX-like variants).
- **Important symbols/config:** `%shared_info` map entries like `gnu-shared`, `linux-shared`, `darwin-shared`, `mingw-shared`; probe helpers `detect_gnu_ld()` and `detect_gnu_cc()`.
- **Dependencies:** Relies on `%config` compiler settings; shelling out to compiler/linker (`$CC -v`, `$CC -Wl,-V`) for capability detection.
- **Integration role:** Supplies target attribute fragments consumed by Configure target definitions to build proper `shared_*`/`module_*` flags.
- **Risks:** Probe-by-output parsing is toolchain/version sensitive; cross-compile environments may mis-detect host vs target linker behavior; small typo variance (`shared_defflag` vs `shared_defflags`) is a maintenance hotspot.
- **Study notes:** Treat this as policy data with some runtime detection, not the full link recipe logic (that lives in makefile templates/platform modules).

## `sources/security/openssl/Configurations/unix-Makefile.tmpl`

- **Purpose:** Primary Unix makefile template; renders full build/test/install/cleanup/dev workflows from unified metadata.
- **Important symbols/config:** Core variables (`LIBS`, `SHLIBS`, `MODULES`, `PROGRAMS`, `GENERATED*`, install path vars); helpers (`dependmagic`, `fill_lines`, `compute_platform_depends`, `compute_lib_depends`); rule emit targets (`generatesrc`, `src2obj`, `obj2*`, `in2script`, `generatedir`).
- **Dependencies:** GNU/Unix toolchain (`make`, compiler, linker, ar/ranlib, shell tools), Perl utilities under `util/`, and `platform->*` adapters.
- **Integration role:** Main production backend for non-Windows/non-VMS builds; realizes nearly all standard developer commands (`all`, `test`, `install`, `update`, `ordinals`, FIPS checksum flows).
- **Risks:** Very high complexity and platform-conditional behavior (Windows POSIX layers, AIX modes, shared/static variants); dependency-generation modes (`gcc` vs `makedepend`) can diverge; install logic uses many shell/ln/cp conventions that may vary across environments.
- **Study notes:** Best read in layers: variable synthesis -> top-level phony targets -> emitted per-artifact recipes. Track how `gentemplate.pm` calls map to bottom helper subs.

## `sources/security/openssl/Configurations/unix-checker.pm`

- **Purpose:** Validates Perl path behavior is Unix-like before Unix configure/build proceeds.
- **Important symbols/config:** `rel2abs('.')` slash check; error includes Perl version/arch from `%Config`.
- **Dependencies:** Perl `Config`, `File::Spec`.
- **Integration role:** Early guardrail to avoid using an incompatible Perl runtime for Unix path semantics.
- **Risks:** Hard fail can block unusual but potentially workable environments; intentionally strict.
- **Study notes:** Minimal but critical sanity gate; analogous to `windows-checker.pm`.

## `sources/security/openssl/Configurations/windows-checker.pm`

- **Purpose:** Validates Perl path behavior is Windows-like (backslash) unless overridden.
- **Important symbols/config:** `rel2abs('.')` backslash check; bypass via `CONFIGURE_INSIST`.
- **Dependencies:** Perl `Config`, `File::Spec`.
- **Integration role:** Early configure-time compatibility gate for native Windows build path assumptions.
- **Risks:** Override (`CONFIGURE_INSIST`) can permit unsupported Perl/path combos and deferred failures.
- **Study notes:** Pair with `unix-checker.pm`; this one allows explicit operator override, Unix checker does not.

## `sources/security/openssl/Configurations/windows-makefile.tmpl`

- **Purpose:** Native Windows `makefile` template for OpenSSL build/test/install (MS toolchains and Windows path semantics).
- **Important symbols/config:** Windows install-root derivation (`ProgramFiles*`, `CommonProgramFiles*`), artifact sets (`SHLIBPDBS`, `PROGRAMPDBS`, `MODULEPDBS`), Windows flags/tools (`LD`, `MT`, `RC`, response-file delimiters), and emitted helper rules (`src2obj`, `obj2shlib`, `obj2dso`, `obj2lib`, `obj2bin`).
- **Dependencies:** Configure metadata, `platform->*` Windows adapters, Perl helper scripts (`copy.pl`, `mkdir-p.pl`, `add-depends.pl`, etc.), Windows shell/cmd behaviors.
- **Integration role:** Windows counterpart to `unix-Makefile.tmpl`, including manifest embedding, PDB handling, DLL/import-lib flows, and Windows-specific install layout.
- **Risks:** Quoting/path handling is delicate (absolute vs generated deps, cmd escaping); response-file/linker syntax is toolchain-specific; uninstall targets are intentionally sparse in some sections.
- **Study notes:** Compare directly with Unix template to see shared abstractions vs platform divergences; especially useful for understanding how `platform.pm` polymorphism is exercised.

