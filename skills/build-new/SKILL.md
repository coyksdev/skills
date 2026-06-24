---
name: build-new
description: Create a new Expo project from the bundled bundled starter template. Use when starting a fresh app/project, bootstrapping from the bundled setup, or when the user asks to build a new project and wants the app name applied across config, package metadata, README, visible title, storage id, URL scheme, and native bundle/package identifiers.
---

# Build New

Use the bundled script to generate the project. Do not hand-copy the template or manually rename files unless the script fails and the user asks for a manual recovery.

## Workflow

1. Ask for the app name if the user did not provide it.
2. Use the current working directory as the target when it is empty.
3. If the current directory is not empty and no target is provided, let the script create a sibling directory named from the app slug.
4. Run:

```bash
python3 /path/to/build-new/scripts/create_project.py --app-name "App Name"
```

Pass `--target /path/to/project` when the user wants a specific output folder.

## Behavior

The script copies `assets/template/`, then derives and applies:

- display name: exact app name, for example `My Cool App`
- slug/package name: lowercase kebab-case, for example `my-cool-app`
- scheme/storage id: lowercase alphanumeric, for example `mycoolapp`
- native ids: `com.<compact>.app`, for example `com.mycoolapp.app`

The script refuses to write into a non-empty target.

## After Generation

Tell the user where the project was created. If they want to run it, use the generated project folder and run the smallest relevant commands, usually `pnpm install` then `pnpm start`.
