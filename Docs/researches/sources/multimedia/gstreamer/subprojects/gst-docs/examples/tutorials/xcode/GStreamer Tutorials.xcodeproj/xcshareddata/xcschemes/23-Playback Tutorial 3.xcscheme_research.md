# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode/GStreamer Tutorials.xcodeproj/xcshareddata/xcschemes/23-Playback Tutorial 3.xcscheme

Source group: `group-023906-b14f77d4220a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `01-Tutorial 1.xcscheme`
- **Purpose:** Shared Xcode scheme that defines how target **`Tutorial 1`** is built/run/profiled/analyzed/archived.
- **Important symbols/config:** `BlueprintIdentifier=63118C87156D2D190085CF03`; `BuildAction` enables `parallelizeBuildables` and `buildImplicitDependencies`; Debug for run/test/analyze, Release for profile/archive; debugger/launcher are **GDB**.
- **Dependencies:** Requires matching target in `GStreamer Tutorials.xcodeproj` with the same blueprint ID.
- **Integration role:** Makes tutorial target discoverable and runnable by any developer/CI using shared schemes.
- **Risks/study notes:** Empty `<Testables>` means no test bundle wired; legacy GDB setting may be stale on modern Xcode.

### `02-Tutorial 2.xcscheme`
- **Purpose:** Build/run profile for **`Tutorial 2`** target.
- **Important symbols/config:** `BlueprintIdentifier=63118CB8156D31240085CF03`; same action matrix as file 01; **GDB** debugger.
- **Dependencies:** Depends on `Tutorial 2` target existing in project metadata.
- **Integration role:** Standardized launch/profile behavior for tutorial 2.
- **Risks/study notes:** No tests configured; older debugger selection suggests historical project age.

### `03-Turorial 3.xcscheme`
- **Purpose:** Scheme for the third tutorial target (spelled as “Turorial” in scheme/target names).
- **Important symbols/config:** `BlueprintIdentifier=63118C53156D29DE0085CF03`; build/run/test/profile/analyze/archive enabled; **GDB** debugger.
- **Dependencies:** Must match identically misspelled target naming in project file.
- **Integration role:** Connects IDE actions to target `Turorial 3`.
- **Risks/study notes:** Typo (`Turorial`) is a maintainability hazard if scripts expect `Tutorial`; no testables.

### `04-Tutorial 4.xcscheme`
- **Purpose:** Scheme for **`Tutorial 4`** lifecycle actions.
- **Important symbols/config:** `BlueprintIdentifier=63118C74156D2B970085CF03`; Debug run/test/analyze, Release profile/archive; **GDB**.
- **Dependencies:** Target resolution via project container and blueprint ID.
- **Integration role:** Shared runnable profile for tutorial 4.
- **Risks/study notes:** Empty tests and legacy debugger configuration.

### `05-Tutorial 5.xcscheme`
- **Purpose:** Scheme for **`Tutorial 5`**.
- **Important symbols/config:** `BlueprintIdentifier=63118C97156D2E2F0085CF03`; same build/action structure; **GDB** debugger.
- **Dependencies:** Project target with matching ID.
- **Integration role:** Ensures consistent Debug/Release behavior across team.
- **Risks/study notes:** No test integration.

### `06-Tutorial 6.xcscheme`
- **Purpose:** Scheme for **`Tutorial 6`**.
- **Important symbols/config:** `BlueprintIdentifier=63118CE9156D3A870085CF03`; action matrix mirrors earlier tutorials; **GDB**.
- **Dependencies:** Depends on project target map.
- **Integration role:** IDE/CI entrypoint for tutorial 6 executable.
- **Risks/study notes:** Legacy debugger and missing test bundles.

### `07-Tutorial 7.xcscheme`
- **Purpose:** Scheme for **`Tutorial 7`**.
- **Important symbols/config:** `BlueprintIdentifier=63DE8811156DABDF006F2D3B`; unchanged action structure; **GDB**.
- **Dependencies:** Correct blueprint mapping in `.pbxproj`.
- **Integration role:** Shared launcher/profile definition for tutorial 7.
- **Risks/study notes:** No `<Testables>`; older toolchain defaults implied.

### `08-Tutorial 8.xcscheme`
- **Purpose:** Scheme for **`Tutorial 8`**.
- **Important symbols/config:** `BlueprintIdentifier=63DE881F156DABE6006F2D3B`; standard Debug/Release split; **GDB**.
- **Dependencies:** Requires matching target and build product.
- **Integration role:** Centralizes run/profile options for tutorial 8.
- **Risks/study notes:** Legacy debugger + no tests.

### `09-Tutorial 9.xcscheme`
- **Purpose:** Scheme for **`Tutorial 9`**.
- **Important symbols/config:** `BlueprintIdentifier=63DE882D156DABEE006F2D3B`; standard shared scheme settings; **GDB**.
- **Dependencies:** `GStreamer Tutorials.xcodeproj` target linkage.
- **Integration role:** Reproducible local/CI invocation for tutorial 9.
- **Risks/study notes:** TestAction has no testables.

### `12-Tutorial 12.xcscheme`
- **Purpose:** Scheme for **`Tutorial 12`**, likely from a newer Xcode upgrade cohort.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B0417539E570032388A`; `LastUpgradeVersion=0460`; debugger/launcher switched to **LLDB**; Launch includes `ignoresPersistentStateOnLaunch`.
- **Dependencies:** Target must exist; may assume newer Xcode-compatible scheme parsing.
- **Integration role:** Modernized scheme variant for later tutorials.
- **Risks/study notes:** Mixed debugger generations across repository can create inconsistent debugging behavior.

### `13-Tutorial 13.xcscheme`
- **Purpose:** Scheme for **`Tutorial 13`**.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B131753A2700032388A`; `LastUpgradeVersion=0460`; **LLDB** and `ignoresPersistentStateOnLaunch`.
- **Dependencies:** Project target and build product coherence.
- **Integration role:** Shared execution/profile config for tutorial 13.
- **Risks/study notes:** No tests; behavior should align with 12/15 and playback 3+ family.

### `15-Tutorial 15.xcscheme`
- **Purpose:** Scheme for **`Tutorial 15`**.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B221753A2B90032388A`; `LastUpgradeVersion=0460`; **LLDB**.
- **Dependencies:** ID-target mapping in project.
- **Integration role:** Launch/profile entry for tutorial 15.
- **Risks/study notes:** Skipped tutorial numbers imply partial inclusion in Xcode sample set; test wiring absent.

### `21-Playback Tutorial 1.xcscheme`
- **Purpose:** Scheme for first playback tutorial executable.
- **Important symbols/config:** `BlueprintIdentifier=63118CC7156D32E20085CF03`; classic scheme structure; **GDB**.
- **Dependencies:** Playback target presence in project.
- **Integration role:** Separates playback tutorial workflows from numbered “Tutorial N” tracks.
- **Risks/study notes:** No tests; legacy debugger profile.

### `22-Playback Tutorial 2.xcscheme`
- **Purpose:** Scheme for **`Playback Tutorial 2`**.
- **Important symbols/config:** `BlueprintIdentifier=63118CD8156D34BA0085CF03`; standard action setup; **GDB**.
- **Dependencies:** Matching target/build artifact.
- **Integration role:** Shared runner for playback tutorial 2.
- **Risks/study notes:** Same stale debugger/test gaps as other early schemes.

### `23-Playback Tutorial 3.xcscheme`
- **Purpose:** Scheme for **`Playback Tutorial 3`** in newer upgrade batch.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B311753A2FE0032388A`; `LastUpgradeVersion=0460`; **LLDB**; `ignoresPersistentStateOnLaunch`.
- **Dependencies:** Newer target IDs and upgraded project settings.
- **Integration role:** Continuation of playback series with updated debugger config.
- **Risks/study notes:** Mixed old/new scheme styles across playback 1-2 vs 3-7.

### `24-Playback Tutorial 4.xcscheme`
- **Purpose:** Scheme for **`Playback Tutorial 4`**.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B401753A38D0032388A`; `LastUpgradeVersion=0460`; **LLDB**.
- **Dependencies:** Target mapping via blueprint ID.
- **Integration role:** Runnable/profiled config for playback tutorial 4.
- **Risks/study notes:** No testables; likely manual sample execution only.

### `25-Playback Tutorial 5.xcscheme`
- **Purpose:** Scheme for **`Playback Tutorial 5`**.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B4F1753A3B60032388A`; upgraded metadata + **LLDB**.
- **Dependencies:** Target artifact in project.
- **Integration role:** Shared scheme in playback tutorial chain.
- **Risks/study notes:** Same structural absence of automated tests.

### `26-Playback Tutorial 6.xcscheme`
- **Purpose:** Scheme for **`Playback Tutorial 6`**.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B5E1753A3F70032388A`; `LastUpgradeVersion=0460`; **LLDB**.
- **Dependencies:** Build product and blueprint identity alignment.
- **Integration role:** Uniform run/profile behavior for playback tutorial 6.
- **Risks/study notes:** Scheme-only config; runtime behavior depends entirely on target source/settings elsewhere.

### `27-Playback Tutorial 7.xcscheme`
- **Purpose:** Scheme for **`Playback Tutorial 7`**.
- **Important symbols/config:** `BlueprintIdentifier=63EA7B6D1753A41C0032388A`; upgraded scheme format with **LLDB**.
- **Dependencies:** Target existence and proper product naming.
- **Integration role:** Final playback tutorial launcher in this batch.
- **Risks/study notes:** Consistency is good within 23-27 subset; still no tests.

### `xcschememanagement.plist`
- **Purpose:** Controls Xcode scheme management behavior, primarily suppressing auto-creation of schemes for listed buildables.
- **Important symbols/config:** `SuppressBuildableAutocreation` dictionary keyed by blueprint IDs; each has `primary=true`.
- **Dependencies:** IDs must correspond to targets in project and to scheme files.
- **Integration role:** Keeps curated shared schemes stable instead of letting Xcode regenerate per-user default schemes.
- **Risks/study notes:** Covers older IDs only (through tutorial 9 / playback 2); later IDs (tutorial 12+/playback 3+) are absent, which may allow unexpected local auto-created schemes unless managed elsewhere.

