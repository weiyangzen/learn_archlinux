# Research: sources/graphics/mesa/src/freedreno/tests/check_xml_includes.awk

Source group: `group-020947-302f3e6e0f45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/tests/check_xml_includes.awk`

**Purpose**
- Enforces a policy in freedreno: direct `*.xml.h` includes are forbidden except for a strict allowlist of wrapper/low-level headers.

**Important symbols / configuration**
- `allowed[...]`: hardcoded allowlist of paths under `src/freedreno/...` permitted to include XML headers directly.
- `errors`: global counter used for final exit status.
- `FNR == 1` block:
  - Rejects stdin input (`FILENAME == "-"`).
  - Normalizes `relpath` to start at `src/freedreno/` when possible.
  - Uses `nextfile` to skip scanning allowlisted files entirely.
- Match rule: `/include[[:space:]]+"[^"]*\.xml\.h"/`
  - Flags direct quoted includes of XML headers and prints remediation guidance.
- `END` block:
  - Exits `1` with summary if violations exist; otherwise prints `No errors found` and exits `0`.

**Dependencies**
- Requires an `awk` implementation with `nextfile` support.
- Consumes file list from caller; does not discover files itself.

**Integration role**
- Core policy-check engine invoked by the Python test driver.
- Produces CI-friendly output and nonzero exit on violations.

**Risks / limitations**
- Only matches quoted includes (`"..."`), not angle-bracket includes (`<...>`).
- Regex can match commented text that looks like an include.
- Allowlist is path-string exact; refactors/renames can silently break intended exemptions.
- `nextfile` portability may vary across minimal awk variants.

**Study notes**
- This is a lightweight lint gate aimed at include hygiene and layering control.
- Wrapper-header guidance is explicit (`fd6_hw.h` or another approved wrapper), signaling architectural intent.

---

### `sources/graphics/mesa/src/freedreno/tests/check_xml_includes.py`

**Purpose**
- Test harness that discovers relevant freedreno/gallium source files and runs the AWK policy check over them.

**Important symbols / configuration**
- `os.chdir(os.path.dirname(__file__) + "/../../..")`: anchors execution at mesa source root.
- `SKIP_RETURN_CODE = 77`: standard “skip test” code for Meson/CI.
- `shutil.which("awk")`: skips gracefully if awk is unavailable.
- `files`: glob set over:
  - `src/freedreno/**/*.[ch]`
  - `src/freedreno/**/*.cc`
  - `src/gallium/drivers/freedreno/**/*.[ch]`
  - `src/gallium/drivers/freedreno/**/*.cc`
- `subprocess.run(["awk", "-f", ...] + sorted(files))`: deterministic file order.
- `sys.exit(result.returncode)`: forwards AWK result directly.

**Dependencies**
- Python stdlib: `subprocess`, `glob`, `sys`, `os`, `shutil`.
- External runtime dependency: `awk`.
- Depends on the companion script `src/freedreno/tests/check_xml_includes.awk`.

**Integration role**
- Provides build-system-friendly test entrypoint that can be wired into Meson/CI.
- Acts as orchestration layer; policy logic remains centralized in AWK.

**Risks / limitations**
- If glob patterns miss extensions/languages, violations in those files go unchecked.
- Behavior assumes repository layout relative to this script remains stable.
- No output post-processing; any awk stderr/stdout formatting changes propagate directly to CI logs.

**Study notes**
- Clean separation: Python for file discovery + environment handling, AWK for line-level policy checks.
- Sorting file list helps reproducibility across platforms/filesystems.

