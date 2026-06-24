---
name: ios-issue-integration-test
description: Run iOS integration verification against a GitHub issue's acceptance criteria using the XcodeBuildMCP CLI. Use when asked to test an iOS app, verify an issue, validate acceptance criteria, run simulator UI checks, or confirm a PR/branch satisfies issue requirements when XcodeBuildMCP MCP tools are not enabled.
---

# iOS Issue Integration Test

Verify issue behavior in the running iOS app. Prefer the smallest real simulator flow that proves each acceptance criterion.

## Workflow

1. Read the issue
   - Use the GitHub issue body and comments as the source of truth.
   - Extract explicit acceptance criteria. If none exist, derive a short checklist from the requested behavior and state that it is derived.
   - Keep implementation details out of the checklist unless the issue explicitly requires them.

2. Start the app
   - Check whether Metro is already running first, for example `curl --silent --fail http://localhost:8081/status`.
   - If Metro is running and the app is already visible in the simulator, reuse it and continue to verification.
   - Otherwise, run `pnpm mobile:ios` from the repo root to start the app in the iOS simulator.
   - Wait until the app is visible or the command reports the simulator/app launch target.

3. Prepare XcodeBuildMCP CLI
   - Read the installed `xcodebuildmcp` skill before running XcodeBuildMCP commands.
   - Use the `xcodebuildmcp` CLI because the MCP tools are not enabled.
   - Run `xcodebuildmcp session show-defaults` before any build, run, test, simulator, log, or UI action.
   - Use existing session defaults when they are correct. Discover projects/workspaces only when defaults are missing or wrong.
   - Prefer simulator workflows unless the issue explicitly requires a physical device.

4. Verify with XcodeBuildMCP
   - Use `xcodebuildmcp` CLI workflows for UI verification, screenshots, hierarchy inspection, gestures, logs, and relaunches.
   - Do not use XcodeBuildMCP build-and-run to start the app unless `pnpm mobile:ios` fails and the user approves the fallback.
   - Capture the active project/workspace, scheme, simulator, and app identifier used by XcodeBuildMCP.

5. Test acceptance criteria
   - Map each criterion to one observable app behavior.
   - Use UI automation, screenshots, view hierarchy inspection, gestures, typed input, logs, and app relaunches as needed.
   - Prefer real UI flows over mocks or internal state checks.
   - Keep test data minimal. Do not create accounts, seed data, or touch remote services unless the issue requires it and the user approved it.
   - If a criterion cannot be tested with enabled XcodeBuildMCP CLI workflows, report the missing workflow instead of substituting raw `xcodebuild`, `xcrun`, or `simctl`.

6. Fix failures
   - If any criterion fails because of app behavior and the likely fix is code, spawn subagents to fix independent failures in parallel.
   - Give each subagent one failing criterion, the exact failing step, evidence, and the smallest relevant code area to inspect.
   - Keep fixes surgical. Subagents must follow repository instructions, avoid unrelated refactors, and leave the smallest runnable check for non-trivial logic.
   - Do not spawn fix subagents for blocked tests, missing credentials, missing simulator workflows, ambiguous acceptance criteria, destructive migrations, or changes that require product/design judgment. Stop and ask for human intervention instead.
   - After subagents finish, review their changes for overlap, run the smallest relevant local checks, restart or reload the app as needed, and retest the failed criteria with the same XcodeBuildMCP evidence flow.
   - Repeat the fix-and-retest loop until all criteria pass, the remaining issue is not fixable by code in this session, or human intervention is needed.

7. Report results
   - Return a compact pass/fail table:
     - Criterion
     - Check performed
     - Result
     - Evidence, such as screenshot path, visible UI text, log line summary, or failure message
   - Include the exact failing step and the next smallest action when a criterion fails or is blocked.
   - Say whether all acceptance criteria passed.

## Guardrails

- Test behavior, not implementation.
- Only change app code when running the fix loop for observed acceptance-criteria failures.
- Do not broaden scope beyond the issue's acceptance criteria.
- Do not use raw Xcode command-line tools while the `xcodebuildmcp` CLI covers the needed workflow.
- If UI automation CLI commands are unavailable, ask the user to enable the required XcodeBuildMCP workflow and reload the session.
