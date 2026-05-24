# Research: sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/xcuserdata/lunarg.xcuserdatad/xcdebugger/Breakpoints_v2.xcbkptlist

Source group: `group-021984-6e4888454e31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/xcuserdata/lunarg.xcuserdatad/xcdebugger/Breakpoints_v2.xcbkptlist`

**Purpose**
- Xcode user-data breakpoint list (`xcdebugger`), storing personal/debug-session breakpoints for one user profile (`lunarg`).
- Not application logic; this is IDE state metadata.

**Important symbols / configuration**
- Root `<Bucket>`: `type="1"`, `version="2.0"`, with UUID.
- Four `BreakpointProxy` entries of type `Xcode.Breakpoint.FileBreakpoint`.
- All breakpoints are disabled: `shouldBeEnabled="No"`.
- Targeted locations:
  - `../vulkaninfo.cpp` line `969`, landmark `vulkanInfoMain(argc, argv)`.
  - `vulkaninfo/ViewController.m` line `39`, landmark `-viewDidLoad`.
  - `../outputprinter.h` line `306`, landmark `ObjectStart(object_name)`.
  - `../outputprinter.h` line `406`, landmark `ArrayStart(array_name)`.
- Common flags: `ignoreCount="0"`, `continueAfterRunningActions="No"`.

**Dependencies**
- Xcode breakpoint subsystem and project-relative file paths.
- Implicit dependency on source layout stability (line-number/path-based binding).

**Integration role**
- Supports local debugging of Vulkan info flow:
  - Entry path (`vulkanInfoMain`)
  - iOS UI controller startup (`viewDidLoad`)
  - Output formatting stages (`ObjectStart`, `ArrayStart`)
- No effect on build artifacts/runtime unless loaded in developer’s local Xcode session.

**Risks**
- `xcuserdata` is user-specific and often noisy in VCS; can cause irrelevant diffs/conflicts.
- Breakpoints are line-number anchored; source edits can stale/misplace them.
- Committed personal debugger state may leak developer workflow details and reduce repo cleanliness.

**Study notes**
- Treat as non-functional metadata during architecture/source analysis.
- If auditing reproducibility/CI hygiene, verify whether `xcuserdata` should be ignored.
- The chosen breakpoint landmarks hint at key execution checkpoints (program entry + output serialization paths).

