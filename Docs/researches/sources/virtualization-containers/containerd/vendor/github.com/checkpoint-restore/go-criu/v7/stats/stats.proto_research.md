# Research: sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/stats/stats.proto

Source group: `group-028702-4a449ce5c6c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/stats/stats.pb.go`
- **Purpose:** Generated Go bindings for `stats/stats.proto`; defines protobuf message structs and runtime descriptor/init plumbing.
- **Important symbols/config:** `DumpStatsEntry`, `RestoreStatsEntry`, `StatsEntry`; per-field getters (`GetFreezingTime`, etc.); descriptor globals (`File_stats_stats_proto`); generator/runtime version guards via `protoimpl.EnforceVersion`.
- **Dependencies:** `google.golang.org/protobuf` (`protoreflect`, `protoimpl`), plus `reflect`/`sync` for descriptor build and compressed raw descriptor caching.
- **Integration role:** Data model used by `utils.go` for `proto.Unmarshal` of CRIU stats payloads.
- **Risks:** File is generated (`DO NOT EDIT`), so manual changes are fragile; proto2 optional/required presence is represented as pointer fields, while getters default to zero/nil-safe values, which can mask absent fields at call sites.
- **Study notes:** Schema changes should be made in `stats.proto`, then regenerate with compatible `protoc`/`protoc-gen-go` versions noted in header.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/stats/stats.proto`
- **Purpose:** Canonical wire schema (proto2) for CRIU dump/restore statistics records.
- **Important symbols/config:** Messages `dump_stats_entry`, `restore_stats_entry`, `stats_entry`; required timing/page counters and optional extended counters (`irmap_resolve`, `page_pipes`, shared-page metrics, `pages_restored`).
- **Dependencies:** Proto2 syntax and field numbering contract; downstream codegen into `stats.pb.go`.
- **Integration role:** Defines payload format embedded in CRIU stats image files read by `utils.go`.
- **Risks:** Changing field numbers/types breaks compatibility; `required` fields increase strictness and can create interoperability issues if producers omit them.
- **Study notes:** `stats_entry` is a container with optional `dump`/`restore`, matching separate stats files (`stats-dump`, `stats-restore`) in `types.go`.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/stats/types.go`
- **Purpose:** Central constants for stats file names and binary framing format.
- **Important symbols/config:** File names `StatsDump`, `StatsRestore`; magic values `ImgServiceMagic` and `StatsMagic`; header offsets `PrimaryMagicOffset`, `SecondaryMagicOffset`, `SizeOffset`, `PayloadOffset`.
- **Dependencies:** Used directly by `utils.go` parsing logic.
- **Integration role:** Defines low-level contract for decoding CRIU stats image files before protobuf unmarshalling.
- **Risks:** Any mismatch with actual CRIU on-disk format causes false parse failures or invalid slicing downstream.
- **Study notes:** Offsets imply a fixed 12-byte header: primary magic (0–3), secondary magic (4–7), payload size (8–11), payload starts at 12.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/stats/utils.go`
- **Purpose:** Implements stats file loading/parsing and exposes dump/restore helper accessors.
- **Important symbols/config:** `readStatisticsFile`, `CriuGetDumpStats`, `CriuGetRestoreStats`; validation of magics via `binary.LittleEndian`; protobuf decode via `proto.Unmarshal`.
- **Dependencies:** `os.ReadFile`, `filepath.Join`, `encoding/binary`, `google.golang.org/protobuf/proto`, and constants/types from sibling files.
- **Integration role:** Runtime entrypoint for consumers that need structured CRIU stats from an image directory.
- **Risks:** No explicit length checks before header/payload slicing (`buf[...]`) can panic on truncated/corrupt files; `payloadSize` bounds are not validated against `len(buf)`; getters can return `nil` message pointers (`st.GetDump()`/`GetRestore()`) without explicit error.
- **Study notes:** Error handling currently distinguishes missing file/magic/unmarshal errors, but not malformed-short-buffer conditions; hardening would add buffer-length and payload-range guards.

