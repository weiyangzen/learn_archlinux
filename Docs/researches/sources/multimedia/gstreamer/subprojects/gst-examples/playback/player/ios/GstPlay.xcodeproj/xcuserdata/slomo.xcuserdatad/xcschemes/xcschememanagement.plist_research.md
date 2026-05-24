# Research: sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay.xcodeproj/xcuserdata/slomo.xcuserdatad/xcschemes/xcschememanagement.plist

Source group: `group-024032-79ba01df1814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay.xcodeproj/xcuserdata/slomo.xcuserdatad/xcschemes/GstPlay.xcscheme`

- **Purpose**
  - Defines an Xcode scheme for the iOS `GstPlay` example app: what gets built, tested, launched, profiled, analyzed, and archived.

- **Important symbols/configuration**
  - Scheme metadata: `version="1.3"`, `LastUpgradeVersion="0510"`.
  - Main app target reference:
    - `BlueprintIdentifier=AD2B881A198D631B0070367B`
    - `BuildableName=GstPlay.app`, `BlueprintName=GstPlay`
  - Test target reference:
    - `BlueprintIdentifier=AD2B883E198D631B0070367B`
    - `BuildableName=GstPlayTests.xctest`, `BlueprintName=GstPlayTests`
  - Build action enables all standard modes (`testing/running/profiling/archiving/analyzing`) and parallelized build.
  - Config split:
    - `Debug`: Test, Launch, Analyze
    - `Release`: Profile, Archive
  - Debugger/launcher explicitly LLDB.

- **Dependencies**
  - Depends on targets defined in `GstPlay.xcodeproj` matching the two blueprint IDs.
  - Uses Xcode scheme runtime/build-system behavior (no external runtime args/env defined here).

- **Integration role**
  - Connects developer workflows (Run/Test/Profile/Archive) to specific app/test targets for the iOS playback sample.
  - Macro expansion during tests is tied to the app target, ensuring test runtime context comes from `GstPlay`.

- **Risks**
  - Path is under `xcuserdata/.../slomo.xcuserdatad`: user-specific IDE state, often non-portable and noisy in VCS.
  - Hardcoded target IDs can break if project target IDs are regenerated.
  - No explicit launch arguments/environment/options means hidden dependence on defaults.

- **Study notes**
  - Treat this as workflow metadata, not app logic.
  - If CI/shared reproducibility is desired, verify whether a shared scheme exists under `xcshareddata/xcschemes` instead.

---

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/ios/GstPlay.xcodeproj/xcuserdata/slomo.xcuserdatad/xcschemes/xcschememanagement.plist`

- **Purpose**
  - Stores per-user scheme management state: ordering and suppression of auto-created schemes.

- **Important symbols/configuration**
  - `SchemeUserState -> GstPlay.xcscheme -> orderHint = 0` (UI ordering/preference).
  - `SuppressBuildableAutocreation` marks both blueprint IDs as `primary=true`:
    - `AD2B881A198D631B0070367B` (`GstPlay`)
    - `AD2B883E198D631B0070367B` (`GstPlayTests`)

- **Dependencies**
  - Coupled to the same target blueprint IDs used by the `.xcscheme`.
  - Consumed by Xcode IDE behavior, not by app runtime.

- **Integration role**
  - Prevents Xcode from auto-generating extra buildable schemes for these targets and preserves preferred scheme presentation for this user profile.

- **Risks**
  - User-local file in `xcuserdata`; can create unnecessary diffs and machine/user-specific churn.
  - If target IDs change, suppression entries become stale and ineffective.

- **Study notes**
  - Useful mainly for understanding developer IDE ergonomics.
  - Low relevance to functional behavior of the GStreamer playback example itself.

