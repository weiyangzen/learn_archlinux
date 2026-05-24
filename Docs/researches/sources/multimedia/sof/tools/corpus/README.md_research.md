# Research: sources/multimedia/sof/tools/corpus/README.md

Source group: `group-026136-6d35ca881e49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/corpus/README.md`

### Purpose
Describes a **special corpus directory** containing binary IPC transcript files used as **seed inputs for OSS-Fuzz** runs. It explains what the files represent and how they were generated.

### Important symbols / configuration
- `SOF_IPC_MSG_MAX_SIZE`: key parsing boundary; IPC messages in corpus data can be segmented at this byte interval.
- Corpus semantics:
  - Files are concatenated IPC TX dumps in transmission order.
  - One corpus file corresponds to one DSP lifecycle.
- Operational behavior:
  - OSS-Fuzz zips these files into an output directory for fuzzer seeding.

### Dependencies
- Depends on an IPC dumping mechanism from live systems (historically implemented via a kernel hook writing binary IPC windows to `/tmp` on each IPC TX).
- Consumed by OSS-Fuzz infrastructure as seed corpus material.

### Integration role
Acts as documentation for preparing and extending fuzz seed data for SOF tooling/fuzzers. It links runtime IPC capture to fuzzing input generation, improving component/state coverage.

### Risks / caveats
- Data quality risk: malformed concatenation or incorrect ordering reduces corpus usefulness.
- Coverage risk: corpus effectiveness depends on diversity of captured DSP lifecycles/components.
- Format fragility: consumers must respect `SOF_IPC_MSG_MAX_SIZE` framing assumptions when inspecting/parsing.
- Provenance/privacy risk: raw live dumps may contain device/runtime-specific artifacts; curation may be needed before sharing.

### Study notes
- This README is process-oriented, not schema-oriented: no binary format spec beyond fixed-size IPC interval hint.
- For deeper understanding, next step is locating the actual corpus files and fuzzer ingestion code to confirm expected file naming, packing, and parser assumptions.

