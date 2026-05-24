# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/yaml/stream_reader.go

Source group: `group-029358-ccd81062e753`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/yaml/decoder.go`

- **Purpose**
  - Provides Kubernetes/apimachinery YAML/JSON decoding utilities for both single payloads and multi-document streams.
  - Normalizes behavior across YAML and JSON inputs, including fallback detection and stream framing.

- **Important symbols / configuration**
  - `Unmarshal`, `UnmarshalStrict`: Wrapper around `sigs.k8s.io/yaml` with `json.Decoder.UseNumber()` and post-conversion via `jsonutil.Convert*Numbers` for `map/slice/interface` targets.
  - `ToJSON`: Fast-path returns input unchanged when buffer looks like JSON (`IsJSONBuffer`), otherwise `yaml.YAMLToJSON`.
  - `YAMLToJSONDecoder`: Reads one YAML document at a time via `Reader`/`YAMLReader`, unmarshals into target, tracks `InputOffset`.
  - `YAMLDecoder` + `splitYAMLDocument`: `io.ReadCloser` chunker for YAML docs split on `\n---`, with scanner max token size `5 MiB`.
  - `YAMLOrJSONDecoder`: Ambiguity-resolving stream decoder. Starts as JSON when `GuessJSONStream` says “might be JSON”, can switch once to YAML on early JSON failure; tracks consumed byte counts separately (`jsonConsumed`, `yamlConsumed`).
  - Error wrappers: `JSONSyntaxError` (offset-preserving), `YAMLSyntaxError`.
  - `YAMLReader` / `LineReader`: Line-based doc reader; validates separator lines (`---` only followed by whitespace/comment).
  - Detection helpers: `GuessJSONStream`, `IsJSONBuffer`, `hasPrefix`, `jsonPrefix = "{"`.

- **Dependencies**
  - Stdlib: `bufio`, `bytes`, `encoding/json`, `io`, `unicode`, `utf8`, etc.
  - External:
    - `sigs.k8s.io/yaml` for YAML decode/convert.
    - `k8s.io/apimachinery/pkg/util/json` for numeric normalization.
    - Local `StreamReader` (from `stream_reader.go`) for rewind/consume probing logic.

- **Integration role**
  - Core adapter used where Kubernetes-style config/manifests may arrive as YAML docs, JSON objects, or mixed-like ambiguous streams.
  - Stream-safe decoding with explicit consumption is key to upstream components that need progressive parsing from shared readers.

- **Risks / edge cases**
  - JSON detection is heuristic (`{` after whitespace); valid JSON starting with `[` is not treated as JSON by fast-path detector.
  - `splitYAMLDocument` only splits on `\n---`; separator nuances (BOM, CRLF placement, edge formatting) may affect chunking.
  - `bufio.Scanner` token cap (`5 MiB`) can reject oversized YAML docs.
  - Fallback error quality can be misleading: first JSON error may mask more relevant YAML syntax issues.
  - Whitespace consumption during JSON→YAML switch is subtle and UTF-8 sensitive (`consumeWhitespace`).

- **Study notes**
  - Trace state transitions in `YAMLOrJSONDecoder.Decode` (`count`, `json/yaml nil-ing`, `Consume/Rewind`) to understand one-way mode switching.
  - Compare `YAMLDecoder` (scanner split-based framing) vs `YAMLReader` (line reader with separator validation): two separate framing strategies for different call sites.
  - Numeric handling behavior differs by target type; typed structs bypass `Convert*Numbers` path.

---

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/yaml/stream_reader.go`

- **Purpose**
  - Implements `StreamReader`, a rewindable, explicitly consumable buffered reader for variable-length message streams.

- **Important symbols / configuration**
  - `NewStreamReader(r, size)`: Initializes internal buffer capacity (`size`, default `4096`).
  - `Read`: Serves buffered unread bytes first, then reads underlying reader; appends all read bytes into internal buffer; marks EOF by setting `r.r=nil`.
  - `ReadN(want)`: Best-effort exact-length read; returns partial bytes with error if short.
  - `Peek(n)`: Read then rewind, so caller can inspect upcoming bytes without consuming.
  - `Rewind`, `RewindN`: Reset cursor within buffered region.
  - `Consume(n)`: Drops prefix of buffered bytes and updates lifetime consumed count (`ttlConsumed`).
  - `Consumed()`: Returns total consumed bytes from input stream view.

- **Dependencies**
  - Only `io` from stdlib; utility `min` is used (must be available in same package/fileset).

- **Integration role**
  - Enables `decoder.go` logic to probe stream type (`Peek`), attempt JSON decode, rewind, then switch decoding strategies while preserving byte-accurate progress.
  - Critical to safe multi-pass parsing without rereading underlying source.

- **Risks / edge cases**
  - Buffer growth is unbounded until `Consume` is called; long streams with delayed consumption can accumulate memory.
  - EOF state is encoded by `r.r=nil`; behavior depends on callers handling partial reads + EOF correctly.
  - Correctness relies on disciplined pairing of `Read/Peek/Rewind` with `Consume` by upstream decoders.

- **Study notes**
  - Model this as “transactional read cursor over append-only buffer”: `head` moves with reads/rewinds, `Consume` commits and truncates.
  - Verify invariants after each operation (`0 <= head <= len(buf)`) when reasoning about decoder bugs.


