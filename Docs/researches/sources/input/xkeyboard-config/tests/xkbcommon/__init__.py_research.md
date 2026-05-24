# Research: sources/input/xkeyboard-config/tests/xkbcommon/__init__.py

Source group: `group-022873-327d2b40f3b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/tests/xkbcommon/__init__.py`

**Purpose**
- Python `ctypes` bridge around `libxkbcommon` used by tests to compile keymaps, create state, process key events, and expose a higher-level test-friendly API (`ForeignKeymap`, `ForeignState`, `State`, `Result`).

**Important symbols / configuration**
- FFI types and opaque structs: `xkb_context`, `xkb_rule_names`, `xkb_keymap`, `xkb_state`, pointer aliases.
- Constants/flags: `XKB_CONTEXT_NO_DEFAULT_INCLUDES`, `XKB_CONTEXT_NO_ENVIRONMENT_NAMES`, `XKB_KEYMAP_FORMAT_TEXT_V1`, `XKB_STATE_MODS_EFFECTIVE`, etc.
- Modifier model: `ModifierMask` (`IntFlag`) plus aliases (`Shift`, `Mod1`, ...).
- Library loading: `XKBCOMMON_LIB_PATH` env override, else `find_library("xkbcommon")`.
- Core flow APIs: `load_keymap()`, `new_state()`, `process_key_event()`, `keymap_as_string()`, `has_vmod_queries()`.

**Dependencies**
- Runtime native deps: `libxkbcommon`, `libc` (for `free`).
- Python deps: stdlib only (`ctypes`, `dataclasses`, `enum`, `functools`, `pathlib`, `typing`).

**Integration role**
- Acts as shared test utility for xkeyboard-config/xkbcommon behavior checks: keymap compilation from RMLVO, key-level/group-level symbol extraction, and simulated key press/release state transitions with modifier/LED introspection.

**Risks / correctness gaps**
- `ForeignKeymap.__enter__()` does not pass `rules=self.rules` to `load_keymap()`; `rules` input is silently ignored.
- Several used C functions are called without explicit `argtypes/restype` (e.g., `xkb_context_include_path_append`, unref/update/utf8 helpers), which weakens ABI safety in `ctypes`.
- Type hints are inconsistent in places (`xkb_keymap_mod_get_index` annotated `-> str` but returns numeric index type).
- `xkb_state_key_get_utf8()` uses fixed 8-byte buffer; multi-byte output may truncate and raise.
- TODOs indicate incomplete semantic coverage: multiple keysyms, compose handling, ignoring return value of `xkb_state_update_key`.
- Error string typo (`"Cannot load libxbcommon"`) may hinder diagnostics.

**Study notes**
- Good example of manual memory ownership in `ctypes`: `allocated_c_char_p` + `libc.free()` in `keymap_as_string()`.
- Context-manager wrappers (`ForeignKeymap`/`ForeignState`) are central to avoiding foreign object leaks in tests.
- `Result.layout`/`level` are reported as 1-based (`+1`), while low-level APIs are 0-based; keep this in mind when comparing raw xkb values.

