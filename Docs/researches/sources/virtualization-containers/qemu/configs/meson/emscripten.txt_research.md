# Research: sources/virtualization-containers/qemu/configs/meson/emscripten.txt

Source group: `group-036138-6dd0878b0187`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/configs/meson/emscripten.txt`

**Purpose**
- Meson option preset for Emscripten builds, forcing thread-enabled compile/link behavior and a WASM runtime feature set.

**Important symbols/configuration**
- Compile flags: `c_args`, `cpp_args`, `objc_args` all include `-pthread`.
- Link flags (`c_link_args`, `cpp_link_args`) include:
  - Concurrency/runtime: `-pthread`, `-sPROXY_TO_PTHREAD=1`
  - Async transform: `-sASYNCIFY=1`, `-sASYNCIFY_IMPORTS=ffi_call_js`
  - FS/runtime growth: `-sFORCE_FILESYSTEM`, `-sALLOW_TABLE_GROWTH`
  - Memory/ABI: `-sTOTAL_MEMORY=2GB`, `-sWASM_BIGINT`
  - Module/output: `-sEXPORT_ES6=1`
  - Runtime API exposure: `-sEXPORTED_RUNTIME_METHODS=addFunction,removeFunction,TTY,FS`
- Inline comment documents a key constraint: `PROXY_TO_PTHREAD` requires `-pthread` even at configure time.

**Dependencies**
- Depends on Emscripten toolchain understanding `-s...` settings.
- Depends on pthread-capable WASM/browser/runtime environment due to `-pthread` and proxy-to-pthread model.
- JS/WASM interop dependency implied by `ffi_call_js` asyncify import and exported runtime methods.

**Integration role**
- Acts as a centralized Meson config fragment so all C/C++ link products in this target inherit identical Emscripten runtime semantics.
- Aligns compile-time and link-time thread settings to avoid configure/build mismatches.

**Risks**
- High coupling to Emscripten flag surface; toolchain upgrades may rename/deprecate flags.
- `2GB` memory target can increase runtime constraints/failure risk on limited environments.
- `ASYNCIFY` and thread proxying can add size/perf overhead and debugging complexity.
- Exporting runtime methods broadens JS-facing API surface.

**Study notes**
- Validate which flags are strictly required today vs legacy compatibility.
- Confirm `ffi_call_js` call paths and whether asyncify scope can be narrowed.
- Track Emscripten release notes for memory/thread flag compatibility.

---

## `sources/virtualization-containers/qemu/configs/meson/windows.txt`

**Purpose**
- Minimal Meson preset for Windows-specific defaults while leaving command-line override flexibility.

**Important symbols/configuration**
- `[built-in options]`:
  - `bindir = ''` (empty binary install directory override).
- `[project options]`:
  - `qemu_suffix = ''` (no extra executable naming suffix by default).
- Header comment explicitly states defaults are target-specific and overridable.

**Dependencies**
- Depends on Meson option resolution behavior and project-defined `qemu_suffix` option.
- No external toolchain flags defined here; this file is policy/defaults, not compiler tuning.

**Integration role**
- Provides Windows baseline install/naming behavior with low opinionation.
- Keeps packaging/build scripts deterministic unless caller overrides.

**Risks**
- Empty-string defaults can be fragile if downstream packaging expects non-empty `bindir` or suffix conventions.
- Behavior depends on how the wider build scripts interpret empty values.

**Study notes**
- Check where `qemu_suffix` is consumed to confirm empty string is intentional across all artifacts.
- Verify install path outcomes in packaging CI for Windows targets.

