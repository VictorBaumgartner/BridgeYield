import '@testing-library/jest-dom';
import { vi } from 'vitest';

// Mock GSAP and ScrollTrigger since they don't work well in JSDOM
vi.mock('gsap', () => ({
  default: {
    registerPlugin: vi.fn(),
    from: vi.fn(),
    to: vi.fn(),
    context: (cb) => {
      cb();
      return { revert: vi.fn() };
    },
  },
}));

vi.mock('gsap/ScrollTrigger', () => ({
  ScrollTrigger: {},
}));
