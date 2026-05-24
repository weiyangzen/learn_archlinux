# Research: sources/virtualization-containers/libvirt/scripts/prohibit-duplicate-header.py

Source group: `group-029572-e50dd6bc3581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/scripts/hvsupport.py`
- Purpose: Generates an HTML “libvirt API support matrix” by correlating exported APIs, driver callback tables, and per-driver implementation version annotations.
- Important symbols/configuration: `parseSymsFile()`, `getAPIFilenames()`, `groups`, `commonapis`, hardcoded special API versions (migration/open/create compatibility), `groupheaders`, `drivertablefiles`.
- Dependencies: Reads `src/libvirt_*.syms`, driver header tables, many `src/*driver.c`-like files, and build outputs `docs/libvirt-*-api.xml`.
- Integration role: Build-time doc/report generator; enforces internal consistency by raising exceptions on malformed symbol files or missing version/comment conventions.
- Risks: Very regex/format fragile; assumes specific C initializer/comment style and filename patterns. `len(sys.argv) != 3` only prints syntax but does not exit, so bad invocations can crash later. Hardcoded exceptions can drift from real APIs.
- Study notes: Key flow is (1) collect public API metadata, (2) map driver struct fields to API names, (3) scan implementations for version/deletion markers, (4) patch special cases, (5) emit XHTML table.

### `sources/virtualization-containers/libvirt/scripts/hyperv_wmi_generator.py`
- Purpose: Codegen for Hyper-V WMI mapping C artifacts from a DSL-like input file.
- Important symbols/configuration: `WmiClass`, `Property.typemap`, `ClassUriInfo` (`ROOT_VIRTUALIZATION_V2` vs `ROOT_CIMV2`), `parse_class()`, generated files `hyperv_wmi_classes.generated.{typedef,h,c}`.
- Dependencies: Input `hyperv/hyperv_wmi_generator.input`; output under build dir; generated C relies on libvirt Hyper-V serializer macros/types (`SER_*`, `hypervWmiClassInfo`, `hypervObject`).
- Integration role: Reduces manual maintenance of large WMI class/property declarations and serializer metadata.
- Risks: Strict parser (line-based, `class ... end`) with immediate `sys.exit(1)` on format issues; inheritance copies parent properties shallowly; unsupported CIM types fail hard.
- Study notes: Output ordering is deterministic (`sorted(wmi_classes_by_name.keys())`), helping reproducible builds/diffs.

### `sources/virtualization-containers/libvirt/scripts/merge-systemd-units.py`
- Purpose: Merges base systemd unit file with one or more extra fragments by section.
- Important symbols/configuration: `SECTIONS = [Unit, Service, Socket, Install]`, `parse_unit()`, `merge_units()`, `format_unit()`.
- Dependencies: Plain text unit files via argv.
- Integration role: Build/install-time composition of distro/feature-specific unit snippets.
- Risks: Rejects unknown sections and content outside sections; comments inside sections are treated as normal lines; merge is append-only and can duplicate/conflict directives without semantic validation.
- Study notes: Extras cannot introduce sections missing from base (`Section ... in extra but not in base`).

### `sources/virtualization-containers/libvirt/scripts/meson-dist.py`
- Purpose: Copies a named build artifact into Meson dist root.
- Important symbols/configuration: env vars `MESON_BUILD_ROOT`, `MESON_DIST_ROOT`; argv `file_name`.
- Dependencies: `shutil.copy`, Meson environment.
- Integration role: Small dist hook helper for packaging.
- Risks: No argument/env validation; missing file/env causes exception and build failure.
- Study notes: Single-file, intentionally minimal.

### `sources/virtualization-containers/libvirt/scripts/meson-gen-authors.py`
- Purpose: Emits unique author lines from git history.
- Important symbols/configuration: env `MESON_SOURCE_ROOT`; command `git log --pretty=format:"* %aN <%aE>" | sort -u`.
- Dependencies: Git repo and shell tools.
- Integration role: Build-time generation of AUTHORS-like content.
- Risks: Uses `os.system` (shell-dependent, no error handling), locale/output variability possible.
- Study notes: Changes cwd to source root before running git.

### `sources/virtualization-containers/libvirt/scripts/meson-gen-def.py`
- Purpose: Converts symbol-style input into Windows `.def`-style exports list.
- Important symbols/configuration: regex filters remove comments/control/version lines; prefixes entries with `EXPORTS`.
- Dependencies: Input/output file paths via argv.
- Integration role: Build artifact generation for platform-specific linking/export control.
- Risks: Regex-based parsing may mis-handle unexpected syntax; strips aggressively.
- Study notes: Expects symbol entries ending with `;` and rewrites to indented names.

### `sources/virtualization-containers/libvirt/scripts/meson-gen-sym.py`
- Purpose: Generates combined symbol file from public and private symbol fragments.
- Important symbols/configuration: args `OUTPUT VERSION PUBLIC PRIVATE...`; emits “Private symbols” block and `local: *;`.
- Dependencies: Reads multiple text symbol files.
- Integration role: Build-time symbol visibility/version script composition.
- Risks: No syntax validation of component files; malformed fragments propagate.
- Study notes: Always writes a header warning listing generation origin conceptually.

### `sources/virtualization-containers/libvirt/scripts/meson-install-dirs.py`
- Purpose: Creates install directories (respecting `DESTDIR`).
- Important symbols/configuration: `destdir = os.environ.get('DESTDIR', os.sep)`, `os.makedirs(..., exist_ok=True)`.
- Dependencies: argv directory list.
- Integration role: Install hook for directory scaffolding.
- Risks: Minimal validation; odd paths can still be created as provided.
- Study notes: Strips leading separator from requested dir before joining with `DESTDIR`.

### `sources/virtualization-containers/libvirt/scripts/meson-install-symlink.py`
- Purpose: Creates/replaces a symlink inside install tree.
- Important symbols/configuration: args `dirname target link`; removes existing `link` if present.
- Dependencies: filesystem symlink support and permissions.
- Integration role: Install hook for compatibility/alias links.
- Risks: Blindly deletes existing path named `link` in working dir; no type checks.
- Study notes: Operates after `chdir(workdir)`, so link operations are relative to install subdir.

### `sources/virtualization-containers/libvirt/scripts/meson-install-web.py`
- Purpose: Installs web/doc files from `src:dst` descriptors.
- Important symbols/configuration: per-arg split on `:`, creates destination dir then `shutil.copy`.
- Dependencies: argv descriptors, `DESTDIR`.
- Integration role: Install-time docs/web asset deployment helper.
- Risks: `split(':')` is naive if paths contain `:`; descriptor format errors unhandled.
- Study notes: Destination path is normalized under `DESTDIR` with stripped leading slash.

### `sources/virtualization-containers/libvirt/scripts/meson-python.sh`
- Purpose: Wrapper to run commands under fixed locale env.
- Important symbols/configuration: `LC_ALL= LANG=C LC_CTYPE=en_US.UTF-8`.
- Dependencies: POSIX shell.
- Integration role: Stabilizes Python/script behavior in Meson steps against locale-sensitive output/parsing.
- Risks: Depends on `en_US.UTF-8` availability in environment.
- Study notes: Pass-through execution (`"$@"`), no extra logic.

### `sources/virtualization-containers/libvirt/scripts/meson-timestamp.py`
- Purpose: Prints UTC timestamp for build metadata, reproducible when `SOURCE_DATE_EPOCH` is set.
- Important symbols/configuration: `SOURCE_DATE_EPOCH`, format `'%c %Z'`.
- Dependencies: Python `datetime`.
- Integration role: Reproducible-build support.
- Risks: Locale-dependent `%c` representation may vary across locales despite UTC timezone.
- Study notes: Falls back to current UTC time if epoch not provided.

### `sources/virtualization-containers/libvirt/scripts/meson-warnings.py`
- Purpose: Writes warning flags/strings into a file, one per line.
- Important symbols/configuration: first arg output path; remaining args dumped as lines.
- Dependencies: argv only.
- Integration role: Simple Meson helper for passing computed warning sets downstream.
- Risks: No argument count checks.
- Study notes: Deterministic, trivial transformation.

### `sources/virtualization-containers/libvirt/scripts/meson.build`
- Purpose: Registers script helpers as Meson programs and exposes them as variables.
- Important symbols/configuration: `scripts` list; `sname = name.split('.')[0].underscorify()`; `set_variable('<sname>_prog', find_program(name))`; `subdir('rpcgen')`.
- Dependencies: Meson DSL, listed scripts existing in tree.
- Integration role: Central script discovery for build checks/generators.
- Risks: Missing script file breaks configure; variable names auto-derived, so rename conventions matter.
- Study notes: This file is the index linking all helper scripts into build graph.

### `sources/virtualization-containers/libvirt/scripts/mockable-attribute.py`
- Purpose: Verifies that functions overridden in `*mock.c` are annotated `ATTRIBUTE_MOCKABLE` (or explicitly exempted).
- Important symbols/configuration: maps `noninlined`, `mocked`; scanners `scan_annotations()` and `scan_overrides()`; hardcoded exemptions (`virEventAddTimeout`, `virMockStatRedirect`).
- Dependencies: File list from stdin; regex parsing of C headers and mock sources.
- Integration role: Testability/ABI correctness lint in CI/build checks.
- Risks: Regex heuristics can miss complex C signatures/macros; whitelist maintenance required.
- Study notes: Exits nonzero with per-function diagnostics to stderr for enforcement.

### `sources/virtualization-containers/libvirt/scripts/prohibit-duplicate-header.py`
- Purpose: Lints C/C headers for duplicate `#include` of same `.h` within one file.
- Important symbols/configuration: `check_file()`, regex for `#include <...h>`/`"..."`.
- Dependencies: input files via argv.
- Integration role: Style/cleanliness guard in CI/build checks.
- Risks: Simple parser (line[0] access assumes non-empty line; practical with text files), no conditional-include semantics.
- Study notes: Reports `file:line:header` and final summary message on any violation.

### `sources/virtualization-containers/libvirt/scripts/qemu-replies-tool.py`
- Purpose: Multifunction validator/normalizer/dumper for QEMU capability probe `.replies` files used by tests.
- Important symbols/configuration: core pipeline `qemu_replies_load()` → optional `modify_replies()` → schema validation (`validate_qmp_schema*`) → dump modes (`--dump-all`, `--dump-qmp-query-strings`, `--dump-unprocessed`) or strict compare/regenerate (`--regenerate` / `VIR_TEST_REGENERATE_OUTPUT=1`).
- Dependencies: JSON replies files, optional directory scan via `Path.glob`, argparse flags, expected QMP schema structures.
- Integration role: Protects test fixtures from format drift and ensures libvirt understands QMP schema shape changes.
- Risks: Strict assumptions on known schema keys/meta-types; new QEMU schema fields can fail validation until tool updates. ID renumbering logic assumes sequence reset at `qmp_capabilities`.
- Study notes: `modify_replies()` is intentionally stubbed as in-source customization point for batch fixture edits; most commands mark entries `processed` for selective dumping.

