# Research: sources/base-system/curl/src/var.h

Source group: `group-001371-2983a935fccb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/src/var.c`

**Purpose**
- Implements curl tool variable lifecycle: define/import variables (`--variable`), store them, expand `{{name}}` references, and apply inline transforms (`:trim`, `:json`, `:url`, `:b64`, `:64dec`).

**Important symbols / configuration**
- `MAX_EXPAND_CONTENT` (10,000,000): hard cap for dynamic buffers during expansion/transform.
- `MAX_VAR_LEN` (128): max variable-name length.
- `varcleanup()`: frees `global->variables` list and variable payloads.
- `varcontent(name,nlen)`: linear lookup in variable list.
- `varfunc(...)`: parses and applies colon-separated functions left-to-right.
- `varexpand(line,out,replaced)`: scans `{{...}}`, supports escaped `\{{`, validates names, expands values, optionally transforms.
- `addvariable(...)`: prepends new `tool_var` node to global list (does not remove old same-name entries).
- `setvariable(input)`: parses assignment/import syntax, supports:
  - `%NAME` import from environment (with fail behavior if missing and no fallback),
  - optional byte range `[start-end]`,
  - `@file` / `@-` (stdin) loading,
  - `=literal` inline content.

**Dependencies**
- Internal tool headers: `tool_cfgable.h`, `tool_getparam.h`, `tool_msgs.h`, `tool_paramhlp.h`, `tool_writeout_json.h`.
- Curl utility/runtime helpers: `curlx_dyn_*`, `curlx_memdup0`, `curlx_base64_*`, `curl_easy_escape`, `file2memory_range`, `curlx_str_*`, `curlx_fopen/fclose`.
- Global state: `global->variables` (shared tool config object).

**Integration role**
- Sits between CLI parsing and request/output generation: values are ingested once (`setvariable`) and later interpolated (`varexpand`) into user-provided strings (likely headers/data/write-out templates).
- Error/warn behavior is mixed strict/permissive: malformed variable syntax often warns and skips, while expansion/IO/memory failures can return hard errors.

**Risks / edge cases**
- Overwrite behavior is logical, not physical: same-name variables accumulate in list; newest wins by lookup order, but old entries remain until cleanup (memory growth if repeatedly overwritten).
- `64dec` transform is non-fatal for decode failure and inserts literal `"[64dec-fail]"`, which may hide upstream data issues.
- Null-byte guard during expansion raises `PARAM_EXPAND_ERROR`; binary variable data is therefore unsafe for text interpolation paths.
- Expansion “suffix” append only occurs when at least one replacement happened (`added`), so `out` is freed and caller must handle unchanged case via `replaced=false`.
- Linear lookup (`varcontent`) is O(n); acceptable for small sets, potential scaling issue with many variables.

**Study notes**
- Function-chain parser is simple and delimiter-driven (`:` and `}`), no escaping within function list.
- `setvariable` range parsing is shared across file/literal/env imports and applied before storage.
- Memory ownership is explicit via `contalloc`; read paths allocate, literal paths borrow until duplicated in `addvariable` unless preallocated content is passed through.

---

### `sources/base-system/curl/src/var.h`

**Purpose**
- Declares variable data structure and public API for variable set/expand/cleanup in curl tool code.

**Important symbols / configuration**
- `struct tool_var`:
  - `next` singly linked list pointer.
  - `content` + `clen` for possibly non-null-terminated/binary-aware payload.
  - `name[1]` flexible-tail allocation idiom (actual size allocated in creator).
- API:
  - `ParameterError setvariable(const char *input);`
  - `ParameterError varexpand(const char *line, struct dynbuf *out, bool *replaced);`
  - `void varcleanup(void);`

**Dependencies**
- `tool_getparam.h` for `ParameterError` and related parser/error contracts.

**Integration role**
- Provides the stable interface consumed by argument parsing and any component needing template expansion.
- Encapsulates storage internals enough to allow future replacement (e.g., hash map) without changing callers.

**Risks / study notes**
- Header exposes storage struct, so internal representation is not fully private despite comments in `var.c`.
- `name[1]` pattern is legacy C style; callers must never stack/clone this struct by value.

