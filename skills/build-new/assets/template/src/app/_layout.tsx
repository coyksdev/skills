import { QueryClientProvider } from "@tanstack/react-query";
import { Stack } from "expo-router";
import { StatusBar } from "expo-status-bar";

import "../global.css";
import { queryClient } from "@/lib/query-client";

export default function RootLayout() {
  return (
    <QueryClientProvider client={queryClient}>
      <Stack
        screenOptions={{
          contentStyle: { backgroundColor: "#010102" },
          headerStyle: { backgroundColor: "#010102" },
          headerTintColor: "#f7f8f8",
        }}
      />
      <StatusBar style="light" />
    </QueryClientProvider>
  );
}
