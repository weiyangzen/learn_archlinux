# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/ordered_map.go

Source group: `group-033352-497df3294e9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/adapter.go`
- **Purpose:** Concrete stdlib-backed implementation of `ifaces.Adapter`, including ordered JSON support.
- **Important symbols/config:** `Adapter`, `ErrStdlib`, `sensibleBufferSize` (used by writer), `NewAdapter`, `Marshal`/`Unmarshal`, `OrderedMarshal`/`OrderedUnmarshal`, `NewOrderedMap`, `Redeem`, `Reset`.
- **Dependencies:** `encoding/json`, `ifaces`, `typeutils`, internal writer/lexer/map/pool helpers.
- **Integration role:** Main entrypoint consumers use for generic and ordered JSON handling; connects to object pools via `BorrowAdapter`/`RedeemAdapter`.
- **Risks:** `OrderedMarshal` recursion on nested `ifaces.Ordered` may be expensive for deep trees; error wrapping is minimal; `Reset()` currently no-op (safe but easy to misread as stateful reset).
- **Study notes:** Track how `ifaces.OrderedItems()` iteration semantics affect output determinism and duplicate key behavior.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/doc.go`
- **Purpose:** Package-level documentation declaring this package as a stdlib JSON adapter for `ifaces.Adapter`.
- **Important symbols/config:** Only package comment.
- **Dependencies:** None beyond package declaration.
- **Integration role:** Clarifies package intent for godoc and vendored readers.
- **Risks:** No behavioral content.
- **Study notes:** None; reference only.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/lexer.go`
- **Purpose:** Lightweight token lexer (`jlexer`) over `encoding/json.Decoder` to support custom ordered-object parsing.
- **Important symbols/config:** `token` + `tokenKind`, sentinel tokens (`invalidToken`, `eofToken`, `undefToken`), `jlexer` methods (`PeekToken`, `NextToken`, `Delim`, `Number`, etc.), `bytesReader`.
- **Dependencies:** `encoding/json`, `io`, `strconv`, `math`, `errors`, `fmt`, `conv.IsFloat64AJSONInteger`.
- **Integration role:** Feeds `ordered_map.go` parser with lookahead and typed token access; central for `OrderedUnmarshalJSON`.
- **Risks:** Number parsing may lose precision (`ParseFloat` path); decoder not configured with `UseNumber`, so large integers may degrade; commas/colons intentionally elided, so parser logic must rely on delimiters carefully.
- **Study notes:** Verify behavior on huge numeric literals, malformed nesting, and EOF-mid-structure cases.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/ordered_map.go`
- **Purpose:** Ordered JSON object representation (`MapSlice`) and custom marshal/unmarshal preserving key order.
- **Important symbols/config:** `MapSlice`, `MapItem`, `OrderedItems`, `SetOrderedItems`, `OrderedMarshalJSON`, `OrderedUnmarshalJSON`, recursive `asInterface`.
- **Dependencies:** `encoding/json`, `fmt`, `iter`, `ifaces`, internal `jwriter`/`jlexer` pools.
- **Integration role:** Core ordered-object abstraction used by adapter APIs and nested-object decoding.
- **Risks:** Duplicate keys are retained as repeated `MapItem`s during unmarshal; update-mode in `SetOrderedItems` only updates first matching key index map entry and appends new keys; recursive descent may grow stack for deeply nested JSON.
- **Study notes:** Confirm expected semantics for duplicate keys and mutation/update ordering across repeated `SetOrderedItems` calls.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/pool.go`
- **Purpose:** `sync.Pool`-based reuse for adapters, writers, lexers, and byte readers.
- **Important symbols/config:** `adaptersPool`, `writersPool`, `lexersPool`, `readersPool`, global pool vars, `BorrowAdapter*`/`RedeemAdapter*`.
- **Dependencies:** `sync`, `encoding/json`, `ifaces`.
- **Integration role:** Allocation reduction across frequent marshal/unmarshal paths; bridges concrete adapter and interface form.
- **Risks:** Pooled objects must not escape concurrent reuse; `RedeemAdapterIface` silently ignores non-`*Adapter` implementations.
- **Study notes:** Check callsites for strict borrow/redeem pairing and no post-redeem usage.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/register.go`
- **Purpose:** Registers this adapter with a dispatcher/registry for all capabilities.
- **Important symbols/config:** `Register`, `support` (always `true`), registry entry uses reflected `Who` name.
- **Dependencies:** `fmt`, `reflect`, `ifaces`.
- **Integration role:** Enables runtime adapter discovery/selection.
- **Risks:** Capability gating is unconditional; if multiple adapters register similarly broad support, selection policy must be handled elsewhere.
- **Study notes:** Inspect registrar conflict-resolution and precedence rules outside this file.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/stdlib/json/writer.go`
- **Purpose:** Buffered JSON writer utility (`jwriter`) with incremental error capture and escaped string emission.
- **Important symbols/config:** `jwriter`, `newJWriter` prealloc using `sensibleBufferSize`, `Raw*` methods, `String`, `BuildBytes`, `quoteReplacer`.
- **Dependencies:** `bytes`, `encoding/json`, `strings`.
- **Integration role:** Used by ordered marshalling paths (`MapSlice` and `Adapter.OrderedMarshal`) to construct JSON efficiently.
- **Risks:** Manual escaping path (`quoteReplacer` + `HTMLEscape`) must stay consistent with JSON rules; any missed escape logic could corrupt output.
- **Study notes:** Add focused tests for edge-case strings (control chars, unicode separators, backslashes, quotes).

