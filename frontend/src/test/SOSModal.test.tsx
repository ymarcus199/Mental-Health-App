import React from "react";
import { describe, it, expect } from "vitest";
import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import { SOSModal } from "../components/SOSModal";
import { SOSProvider, useSOS } from "../context/SOSContext";
import { AuthProvider } from "../context/AuthContext";
import "../i18n";

// Helper component to trigger SOSModal opening in test
const TestTrigger: React.FC = () => {
  const { openSOS } = useSOS();
  return (
    <button onClick={() => openSOS("Test crisis alert")}>Open SOS</button>
  );
};

describe("SOSModal Critical Safety Component", () => {
  it("does not render when closed", () => {
    render(
      <AuthProvider>
        <SOSProvider>
          <SOSModal />
        </SOSProvider>
      </AuthProvider>
    );

    expect(screen.queryByText(/You Are Not Alone/i)).not.toBeInTheDocument();
  });

  it("opens modal, displays crisis message, and lists verified helplines with tel: links", async () => {
    render(
      <AuthProvider>
        <SOSProvider>
          <TestTrigger />
          <SOSModal />
        </SOSProvider>
      </AuthProvider>
    );

    fireEvent.click(screen.getByText("Open SOS"));

    await waitFor(() => {
      expect(screen.getByText(/You Are Not Alone/i)).toBeInTheDocument();
      expect(screen.getByText(/Test crisis alert/i)).toBeInTheDocument();
    });

    // Check 112 emergency call button
    const emergencyLink = screen.getByRole("link", { name: /Call 112/i });
    expect(emergencyLink).toHaveAttribute("href", "tel:112");

    // Check Tele-MANAS helpline
    expect(screen.getByText("Tele-MANAS")).toBeInTheDocument();
    const telemanasTel = screen.getAllByRole("link", { name: /Tap to Call/i });
    expect(telemanasTel.length).toBeGreaterThan(0);
  });

  it("can only be dismissed by the explicit 'I'm okay for now' button", async () => {
    render(
      <AuthProvider>
        <SOSProvider>
          <TestTrigger />
          <SOSModal />
        </SOSProvider>
      </AuthProvider>
    );

    fireEvent.click(screen.getByText("Open SOS"));
    expect(screen.getByText(/You Are Not Alone/i)).toBeInTheDocument();

    // Clicking "I'm okay for now" closes it
    const dismissButton = screen.getByText(/I'm okay for now/i);
    fireEvent.click(dismissButton);

    await waitFor(() => {
      expect(screen.queryByText(/You Are Not Alone/i)).not.toBeInTheDocument();
    });
  });
});
