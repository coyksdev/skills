# Coding Guidelines

## Architecture

Keep routes thin and put app behavior in feature folders.

```text
src/
  app/          Expo Router routes and layouts only
  features/     Product/domain features
  components/   Shared UI used by more than one feature
  hooks/        Shared hooks used by more than one feature
  lib/          App-wide clients and small helpers
  types/        Shared TypeScript types
```

Feature folders own their UI, data calls, hooks, and types until another feature genuinely needs them.

```text
src/features/home/
  home-screen.tsx
```

Add files only when there is a real caller. A folder can stay empty until the second use case appears.

Keep UI components focused on rendering, layout, and event wiring. Move stateful or business logic into a custom hook only when the screen gets noisy, the behavior needs tests, or another caller reuses it. Put API calls, storage, and platform APIs in the owning feature or `src/lib`.

Avoid default `Container`/`Presenter`/`ViewModel` splits unless the app already uses that pattern.

## Routes

- Keep `src/app` limited to route files, layouts, and route-specific loading/error boundaries.
- Route files should import and render feature screens.
- Use Expo Router imports from `expo-router`, not external `@react-navigation/*` packages.
- Keep `/` backed by `src/app/index.tsx`.

## Components

- Put one-feature components inside that feature.
- Move a component to `src/components` only after it is shared.
- Prefer React Native and Expo primitives before adding dependencies.
- Use `ScrollView` or list components with `contentInsetAdjustmentBehavior="automatic"` for scrollable screens.
- Do not use `SafeAreaView` from `react-native`; use navigation safe areas or `react-native-safe-area-context`.

## State And Data

- Keep local UI state in the component that uses it.
- Add shared state only when two unrelated parts of the app need the same client-side state.
- Put network clients and API helpers in `src/lib` or inside the owning feature.
- Validate API responses, deep links, storage data, and environment config at the boundary.

## TypeScript

- Keep `strict` enabled.
- Prefer the `@/` path alias over long relative imports.
- Export the smallest type surface needed by callers.
- Do not add generic interfaces for one implementation.

## Style

- Read `DESIGN.md` before changing UI, theme tokens, spacing, typography, or component styling.
- Use kebab-case file names.
- Match nearby code style before inventing a new pattern.
- Keep changes surgical: every changed line should trace to the task.
- Remove dead imports and code created by your own change.
- Do not refactor unrelated files while implementing a feature.

## Checks

Before handing off non-trivial changes, run the smallest relevant check:

```bash
pnpm lint
pnpm exec tsc --noEmit
```
