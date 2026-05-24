# Research: sources/multimedia/alsa-ucm-conf/ucm2/common/linked-card.conf

Source group: `group-023114-6b234de20207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/common/directm.conf`
**Purpose**
Defines a reusable `DefineMacro.DirectUseCase` macro for a “direct” ALSA UCM use case: expose hardware PCM (`hw:${CardId}`) with optional channel/rate parameters, without extra routing/splitting logic.

**Important symbols / configuration**
- `DefineMacro.DirectUseCase` args (documented in comments): `Id`, optional `CardName`, `Comment`, playback/capture channels, playback/capture rates.
- Conditional defaults:
  - `__CardName` defaults from global `CardName` if not provided.
  - `__Comment` defaults to `"${__Id} ${__CardName}"` if not provided.
- Emits `SectionUseCase."${__Id}"` with `Config.SectionDevice."Direct"`.
- Playback block enabled only when `__PlaybackChannels` is non-empty:
  - `PlaybackPriority 1000`
  - `PlaybackChannels`
  - `PlaybackPCM "hw:${CardId}"`
- Capture block enabled only when `__CaptureChannels` is non-empty:
  - `CapturePriority 1000`
  - `CaptureChannels`
  - `CapturePCM "hw:${CardId}"`
- Optional rate injection:
  - `PlaybackRate` if `__PlaybackRate` set
  - `CaptureRate` if `__CaptureRate` set

**Dependencies**
- UCM syntax features: `DefineMacro`, `If`, `Condition`, variable interpolation `${var:...}` / `${var:-...}`.
- External/global variables expected: `CardName`, `CardId`.
- Consumed by card/profile UCM files that invoke this macro.

**Integration role**
Shared “common” building block for card configs that need a minimal direct hardware endpoint use case with optional channel/rate constraints.

**Risks / gotchas**
- `SectionUseCase` comment is hardcoded to `"Direct ${__CardName}"`, so provided `__Comment` is computed but not used there.
- Device comment uses `${CardName}` (not `${__CardName}`), which may diverge if only `__CardName` is overridden.
- Typos in comments (`compibed`) are harmless but indicate low editorial quality.
- If channels are omitted, corresponding playback/capture path is not created at all.

**Study notes**
Trace where `DirectUseCase` is invoked to confirm expected argument naming (`__*` population) and whether unused `__Comment` is intentional or legacy.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/common/linked-card.conf`
**Purpose**
Tiny adapter file that sets `Syntax 3` and includes shared linked-card defaults from `/common/linked.conf`.

**Important symbols / configuration**
- `Syntax 3`
- `Include.linked.File "/common/linked.conf"`

**Dependencies**
- ALSA UCM parser supporting syntax v3.
- Presence of `/common/linked.conf` in UCM include path.

**Integration role**
Acts as a reusable include point for card configs that should be marked as “linked” via common defaults.

**Risks / gotchas**
- If include path resolution differs across deployments, include failure can break load.
- Syntax-version mismatch on older stacks could reject file.

**Study notes**
Check other card directories for inclusion patterns to see when “linked” behavior is enabled vs omitted.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/common/linked.conf`
**Purpose**
Defines default value `Linked 1`.

**Important symbols / configuration**
- `ValueDefaults { Linked 1 }`

**Dependencies**
- Consumed by UCM files that include it (directly or via `linked-card.conf`).

**Integration role**
Central switch-like default indicating a card/profile should be treated as linked (semantics depend on ALSA UCM consumers).

**Risks / gotchas**
- Meaning of `Linked` is consumer-dependent; incorrect inclusion could change card behavior globally for that profile.
- Very implicit behavior: easy to miss because file is minimal.

**Study notes**
Locate references to `Linked` in the broader UCM tree and in ALSA UCM handling docs/code to confirm exact runtime effect.

