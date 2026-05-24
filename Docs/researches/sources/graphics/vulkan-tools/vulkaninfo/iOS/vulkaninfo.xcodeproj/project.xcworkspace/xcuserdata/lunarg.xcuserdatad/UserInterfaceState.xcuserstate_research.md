# Research: sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/project.xcworkspace/xcuserdata/lunarg.xcuserdatad/UserInterfaceState.xcuserstate

Source group: `group-021983-84b22a4926ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo.xcodeproj/project.xcworkspace/xcuserdata/lunarg.xcuserdatad/UserInterfaceState.xcuserstate`

- **Purpose**
  - Binary `NSKeyedArchiver`/bplist snapshot of **Xcode per-user UI state** (`.xcuserstate`), not application logic.
  - Stores window layout, navigator/editor selections, recent files, debugger/UI panel states, and Interface Builder preview context.

- **Important symbols / configuration observed**
  - Xcode state keys like `IDEWorkspaceWindow_NSRestorableStateData`, `IDEEditorHistoryStack`, `SourceCodeEditor.*`, `IDENavigator*`, `Xcode3ProjectEditor*`, `IB*Preview*`.
  - Contains many absolute `file:///Users/lunarg/...` document URLs and target metadata (simulator/device selection, SDK identifiers).
  - Includes references to files such as `vulkaninfo.cpp`, `main.mm`, `AppDelegate.*`, `SceneDelegate.*`, `Info.plist`, storyboards, and Vulkan headers.

- **Dependencies**
  - Coupled to Apple/Xcode internal frameworks and schema (`DVT*`, `IDE*`, `IB*` state objects).
  - Implicitly depends on local filesystem paths and local Xcode version/state model.

- **Integration role**
  - **No build/runtime effect** for Vulkan tools or iOS app behavior.
  - Only affects developer experience when opening workspace in Xcode (restored tabs/panes/history).

- **Risks**
  - High VCS noise/churn across machines and sessions.
  - Leaks local usernames, directory structure, and potentially sensitive workstation context.
  - Poor portability due to absolute paths and environment-specific references.

- **Study notes**
  - Treat as ephemeral user artifact; usually excluded via `.gitignore` (`xcuserdata`, `*.xcuserstate`).
  - If investigation is needed, decode with Apple tools (e.g., `plutil`) and focus on key groups (`IDEEditorHistoryStack`, `SelectedDocumentLocations`, navigator/editor state).

