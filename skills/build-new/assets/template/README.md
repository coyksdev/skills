# __APP_NAME__

__APP_NAME__ is an Expo Router app.

## Get started

1. Install dependencies

   ```bash
   pnpm install
   ```

2. Start the app

   ```bash
   pnpm start
   ```

In the output, you'll find options to open the app in a

- [development build](https://docs.expo.dev/develop/development-builds/introduction/)
- [Android emulator](https://docs.expo.dev/workflow/android-studio-emulator/)
- [iOS simulator](https://docs.expo.dev/workflow/ios-simulator/)
- [Expo Go](https://expo.dev/go), a limited sandbox for trying out app development with Expo

## Project structure

```text
src/
  app/          Expo Router routes and layouts
  features/     Feature-owned screens, hooks, API calls, and types
  components/   Shared UI components
  hooks/        Shared hooks
  lib/          App-wide clients and helpers
  types/        Shared TypeScript types
```

Routes stay thin. Feature code lives under `src/features`. See [docs/CODING_GUIDELINES.md](docs/CODING_GUIDELINES.md).
