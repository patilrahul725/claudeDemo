# UI Coding Standards

This document outlines the coding standards and design principles for the UI throughout this project.

## Color Palette

The design uses a carefully chosen color palette with semantic meanings:

| CSS Variable | Hex Value | Use Case |
|---|---|---|
| `--color-bg` | `#F8F9FA` | Page background, large surfaces |
| `--color-surface` | `#FFFFFF` | Cards, panels, modal backgrounds |
| `--color-border` | `#E2E8F0` | Borders, dividers, subtle lines |
| `--color-text-primary` | `#1A202C` | Headings, primary text, labels |
| `--color-text-secondary` | `#718096` | Metadata, timestamps, helper text |
| `--color-accent` | `#4F46E5` | Interactive elements, CTAs, active states |
| `--color-accent-light` | `#EEF2FF` | Accent background tints, badges |
| `--color-error` | `#E53E3E` | Error messages, validation failures |

**Rule:** Always use CSS custom properties for colors. No hardcoded hex values in component styles.

## Typography

The design uses two font families:

- **Primary:** Inter (`--font-sans`) — used for all body text, labels, headings
  - Loaded from Google Fonts CDN with `font-display: swap`
  - Weight 400 (regular), 500 (medium), 600 (semibold)
- **Monospace:** JetBrains Mono or Fira Code (`--font-mono`) — used for time displays, code, timestamps

### Font Size Scale

| Semantic Purpose | Size | Line Height |
|---|---|---|
| Page Title (h1) | 28px | 1.2 |
| Section Title (h2) | 24px | 1.2 |
| Subsection (h3) | 18px | 1.2 |
| Body Text | 16px | 1.5 |
| Small Text | 14px | 1.5 |
| Extra Small (xs) | 12px | 1.4 |

**Rule:** Use semantic HTML heading tags (`<h1>`, `<h2>`, `<h3>`). Sizing is applied via CSS, not nested divs.

## Spacing System

All spacing is based on a 4px unit grid. Use CSS custom property tokens exclusively:

| Token | Value | Use Case |
|---|---|---|
| `--space-1` | 4px | Tight, internal spacing |
| `--space-2` | 8px | Gap between adjacent elements |
| `--space-3` | 12px | Padding within components |
| `--space-4` | 16px | Component spacing, standard padding |
| `--space-5` | 20px | Event card internal padding |
| `--space-6` | 24px | Section padding, header height |
| `--space-7` | 32px | Main content padding, between major sections |
| `--space-8` | 48px | Large gaps, page margins |

**Rule:** All padding, margin, and gap values must use a spacing token. No arbitrary pixel values.

Example (correct):
```css
.event-card {
    padding: var(--space-5);
    margin-bottom: var(--space-4);
    gap: var(--space-3);
}
```

Example (incorrect):
```css
.event-card {
    padding: 20px;          /* ✗ hardcoded value */
    margin-bottom: 15px;    /* ✗ not on scale */
}
```

## Component Patterns

### Card

A card is a contained surface for grouped content.

**Anatomy:**
- Background: `--color-surface`
- Border: 1px solid `--color-border`, or left border `4px solid --color-accent` for emphasis
- Padding: `var(--space-5)` on all sides
- Border Radius: `var(--radius-md)` (8px)
- Shadow: `var(--shadow-sm)` (0 1px 3px), `var(--shadow-md)` on hover
- Hover State: elevate with `transform: translateY(-1px)` and `box-shadow: var(--shadow-md)`

### Badge

A small label for metadata or counts.

**Anatomy:**
- Background: `--color-accent-light`
- Text Color: `--color-accent`
- Padding: `var(--space-2) var(--space-4)` (vertical, horizontal)
- Border Radius: `var(--radius-md)`
- Font Size: 12px, weight 600, uppercase
- Letter Spacing: 0.5px

### Empty State

Shown when a list or container has no content.

**Anatomy:**
- Centered, flexible layout
- Optional icon (CSS-drawn or SVG)
- Text: `--color-text-secondary`, font-size 14px
- Padding: `var(--space-8)` to provide breathing room
- No background color needed; inherits from parent

## Form Conventions

All form inputs follow a consistent pattern:

### Label
- Positioned above the input
- Font weight: 500
- Color: `--color-text-primary`
- Margin below: `var(--space-2)`

### Input Field
- Padding: `var(--space-3) var(--space-4)`
- Border: 1px solid `--color-border`
- Border Radius: `var(--radius-md)`
- Font Family: `--font-sans`
- Font Size: 16px (prevents zoom on mobile focus)

### Focus State
- Outline: none
- Box Shadow: `0 0 0 3px var(--color-accent-light)`
- Border Color: `var(--color-accent)`
- Transition: smooth (use `transition: all 0.2s ease`)

### Error State
- Border Color: `var(--color-error)`
- Helper Text Below: font-size 12px, color `--color-error)`
- No box-shadow, just border

Example:
```html
<label for="date-picker">Select date</label>
<input type="text" id="date-picker" readonly>
```

## Accessibility

All UI components must meet WCAG AA standards:

### Color Contrast
- Text on `--color-surface` background passes WCAG AA (4.5:1 for normal text, 3:1 for large text)
- Secondary text on background: maintain minimum 3:1 contrast ratio
- Never use color alone to convey information — always pair with text or icons

### Focus Indicators
- All interactive elements (buttons, inputs, links) have visible focus indicators
- Focus state box-shadow is always visible and has sufficient contrast
- Never remove the default browser focus outline; customize it instead

### ARIA Labels
- Icon-only buttons and interactive elements have `aria-label` attributes
- Dynamic content updates use `aria-live="polite"` on the container

Example:
```html
<div id="events-container" aria-live="polite"></div>
```

### Semantic HTML
- Use semantic tags: `<header>`, `<main>`, `<nav>`, `<section>`, `<article>`
- Headings follow hierarchy: `<h1>` (page title), `<h2>` (sections), `<h3>` (subsections)
- Form inputs have associated `<label>` elements with matching `for` attributes

## File and Folder Conventions

### Structure
```
├── templates/          # HTML templates (Jinja2)
│   ├── base.html       # Base layout template
│   └── dashboard.html  # Page-specific template
├── static/
│   ├── css/            # Stylesheets
│   │   └── style.css   # Main stylesheet
│   └── js/             # JavaScript
│       └── dashboard.js  # Page-specific script
└── docs/
    └── ui.md           # This file
```

### Naming
- Templates: `kebab-case`, e.g., `dashboard.html`, `event-list.html`
- CSS files: one CSS file per major feature, named after the feature, e.g., `dashboard.css`, `calendar.css`
- JavaScript files: named after the page they serve, e.g., `dashboard.js`, `calendar.js`
- CSS classes: `kebab-case`, prefixed with feature name, e.g., `.event-card`, `.date-selector`
- JavaScript functions: `camelCase`, descriptive, e.g., `loadEvents()`, `renderEvents()`

## CSS Authoring Rules

### Custom Properties
- Define all colors, spacing, radii, shadows, and font families as CSS custom properties in `:root`
- Group related properties (colors together, spacing together, etc.)
- Include a comment above each logical group

### Selectors
- Keep specificity low; prefer class-based selectors
- Avoid IDs in CSS (use them only for JS targeting)
- Avoid nesting; write flat, single-level selectors
- Never use `!important`

### Organization
- Start with CSS custom properties (`:root`)
- Follow with reset/base styles (`*`, `html`, `body`)
- Group component styles by logical feature (header, date-selector, event-card, etc.)
- End with responsive media queries
- Mark each logical section with a comment, e.g., `/* Date Selector */`

### Comments
- Add comments to mark sections (one line)
- Avoid documenting what the code does; the code is clear
- Comment only the "why" if non-obvious (e.g., "Prevents zoom on mobile focus")

Example structure:
```css
:root {
    --color-primary: ...
}

* {
    box-sizing: border-box;
}

body {
    ...
}

/* Header */
header {
    ...
}

/* Date Selector */
.date-selector {
    ...
}

@media (max-width: 768px) {
    /* Responsive overrides */
}
```

### Transitions
- Use `transition: all 0.2s ease` for smooth interactions
- Avoid long transitions (> 300ms) unless necessary
- Group transitions semantically (all hover states together, all focus states together)

## Icons and Images

- SVG icons preferred over PNG/JPG for crisp rendering at any scale
- Icon colors: inherit from CSS custom property (e.g., `color: var(--color-accent)`)
- Image alt text: always required for accessibility
- No decorative images; use CSS instead (e.g., borders, gradients, pseudo-elements)

## Dark Mode (Future)

The design system is built to support dark mode in the future via CSS variable overrides. When dark mode is implemented:

1. Add a `[data-theme="dark"]` attribute selector to `:root`
2. Redefine all CSS custom properties for dark values
3. Respect `prefers-color-scheme` media query for automatic switching
4. No inline color changes; all theme switching via custom properties

Example (future):
```css
@media (prefers-color-scheme: dark) {
    :root {
        --color-bg: #0F1419;
        --color-surface: #1A1F2E;
        /* ... */
    }
}
```
