# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/catmsg/varint.go

Source group: `group-037662-a699d42773d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/catmsg/catmsg.go`

- **Purpose**
  - Defines core message model and built-in message types for localized catalog strings: compile-time encoding + runtime handler dispatch.
  - Provides `Message` interface and default implementations (`FirstOf`, `Var`, `Raw`, `String`, `Affix`).

- **Important symbols / config**
  - `Handle`, `Handler`, `Register(name, handler)`:
    - Global registry for message type handlers; uses package-global `names`, `handlers`, `mutex`.
  - Internal fixed handles (`msgVars`, `msgFirst`, `msgRaw`, `msgString`, `msgAffix`) must stay in fixed positions.
  - `Compile(tag, macros, m)`:
    - Compiles message tree to encoded string.
    - Prepends variable block (`msgVars`) when needed.
    - Uses `stripPrefix` optimization to remove single-item `FirstOf` wrapper overhead.
  - Errors:
    - `ErrIncomplete` (possible missing match path).
    - `ErrNoMatch` (runtime no selected translation).
    - Internal `errIsVar` for guard behavior when `Var` appears standalone.

- **Dependencies**
  - Standard: `errors`, `fmt`, `strconv`, `strings`, `sync`.
  - External: `golang.org/x/text/language`.
  - Relies on `Encoder`/`Decoder` APIs from `codec.go`.

- **Integration role**
  - Core compile/evaluate contract used by higher-level catalog/message packages.
  - `String` parser bridges `${name}` placeholders to encoded substitutions; plural/macro-like flows are layered through substitution handlers.

- **Risks / edge cases**
  - `Register` panics on duplicate handler names.
  - Handler table size assumptions (`numInternal`) + fixed constants are fragile if internals drift.
  - `String.Compile` has graceful fallback markers (`$!(MISSINGBRACE)`, `$!(BADNUM)`) but still returns error; mixed “best effort + error” semantics can be subtle.
  - `Var` behavior intentionally returns error when standalone, which is easy to misuse without understanding sequence semantics.

- **Study notes**
  - Read this file with `codec.go` together; compile-time control flow (`Encode*`) maps directly to handler execution patterns in `init()`.
  - The built-in handlers show the binary protocol shape better than comments alone.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/catmsg/codec.go`

- **Purpose**
  - Implements binary-ish string codec for messages:
    - `Encoder` serializes message trees.
    - `Decoder` deserializes and executes them against a `Renderer`.
  - Defines extension interfaces `Renderer` and `Dictionary` (for macros).

- **Important symbols / config**
  - `Encoder` fields:
    - `root`/`parent` for scope + variable heap.
    - `buf` for encoded bytes.
    - `vars` scoped lookup table (`keyVal` with offsets into root buffer).
    - `inBody` invariant: first encode call must be `EncodeMessageType`.
  - `EncodeMessage`, `flushTo`, `stripPrefix`:
    - Message framing via varint length prefixes, with single-element sequence optimization.
  - `addVar`:
    - Detects duplicate vars in parent scope.
    - Encodes fallback to variable name when message is incomplete/empty.
  - Substitution opcodes:
    - `substituteVar`, `substituteMacro`, `substituteError`.
  - `Decoder.Execute` / `executeMessage`:
    - Dispatches through global `handlers` registry.
    - Unknown handler renders diagnostic placeholder and records error.
  - Macro handling:
    - `macroArg` supports only single argument mapping (`TODO` notes arity limits).

- **Dependencies**
  - Standard: `errors`, `fmt`.
  - External: `golang.org/x/text/language`.
  - Uses varint helpers from `varint.go` and handler globals from `catmsg.go`.

- **Integration role**
  - Runtime engine connecting catalog entries to formatter behavior (`Render`, `Arg`).
  - Enables variable scoping, macro lookup, and deferred argument-sensitive selection at render time.

- **Risks / edge cases**
  - Several decode paths assume trusted encoded data:
    - `DecodeString` and size-based slicing can panic on malformed/truncated input.
    - `SkipMessage`/offset slicing similarly trust lengths.
  - `ExecuteSubstitution` default branch panics on invalid substitution opcode.
  - Global handler lookup is mutex-protected but still runtime-mutable via `Register`; extension code can affect global process behavior.
  - Macro support is intentionally limited (single argument), potential mismatch with richer macro expectations.

- **Study notes**
  - Key invariant: every `Compile` implementation must call `EncodeMessageType` first.
  - Error model is “record error + attempt best-effort rendering”; callers should inspect returned error even when output exists.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/catmsg/varint.go`

- **Purpose**
  - Provides varint encode/decode primitives (including string-based decoder) for catmsg’s compact message format.

- **Important symbols / config**
  - `maxVarintBytes = 10` for `uint64`.
  - `encodeUint(buf, x)` emits continuation-bit varints.
  - `decodeUintString(s)` and `decodeUint(b)` parse varints and return `(value, bytesConsumed, error)`.
  - Errors:
    - `errIllegalVarint` for truncated input.
    - `errVarintTooLarge` for overflow-length encodings.

- **Dependencies**
  - Standard `errors` only.

- **Integration role**
  - Foundational wire-format utility used by both encoder and decoder in `codec.go` and top-level compile path in `catmsg.go`.

- **Risks / edge cases**
  - Decoders are safe in isolation (return errors), but downstream callers sometimes slice data without additional bounds checks, so malformed input can still trigger panics outside this file.
  - Any protocol change in varint behavior would break compatibility across all message encoding/decoding.

- **Study notes**
  - This file is intentionally minimal; correctness here is critical because all message framing and string lengths depend on it.

