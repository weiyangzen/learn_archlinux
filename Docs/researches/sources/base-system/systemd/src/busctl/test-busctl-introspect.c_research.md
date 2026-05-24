# Research: sources/base-system/systemd/src/busctl/test-busctl-introspect.c

Source group: `group-008601-d04f2858aaa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/busctl/busctl-introspect.c`

- **Purpose**
  - Implements a strict, callback-driven parser for D-Bus introspection XML.
  - Extracts node paths, interfaces, methods, signals, properties, and selected annotation flags for `busctl`.

- **Important symbols/config**
  - `Context`: parser state (current interface/member fields, callback ops, tokenizer cursor/state).
  - `NODE_DEPTH_MAX` (`16`): hard recursion cap for nested `<node>`.
  - `parse_xml_introspect()`: entrypoint; scans top-level XML and dispatches `<node>` parsing.
  - `parse_xml_node()`: large state machine for `<node>/<interface>/<method>/<signal>/<property>/<arg>`.
  - `parse_xml_annotation()`: maps specific annotations to `SD_BUS_VTABLE_*` flags:
    - `Deprecated`
    - `Method.NoReply`
    - `Property.EmitsChangedSignal` (`const`, `invalidates`, `false`)
  - `context_reset_member()` / `context_reset_interface()`: cleanup between parsed elements.

- **Dependencies**
  - XML tokenizer: `xml_tokenize()` from `xml.h`.
  - Utility/string/path helpers: `path_join`, `strextend`, `in_charset`, `streq_ptr`, cleanup macros.
  - Logging/error style: `log_error_errno`, `SYNTHETIC_ERRNO(...)`.

- **Integration role**
  - Used by `busctl tree` (collect discovered child paths) and `busctl introspect` (collect interface/method/signal/property metadata).
  - Callback contract is via `XMLIntrospectOps` in header.

- **Risks/edge behavior**
  - Parser is intentionally strict: unknown tags/attributes in recognized elements can hard-fail parsing.
  - Unknown annotation *names/values* are mostly ignored, but unknown annotation attributes fail.
  - For invalid `direction` on args, code logs an error but may continue (partial data).
  - Only emits interface/member callbacks at `n_depth == 0`; nested `<node>` recursion is mainly path discovery.
  - Depth >16 fails fast.

- **Study notes**
  - Read as two layered state machines: `parse_xml_node()` and `parse_xml_annotation()`.
  - Trace lifecycle: parse attrs/args -> accumulate member fields/signatures -> invoke callback -> reset member/interface state.

---

## `sources/base-system/systemd/src/busctl/busctl-introspect.h`

- **Purpose**
  - Declares the introspection parser API and callback interface.

- **Important symbols/config**
  - `XMLIntrospectOps`: function pointers:
    - `on_path`, `on_interface`, `on_method`, `on_signal`, `on_property`
  - `parse_xml_introspect(prefix, xml, ops, userdata)`: parser entrypoint.

- **Dependencies**
  - `shared-forward.h` for shared types (`bool`, `uint64_t`, forward declarations).

- **Integration role**
  - Decouples XML parsing from consumers in `busctl.c`, enabling different callback-only views (tree vs member inventory).

- **Risks**
  - Callback implementers must handle duplicate/order semantics and ownership carefully (parser passes borrowed strings during callback call).

- **Study notes**
  - Treat this as the stable contract; parser internals can change without affecting callers if callbacks remain compatible.

---

## `sources/base-system/systemd/src/busctl/busctl.c`

- **Purpose**
  - Main `busctl` CLI implementation: connect to bus, parse options, dispatch verbs (`list`, `tree`, `introspect`, `call`, `emit`, `monitor`, `capture`, `status`, `wait`, property get/set).

- **Important symbols/config**
  - Global `arg_*` options (transport, timeout, JSON mode, monitor limits, verbosity, etc.).
  - `acquire_bus()`: central bus setup (transport selection, monitor mode negotiation, watch-bind, startup).
  - Introspection path:
    - `find_nodes()` + `parse_xml_introspect(... on_path ...)` for tree discovery.
    - `verb_introspect()` + callbacks (`on_interface/method/signal/property`) to build `Member` set.
  - `Member` + `member_hash_ops`: deduplicated representation for parsed members.
  - `format_cmdline()` / `message_append_cmdline()`: output/input conversion between D-Bus message bodies and CLI args.
  - `monitor()` loop: BecomeMonitor, then stream/dump messages until limit/timeout/disconnect.

- **Dependencies**
  - Heavy use of `sd-bus`, `sd-event`, `sd-json`, and many systemd utility modules (`table`, `set`, `strv`, parse/log helpers).
  - Depends on `busctl-introspect.[ch]` for XML introspection parsing.

- **Integration role**
  - User-facing command layer for D-Bus diagnostics and interaction.
  - Bridges protocol-level primitives (`sd_bus_message_*`) with human-readable table/JSON/pcap output.

- **Risks/edge behavior**
  - Strict argument validation avoids malformed bus requests, but complex signatures still rely on runtime parsing correctness.
  - Introspection data and live property values can diverge; lookup during `GetAll` depends on interface/name/signature matching.
  - Monitor/capture behavior is sensitive to timeout/limits and environment (`stdout` TTY check for capture).

- **Study notes**
  - Best reading order:
    1. `parse_argv()` and `VERB(...)` registrations.
    2. `acquire_bus()` and transport/runtime selection.
    3. Introspection flow (`verb_tree`, `verb_introspect`).
    4. Message encode/decode helpers (`message_append_cmdline`, `format_cmdline`).

---

## `sources/base-system/systemd/src/busctl/meson.build`

- **Purpose**
  - Build wiring for `busctl` and parser unit tests.

- **Important symbols/config**
  - `busctl_sources = files('busctl.c')`
  - `busctl_extract_sources = files('busctl-introspect.c')`
  - Registers:
    - public executable `busctl`
    - test target `test-busctl-introspect.c` linked with `busctl` objects

- **Dependencies**
  - Uses shared Meson templates (`executable_template`, `test_template`) defined higher in systemd build.

- **Integration role**
  - Ensures parser implementation is available both in tool and dedicated test binary.

- **Risks**
  - If source split changes, `extract` and test object linkage must stay aligned or tests may silently miss coverage.

- **Study notes**
  - Small but important for understanding why parser code has standalone tests.

---

## `sources/base-system/systemd/src/busctl/test-busctl-introspect.c`

- **Purpose**
  - Unit test for path extraction behavior of `parse_xml_introspect()`.

- **Important symbols/config**
  - Multiple synthetic XML blobs (`xml_root`, `xml_org`, `xml_org_freedesktop`, etc.) modeling a subtree walk.
  - Callback `on_path()` inserts discovered paths into a `Set`.
  - `TEST(introspect_on_path)`:
    - repeatedly parses XML with different prefixes
    - expands expected path list
    - sorts and compares expected vs actual

- **Dependencies**
  - `busctl-introspect.h`, `set`, `strv`, test harness macros (`assert_se`, `DEFINE_TEST_MAIN`).

- **Integration role**
  - Regression coverage for path joining/discovery logic used by `busctl tree`.

- **Risks/gaps**
  - Focuses only on `on_path`; does not validate method/signal/property callback payloads or annotation flag mapping.
  - Limited negative/error-case coverage (malformed XML, unknown attrs, depth overflow).

- **Study notes**
  - Good reference input corpus for parser behavior with nested prefixes and many child nodes (`0..20` fan-out).

