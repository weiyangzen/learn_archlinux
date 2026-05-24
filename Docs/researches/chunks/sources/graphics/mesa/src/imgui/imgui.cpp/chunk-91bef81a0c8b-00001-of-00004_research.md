### `sources/graphics/mesa/src/imgui/imgui.cpp` (chunk 1/4, bytes 0-262144)

**Purpose**
- Core Dear ImGui implementation file (v1.92.8 WIP) combining:
  - high-level integration/migration documentation,
  - global context/allocator setup,
  - foundational runtime systems (IO events, text/UTF-8, hashing, file helpers),
  - shared data structures (`ImGuiStorage`, `ImGuiTextFilter`, `ImGuiListClipper`),
  - style/color stack mechanics.

**Important symbols and configuration**
- Global/context:
  - `ImGuiContext* GImGui` (implicit global context pointer; central to all API calls).
  - `GImAllocatorAllocFunc`, `GImAllocatorFreeFunc`, `GImAllocatorUserData`.
- Compile-time behavior switches:
  - `IMGUI_DEFINE_MATH_OPERATORS` (enabled in this TU).
  - Platform feature gates like `IMGUI_DISABLE_WIN32_FUNCTIONS`, `IMGUI_DISABLE_DEFAULT_FILE_FUNCTIONS`, `IMGUI_DISABLE_DEFAULT_FORMAT_FUNCTIONS`.
  - Hash backend toggles: `IMGUI_ENABLE_SSE4_2_CRC`, `IMGUI_USE_LEGACY_CRC32_ADLER`.
- Core defaults/constants:
  - `FONT_DEFAULT_SIZE_BASE`, navigation timing constants, tooltip offsets.
- Key runtime APIs in this chunk:
  - `ImGuiIO::AddKeyEvent/AddKeyAnalogEvent/AddMouse*Event/AddInputCharacter*`.
  - `ImGuiStyle::ScaleAllSizes`.
  - `ImHashData`, `ImHashStr` (supports `###` ID semantics).
  - `ImFileOpen/ImFileLoadToMemory`.
  - UTF conversion helpers (`ImTextCharFromUtf8`, `ImTextStrFromUtf8`, etc.).
  - `ImGuiStorage` key/value accessors.
  - `ImGuiListClipper::{Begin, Step, End, IncludeItemsByIndex}`.
  - Styling stack: `PushStyleColor/PopStyleColor`, `PushStyleVar/PopStyleVar`, `GStyleVarsInfo`.

**Dependencies**
- Internal/public headers: `imgui.h`, `imgui_internal.h`.
- C runtime: `stdio.h`, `stdint.h`.
- Optional OS APIs:
  - Win32 (`Windows.h`/`windows.h`) for UTF-8 filename open, clipboard/IME/shell defaults.
  - Apple target detection via `TargetConditionals.h`.
- Optional formatting backend: `stb_sprintf.h` when `IMGUI_USE_STB_SPRINTF` is enabled.

**Integration role in the repo**
- This chunk is the “plumbing layer” used by all widgets/backends:
  - normalizes input events into ImGui’s queue,
  - defines style/state mutation contracts,
  - provides text/hash/file utilities that other ImGui source files build on,
  - embeds upgrade notes that downstream Mesa integrations must track during vendor sync.

**Risks / maintenance concerns**
- Global `GImGui` makes API non-thread-safe unless TLS override is configured.
- ABI/behavior instability is explicit (WIP + long breaking-changes log): upgrades can silently alter runtime/UI behavior.
- `ImFileGetSize` uses `ftell`/`long` path (commented as non-ideal for very large files/portability).
- Input dedup/filter logic can mask backend mistakes; incorrect event sequencing may be hard to diagnose.
- Clipper relies on cursor math and table state; precision edge cases are explicitly acknowledged in code comments.

**Study notes**
- Treat the “API BREAKING CHANGES” block as a migration checklist for engine/backend updates.
- Follow-on chunks should be expected to contain frame lifecycle, windowing, nav, rendering, settings serialization, and debug tooling internals referenced by forward declarations here.
