# Chunk Research Report

- Worker slot: 80
- Chunk id: `chunk-8f06d65b649f-00002-of-00002`
- Source: `sources/base-system/gawk/m4/libtool.m4`
- Byte range: `262144-307259`
- Approx source lines covered: `7067-8406`

## Scope Notes

- This chunk starts mid-body of `_LT_LANG_CXX_CONFIG` and ends at the close of `_LT_PATH_CONVERSION_FUNCTIONS`.
- Analysis here is strictly limited to this byte range; any definitions referenced but not defined in this range are listed as cross-chunk dependencies.

## Visible APIs / Macros Defined In This Chunk

### Public `AC_DEFUN` macros

1. `LT_PROG_GCJ` (lines ~8151-8157)
- Purpose: discover/configure GNU Java compiler.
- Behavior:
  - Prefer `AC_PROG_GCJ` if available.
  - Fallback to automake macro `AM_PROG_GCJ` if available.
  - Else `AC_CHECK_TOOL(GCJ, gcj,)` and default `GCJFLAGS` to `-g -O2` when unset.
  - Exports `GCJFLAGS` via `AC_SUBST`.

2. `LT_PROG_GO` (lines ~8167-8169)
- Purpose: discover GNU Go compiler.
- Behavior: `AC_CHECK_TOOL(GOC, gccgo,)`.

3. `LT_PROG_RC` (lines ~8174-8176)
- Purpose: discover Windows resource compiler.
- Behavior: `AC_CHECK_TOOL(RC, windres,)`.

### Backward-compat aliases

- `AU_ALIAS([LT_AC_PROG_GCJ], [LT_PROG_GCJ])`
- `AU_ALIAS([LT_AC_PROG_RC], [LT_PROG_RC])`
- `AU_ALIAS([LT_AC_PROG_SED], [AC_PROG_SED])`

### Internal `m4_defun` macros

1. `_LT_FUNC_STRIPNAME_CNF` (lines ~7465-7475)
- Defines shell function `func_stripname_cnf(prefix, suffix, name)` using `$SED` and `$ECHO`.
- Handles suffixes with leading dot via separate branch.

2. `_LT_SYS_HIDDEN_LIBDEPS([TAGNAME])` (lines ~7484-7677)
- Core parser for compiler verbose link output.
- Computes:
  - `_LT_TAGVAR(predep_objects, $1)`
  - `_LT_TAGVAR(postdep_objects, $1)`
  - `_LT_TAGVAR(predeps, $1)`
  - `_LT_TAGVAR(postdeps, $1)`
  - `_LT_TAGVAR(compiler_lib_search_path, $1)`
  - `_LT_TAGVAR(compiler_lib_search_dirs, $1)`
- Declares the above with `_LT_TAGDECL`.

3. `_LT_LANG_F77_CONFIG([TAG])` (lines ~7685-7812)
- Fortran 77 tagged libtool config setup.

4. `_LT_LANG_FC_CONFIG([TAG])` (lines ~7820-7951)
- Fortran (modern FC) tagged libtool config setup.

5. `_LT_LANG_GCJ_CONFIG([TAG])` (lines ~7959-8022)
- GCJ tagged libtool config setup.

6. `_LT_LANG_GO_CONFIG([TAG])` (lines ~8030-8093)
- GNU Go tagged libtool config setup.

7. `_LT_LANG_RC_CONFIG([TAG])` (lines ~8101-8146)
- Windows resource compiler tagged config setup.

8. `_LT_DECL_EGREP` (lines ~8188-8197)
- Ensures `GREP`/`EGREP`/`FGREP` are available and declared.

9. `_LT_DECL_OBJDUMP` (lines ~8204-8209)
- Ensures `OBJDUMP` is set, declared, and substituted.

10. `_LT_DECL_DLLTOOL` (lines ~8214-8219)
- Ensures `DLLTOOL` is set, declared, and substituted.

11. `_LT_DECL_FILECMD` (lines ~8224-8227)
- Ensures `FILECMD` is set/declarable.

12. `_LT_DECL_SED` (lines ~8233-8240)
- Ensures `SED` and `Xsed` declarations, uses `AC_PROG_SED`.

13. Fallback `AC_PROG_SED` (inside `m4_ifndef([AC_PROG_SED], ...)`, lines ~8250-8304)
- Path scan and truncation-capability testing for `sed` variants.
- Prefers GNU sed when found.

14. `_LT_CHECK_SHELL_FEATURES` (lines ~8316-8338)
- Detects usable `unset` and selects ASCII/EBCDIC-safe `tr` transforms.

15. `_LT_PATH_CONVERSION_FUNCTIONS` (lines ~8346-8406)
- Determines `to_host_file_cmd` and `to_tool_file_cmd` converters based on host/build tuples.

## Visible Configuration/Data Surfaces

### Tag variables heavily manipulated

- Linker command and semantics:
  - `archive_cmds`, `archive_expsym_cmds`, `old_archive_cmds`, `reload_cmds`
  - `archive_cmds_need_lc`, `allow_undefined_flag`, `no_undefined_flag`
  - `whole_archive_flag_spec`, `export_dynamic_flag_spec`
- RPath/hardcoding behavior:
  - `hardcode_libdir_flag_spec`, `hardcode_libdir_separator`
  - `hardcode_direct`, `hardcode_direct_absolute`, `hardcode_shlibpath_var`, `hardcode_minus_L`, `hardcode_automatic`
- Dependency composition:
  - `predep_objects`, `postdep_objects`, `predeps`, `postdeps`
  - `compiler_lib_search_path`, `compiler_lib_search_dirs`
- Misc compiler/runtime knobs:
  - `compiler`, `GCC`, `LD`, `objext`, `link_all_deplibs`, `inherit_rpath`, `module_cmds`, `module_expsym_cmds`
  - `enable_shared_with_static_runtimes`

### Declared/substituted tools and variables

- Declared via `_LT_DECL`: `GREP`, `EGREP`, `FGREP`, `OBJDUMP`, `DLLTOOL`, `FILECMD`, `SED`, `Xsed`, `lt_unset`, `SP2NL`, `NL2SP`, `to_host_file_cmd`, `to_tool_file_cmd`.
- Exported via `AC_SUBST` in this range:
  - `GCJFLAGS`, `GREP`, `OBJDUMP`, `DLLTOOL`, `SED`.

### Host/build conversion function names selected as data values

- `func_convert_file_msys_to_w32`
- `func_convert_file_cygwin_to_w32`
- `func_convert_file_nix_to_w32`
- `func_convert_file_msys_to_cygwin`
- `func_convert_file_nix_to_cygwin`
- `func_convert_file_noop`

(Definitions are external to this chunk.)

## Control Flow and Logic Summary

### 1) Tail of `_LT_LANG_CXX_CONFIG` (entry state from prior chunk)

- Continues per-OS/per-compiler case handling for C++ shared-library flags/commands.
- Notable platform branches in this chunk include:
  - `lynxos`, `m88k`, `mvs`, `psos`, `sunos4`, `tandem`, `vxworks`, default: mostly `ld_shlibs=no` placeholders (`FIXME`).
  - `netbsd` ELF branch configures `archive_cmds` with `$LD -Bshareable` and hardcode flags.
  - `openbsd|bitrig` branch toggles behavior based on `/usr/libexec/ld.so` presence.
  - `osf3/4/5` has specialized handling for `KCC`, `RCC`, `cxx`, and GNU C++ with non-GNU ld.
  - `solaris` has distinct subpaths for Sun compilers, Green Hills, and GNU C++.
  - `sysv4/svr5/unixware/sco` branches set `-z,text`, export flags, and runpath conventions.
- After branch resolution:
  - prints `ld_shlibs` result, may force `can_build_shared=no`.
  - invokes in strict order: `_LT_SYS_HIDDEN_LIBDEPS`, `_LT_COMPILER_PIC`, `_LT_COMPILER_C_O`, `_LT_COMPILER_FILE_LOCKS`, `_LT_LINKER_SHLIBS`, `_LT_SYS_DYNAMIC_LINKER`, `_LT_LINKER_HARDCODE_LIBPATH`, `_LT_CONFIG`.
  - restores saved toolchain vars (`CC/CFLAGS/LD/GCC/with_gnu_ld` and cache helpers).

### 2) `_LT_SYS_HIDDEN_LIBDEPS`

- Generates language-specific minimal source snippet by tag (`C`, `CXX`, `F77`, `FC`, `GCJ`, `GO`).
- Sanitizes `CFLAGS` to disable LTO/linker-plugin flags during introspection:
  - `-flto` -> add `-fno-lto`
  - `-fwhopr` -> add `-fno-whopr`
  - `-fuse-linker-plugin` -> add `-fno-use-linker-plugin`
- Runs compile probe (`AC_TRY_EVAL(ac_compile)`), then parses tokens from `eval "$output_verbose_link_cmd"`.
- Token parser behavior:
  - Processes `-L/-R/-l` (including split form `-L path`/`-R path`).
  - Expands `=...` sysroot paths via `lt_sysroot`.
  - Before seeing `conftest.$objext`: captures compiler internal lib search path.
  - After `conftest.$objext`: captures postdeps (`-l`, `-L`, `-R`) and postdep objects.
  - Captures predep objects before the test object.
  - Ignores `*.lto.$objext` explicitly.
- Cleanup:
  - removes generated outputs (`a.out`, `a.exe`), restores `CFLAGS`, handles Interix override for `CXX`.
  - derives `compiler_lib_search_dirs` from `compiler_lib_search_path` by stripping `-L` prefixes.

### 3) Language config macros (`_LT_LANG_F77_CONFIG`, `_LT_LANG_FC_CONFIG`, `_LT_LANG_GCJ_CONFIG`, `_LT_LANG_GO_CONFIG`, `_LT_LANG_RC_CONFIG`)

- Common pattern:
  - language push/save
  - initialize many `_LT_TAGVAR(...)` defaults
  - define `ac_ext`, `objext`, simple compile/link snippets
  - temporarily switch `CC/CFLAGS/GCC` to language-specific tool variables
  - run libtool capability checks and platform adjustments (especially AIX shared/static policy)
  - invoke ordered lower-level macro chain then `_LT_CONFIG($1)`
  - restore environment
- Differences:
  - FC/F77 call `_LT_SYS_HIDDEN_LIBDEPS`; GCJ/GO do not.
  - RC sets `_LT_TAGVAR(lt_cv_prog_compiler_c_o, $1)=yes` directly and only calls `_LT_CONFIG`.

### 4) Tool declaration/detection helpers

- `_LT_DECL_EGREP`, `_LT_DECL_OBJDUMP`, `_LT_DECL_DLLTOOL`, `_LT_DECL_FILECMD`, `_LT_DECL_SED` wrap autoconf checks and `_LT_DECL` exposure.
- Fallback `AC_PROG_SED` implements robust sed selection with growth/truncation stress test and GNU sed preference.

### 5) Shell and path conversion helpers

- `_LT_CHECK_SHELL_FEATURES`:
  - tests whether shell supports `unset`; sets `lt_unset` accordingly.
  - configures space/newline conversion commands for ASCII vs EBCDIC systems.
- `_LT_PATH_CONVERSION_FUNCTIONS`:
  - caches mapping from `(build,host)` to converter functions.
  - separate decisions for host-format conversion and toolchain-format conversion.

## Dependencies (In-Chunk Call Graph Edges and External Requirements)

### Direct macro requirements in this chunk

- `_LT_FUNC_STRIPNAME_CNF` requires:
  - `_LT_DECL_SED`
  - `_LT_PROG_ECHO_BACKSLASH` (external)
- `_LT_SYS_HIDDEN_LIBDEPS` requires:
  - `_LT_FILEUTILS_DEFAULTS` via `m4_require` (external)
  - `_LT_FUNC_STRIPNAME_CNF`
- `_LT_LANG_GCJ_CONFIG` requires `LT_PROG_GCJ`
- `_LT_LANG_GO_CONFIG` requires `LT_PROG_GO`
- `_LT_LANG_RC_CONFIG` requires `LT_PROG_RC`
- `_LT_DECL_EGREP` requires `AC_PROG_EGREP`, `AC_PROG_FGREP`
- `_LT_PATH_CONVERSION_FUNCTIONS` requires `AC_CANONICAL_HOST`, `AC_CANONICAL_BUILD`

### External commands/utilities assumed at configure time

- Compiler/toolchain: `CC`, `LD`, language compilers (`F77`, `FC`, `GCJ`, `GOC`, `RC`), `RANLIB`
- Text/file tools: `sed`, `grep`, `fgrep`, `egrep`, `objdump`, `dlltool`, `file`, `tr`, `cmp`, `expr`, `cat`, `mv`, `cp`, `rm`
- Shell/eval behavior is relied on heavily (tokenization, backticks, case matching).

### External macro/function references not defined in this chunk

- Core libtool/autoconf internals: `_LT_TAGVAR`, `_LT_TAGDECL`, `_LT_DECL`, `_LT_TAG_COMPILER`, `_LT_CC_BASENAME`, `_LT_COMPILER_BOILERPLATE`, `_LT_LINKER_BOILERPLATE`, `_LT_COMPILER_NO_RTTI`, `_LT_COMPILER_PIC`, `_LT_COMPILER_C_O`, `_LT_COMPILER_FILE_LOCKS`, `_LT_LINKER_SHLIBS`, `_LT_SYS_DYNAMIC_LINKER`, `_LT_LINKER_HARDCODE_LIBPATH`, `_LT_CONFIG`, `_LT_FILEUTILS_DEFAULTS`, `_LT_PROG_ECHO_BACKSLASH`.
- Path conversion shell functions selected by name (e.g., `func_convert_file_msys_to_w32`) are referenced but defined elsewhere.

## Risks and Fragility Observed In This Chunk

1. Legacy platform branches with explicit `FIXME` and `ld_shlibs=no`
- Multiple OS/compiler combos are hard-disabled rather than fully supported.
- Risk: unexpected shared-lib disablement on niche/legacy targets.

2. Parsing compiler verbose output is heuristic
- `_LT_SYS_HIDDEN_LIBDEPS` relies on tokenized `output_verbose_link_cmd` output.
- Risk: compiler output format drift can mis-detect pre/post deps and search paths.

3. `eval`-based execution and quoting complexity
- `eval "$output_verbose_link_cmd"` and nested quoting in command templates are brittle.
- Risk: subtle breakage from unusual flags/whitespace or shell differences.

4. Sysroot and split-flag handling assumptions
- Logic handles `-L path`/`-R path` and `=sysroot` prefixes manually.
- Risk: nonstandard linker syntaxes may be misparsed.

5. Tool fallback defaults may mask missing tool quality
- `_LT_DECL_OBJDUMP`/`_LT_DECL_DLLTOOL` set defaults even when detection may fail (`false` fallback pattern).
- Risk: later stages may assume capability that does not actually exist.

6. Fallback `AC_PROG_SED` complexity and temp-file workflow
- Sed stress-test logic is robust but long and platform-sensitive.
- Risk: edge-case shells/filesystems may still fail path/testing assumptions.

7. Host/build conversion limited mapping
- `_LT_PATH_CONVERSION_FUNCTIONS` mainly special-cases mingw/cygwin pairs.
- Risk: uncommon cross combinations fall back to noop or generic conversion that may be incorrect.

## Unresolved Cross-Chunk References

1. `_LT_LANG_CXX_CONFIG` begins before this chunk
- This chunk contains only its latter half and closure.
- Missing earlier setup context for `lt_save_*`, `with_gnu_ld`, and some branch prerequisites.

2. Core helper macro definitions are out-of-range
- `_LT_TAGVAR`, `_LT_TAGDECL`, `_LT_DECL`, `_LT_CONFIG`, and many `_LT_*` helper macros are invoked but not defined here.

3. Shell conversion function implementations are out-of-range
- `func_convert_file_*` names are selected here but implementations must be located elsewhere in file/repo.

4. `output_verbose_link_cmd` provenance
- `_LT_SYS_HIDDEN_LIBDEPS` depends on this variable; per-tag/OS value setup often occurs in other sections.

## Practical Impact Summary (Chunk-Local)

- This range is a key “late-stage libtool configuration” segment: language-specific tag configuration, hidden dependency extraction, tool declaration compatibility scaffolding, shell feature detection, and filename conversion dispatch.
- Most behavior is configure-time metaprogramming that ultimately influences generated `libtool` script link semantics and path conversion behavior.
