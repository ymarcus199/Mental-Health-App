import React from "react";
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { AuthProvider, useAuth } from "./context/AuthContext";
import { SOSProvider } from "./context/SOSContext";
import { AppShell } from "./components/AppShell";
import { WelcomePage } from "./pages/WelcomePage";
import { HomePage } from "./pages/HomePage";
import { ChatPage } from "./pages/ChatPage";
import { JournalPage } from "./pages/JournalPage";
import { MoodPage } from "./pages/MoodPage";
import { ResourcesPage } from "./pages/ResourcesPage";
import { ScreeningPage } from "./pages/ScreeningPage";
import { SettingsPage } from "./pages/SettingsPage";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 1,
      refetchOnWindowFocus: false,
    },
  },
});

const ProtectedRoute: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated, isLoading } = useAuth();

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-50 text-slate-400 text-sm">
        Loading Mann Saathi...
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/welcome" replace />;
  }

  return <>{children}</>;
};

export const App: React.FC = () => {
  return (
    <QueryClientProvider client={queryClient}>
      <AuthProvider>
        <SOSProvider>
          <BrowserRouter>
            <Routes>
              {/* Public Welcome and Consent Gate */}
              <Route path="/welcome" element={<WelcomePage />} />

              {/* Protected Application Routes */}
              <Route
                path="/"
                element={
                  <ProtectedRoute>
                    <AppShell />
                  </ProtectedRoute>
                }
              >
                <Route index element={<HomePage />} />
                <Route path="chat" element={<ChatPage />} />
                <Route path="journal" element={<JournalPage />} />
                <Route path="mood" element={<MoodPage />} />
                <Route path="resources" element={<ResourcesPage />} />
                <Route path="screening/:type" element={<ScreeningPage />} />
                <Route path="settings" element={<SettingsPage />} />
              </Route>

              {/* Fallback */}
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </BrowserRouter>
        </SOSProvider>
      </AuthProvider>
    </QueryClientProvider>
  );
};

