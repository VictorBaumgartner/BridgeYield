import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import App from './App';

describe('App Smoke Test', () => {
  it('renders without crashing and displays brand name', () => {
    render(<App />);
    // Use getAllByText and check for at least one since it's in both Navbar and Footer
    const brandElements = screen.getAllByText(/EXOTIC/i);
    expect(brandElements.length).toBeGreaterThan(0);

    const driveElements = screen.getAllByText(/DRIVE/i);
    expect(driveElements.length).toBeGreaterThan(0);
  });

  it('renders Hero section title', () => {
    render(<App />);
    expect(screen.getByText(/PURE/i)).toBeInTheDocument();
    expect(screen.getByText(/ADRENALINE/i)).toBeInTheDocument();
  });
});
