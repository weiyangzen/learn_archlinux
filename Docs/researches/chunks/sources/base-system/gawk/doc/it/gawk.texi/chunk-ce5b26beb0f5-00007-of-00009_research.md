# Chunk Research Report

- Source: `sources/base-system/gawk/doc/it/gawk.texi`
- Chunk id: `chunk-ce5b26beb0f5-00007-of-00009`
- Byte range: `1572864-1835008`
- Scope: only content visible in this chunk.

## 1) Chunk coverage summary

This chunk is primarily the Italian manual material for the **gawk dynamic extension API** (`gawkapi.h`) and example extension usage, then transitions into historical appendices and the beginning of installation/distribution appendices.

Major visible blocks:
- extension API: allocation, value construction, registration, I/O parser/wrapper hooks, symbol table access, array manipulation, redirection access, API version variables;
- extension boilerplate (`dl_load_func`, `plugin_is_GPL_compatible`, `func_table`, etc.);
- example extension walkthroughs (`filefuncs`, `fnmatch`, `fork`, `inplace`, `intdiv`, `ord/chr`, `readdir`, `rwarray`, `readfile`, `time`, `testext`);
- summary of extension chapter;
- language history and standards evolution notes;
- start of install chapter (`Scaricare`, `Scompattazione`, beginning of distribution contents listing).

The chunk starts and ends inside larger sections, so it has unresolved edges on both sides.

## 2) Visible APIs, data structures, config/data contracts

## 2.1 Memory and value-construction API surfaces

Visible API entries include:
- `void *gawk_malloc(size_t size);`
- `void *gawk_calloc(size_t nmemb, size_t size);`
- `void *gawk_realloc(void *ptr, size_t size);`
- `void gawk_free(void *ptr);`
- macros: `emalloc`, `ezalloc`, `erealloc`.

MPFR/GMP helper allocators (explicitly marked obsolete in text):
- `void *get_mpfr_ptr();`
- `void *get_mpz_ptr();`

Visible constructor helpers:
- `make_const_string`, `make_malloced_string`, `make_null_string`
- `make_number`, `make_number_mpz`, `make_number_mpfr`
- `make_const_user_input`, `make_malloced_user_input`
- `make_const_regex`, `make_malloced_regex`
- `make_bool`

Data model details visible:
- values are represented via `awk_value_t` + `val_type` discriminator;
- string payloads are pointer+length (binary-safe, supports embedded NUL bytes);
- special categories discussed here include `strnum`, strong `regexp`, scalar cookies and value cookies.

## 2.2 Registration, lifecycle and diagnostics APIs

Extension function registration and metadata:
- `awk_ext_func_t` fields documented in chunk: function name, callback pointer, `max_expected_args`, `min_required_args`, `suppress_lint`, `data`.
- `awk_bool_t add_ext_func(const char *name_space, awk_ext_func_t *func);`

Exit/lifecycle hooks:
- `void awk_atexit(void (*funcp)(void *data, int exit_status), void *arg0);`
- callback execution order is LIFO.

Version exposure:
- `void register_ext_version(const char *version);`
- text states gawk does not copy this string; extension should keep it stable.

Diagnostics APIs:
- `fatal`, `nonfatal`, `warning`, `lintwarn` (`printf`-like, extension id required).

`ERRNO` APIs:
- `update_ERRNO_int(int errno_val);`
- `update_ERRNO_string(const char *string);`
- `unset_ERRNO(void);`

## 2.3 Input/output/two-way hook extension points

Input parser hook interfaces and structures:
- user callback pattern `XXX_can_take_file(...)` + `XXX_take_control_of(...)`;
- `awk_input_parser_t` fields: `name`, callback pointers, `next`;
- `awk_input_buf_t` fields shown: `name`, `fd`, `opaque`, `get_record`, `read_func`, `close_func`, `sbuf`;
- record callback contract includes `out`, `errcode`, `rt_start/rt_len`, optional `field_width`;
- registration API: `register_input_parser(awk_input_parser_t *input_parser);`.

Field-width override structures are visible:
- `awk_fieldwidth_info_t` with `use_chars`, `nf`, and per-field `skip/len` descriptors.

Output wrapper interfaces:
- `awk_output_wrapper_t` fields: `name`, `can_take_file`, `take_control_of`, `next`;
- `awk_output_buf_t` fields: `name`, `mode`, `FILE *fp`, `redirected`, `opaque`, `gawk_fwrite`, `gawk_fflush`, `gawk_ferror`, `gawk_fclose`;
- registration API: `register_output_wrapper(awk_output_wrapper_t *output_wrapper);`.

Two-way processor interfaces:
- `awk_two_way_processor_t` fields: `name`, `can_take_two_way`, `take_control_of`, `next`;
- registration API: `register_two_way_processor(awk_two_way_processor_t *two_way_processor);`.

## 2.4 Argument/symbol/hidden-value/array APIs

Arguments:
- `get_argument(size_t count, awk_valtype_t desired, awk_value_t *result);`
- `set_argument(size_t count, awk_array_t array);`

Symbol-table APIs by name:
- `sym_lookup`, `sym_lookup_ns`
- `sym_update`, `sym_update_ns`

Symbol-table APIs by scalar cookie:
- `sym_lookup_scalar`
- `sym_update_scalar`

Hidden reusable values:
- `create_value(awk_value_t *value, awk_value_cookie_t *result);`
- `release_value(awk_value_cookie_t vc);`

Arrays and flattened arrays:
- opaque array handle `awk_array_t`;
- `awk_element_t` includes `flags` (`AWK_ELEMENT_DELETE` visible), `index`, `value`;
- `awk_flat_array_t` includes `count` and flattened `elements[]`;
- APIs: `get_element_count`, `get_array_element`, `set_array_element`, `set_array_element_by_elem`, `del_array_element`, `create_array`, `clear_array`, `destroy_array`, `flatten_array_typed`, `flatten_array`, `release_flattened_array`.

Important in-chunk array creation constraints:
- newly created arrays should be inserted into symbol table before being populated;
- after `sym_update`/subarray insertion, extension must refresh/reuse returned cookie from the value.

## 2.5 Redirection API and API-state variables

Redirection query/open API:
- `get_file(name, name_len, filetype, fd, ibufp, obufp)`.

Visible `filetype` values:
- `">"`, `">>"`, `"<"`, `"|>"`, `"|<"`, `"|&"`.

Semantics in chunk:
- can retrieve current input file when name/name_len absent;
- may open if not already open;
- returns pointers for input/output buffers depending on redirection type;
- passing a file descriptor is supported for file/socket scenarios, but not for pipes.

API version variables/macros visible:
- compile-time major/minor macros and enum constants;
- runtime: `api->major_version`, `api->minor_version`.

GMP/MPFR version fields:
- `api->gmp_major_version`, `api->gmp_minor_version`, `api->mpfr_major_version`, `api->mpfr_minor_version`;
- documented as zero when gawk lacks MPFR support;
- `check_mpfr_version(extension)` referenced.

Runtime option-state booleans exposed via API:
- `do_csv`, `do_debug`, `do_lint`, `do_mpfr`, `do_profile`, `do_sandbox`, `do_traditional`.

## 2.6 Extension boilerplate data contract

Visible expected globals/pattern:
- `int plugin_is_GPL_compatible;`
- `static gawk_api_t *const api;`
- `static awk_ext_id_t ext_id;`
- `static const char *ext_version;`
- `static awk_ext_func_t func_table[];`
- optional init function pointer `init_func`;
- `dl_load_func(func_table, name, "namespace")` bootstrap.

Visible documented `dl_load_func` flow:
1. API version check;
2. MPFR/GMP version check;
3. register functions from `func_table`;
4. run init function if present;
5. register extension version string if present.

## 3) Control flow and behavioral logic visible in chunk

Extension interaction model (as documented here):
1. gawk loads extension;
2. extension registers callable functions and optional hook processors;
3. awk code invokes extension functions;
4. extension gets arguments via `get_argument`, resolves/updates globals via symbol APIs;
5. extension returns values via constructor helpers, transferring memory ownership according to API contract;
6. optional teardown through `awk_atexit` and explicit resource-release APIs.

I/O hook selection flow:
- gawk probes handlers with `can_take_*`;
- selected handler receives control via `take_control_of`;
- handler fills callback pointers/opaque state;
- gawk drives callback lifecycle (`get_record`/stdio wrappers/close).

Array flatten/delete flow (documented example):
- flatten array with typed request;
- iterate in C over `elements[]`;
- set `AWK_ELEMENT_DELETE` flag where needed;
- call `release_flattened_array` to commit deletions and free temporary flattened view.

`stat()` extension example flow:
- validate args;
- choose `lstat` by default, switch to `stat` if third arg requests follow behavior;
- clear target array;
- populate many keys from `struct stat` and optional platform/filetype-dependent keys;
- propagate failures through `ERRNO` + numeric return code.

## 4) Dependencies surfaced in this chunk

Primary dependencies referenced:
- `gawkapi.h` (API contract source);
- C runtime/stdio and POSIX/system calls in examples (`chdir`, `stat/lstat`, `fstat`, `open/close`, `fork/wait/waitpid`, etc.);
- optional MPFR/GMP runtime and headers;
- dynamic extension loading support (documented at a manual level);
- build/runtime environment variables and search paths (`AWKLIBPATH` discussed here for locating extensions).

Additional external ecosystem references in this chunk’s narrative:
- `gawkextlib` project;
- optional libraries for external extension ecosystems (e.g., JSON/XML stacks in that project section).

## 5) Risks and sharp edges documented or implied

Memory/ownership risks:
- mixing non-API allocators with gawk-owned memory is explicitly unsafe;
- extension must release hidden values/flattened arrays correctly to avoid leaks;
- stale cookies after array insertion/update can cause misuse (chunk explicitly warns to refresh cookie).

Type and conversion risks:
- wrong `desired` type in getters leads to `false` and requires type-aware handling;
- scalar conversion rules (string/number) can surprise callers if assumptions are wrong.

Hook lifecycle risks:
- custom input/output/two-way handlers must maintain strict callback contracts (`fd`, `FILE*`, close semantics, RT/field-width memory lifetime);
- incorrect callback behavior can corrupt I/O flow or leak resources.

Compatibility/version risks:
- extension may compile against one API version and load against another;
- MPFR/GMP build/runtime mismatches can fail fast;
- API v1 vs current API binary incompatibility is explicitly noted.

Operational risks from examples:
- platform-dependent `stat` fields and device metadata require defensive checks;
- changing predefined/special symbols is restricted (except documented exceptions like `PROCINFO`).

## 6) Unresolved cross-chunk references and boundaries

Leading-edge dependency (from prior chunk):
- chunk starts mid-discussion of type/value-cookie concepts; earlier definitions/context are outside this range.

Internal references that require other chunks/sections for full closure:
- many `@pxref` links point to sections outside this chunk (namespaces, predefined vars, regex/type chapters, etc.);
- details for some sample extensions are summarized here but full source-level walkthrough spans other ranges/files.

Trailing-edge dependency (to next chunk):
- installation appendix starts and is truncated in the distribution contents list (`support/*` entry begins but does not finish);
- later install subsections (`Installazione Unix`, `Installazione non-Unix`, bug reporting, etc.) are outside this chunk.

## 7) Notes for per-file merge stage

This chunk contributes:
- the densest part of extension API surface documentation and lifecycle semantics;
- concrete data-structure contracts for parser/wrapper/array/value mechanics;
- compatibility/version governance notes;
- start of appendices (history + installation) with partial trailing content.

