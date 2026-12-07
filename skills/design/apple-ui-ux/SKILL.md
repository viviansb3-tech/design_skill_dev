---
name: apple-ui-ux
description: >-
  Complete Apple Human Interface Guidelines (HIG) and Fluid Interfaces UI/UX skill for web and app
  interfaces. Defines all visual rules (how things should look: clarity, deference, depth, optical
  typography, 8pt spatial grid, 44px touch targets, semantic light/dark colors, translucent chrome)
  and behavioral rules (how things should behave: zero-latency pointer-down response, interruptible
  springs, velocity handoff, momentum projection, symmetric transitions, rubber-banding, 4-kind
  feedback, wayfinding, and reduced-motion accessibility).
---

# Apple UI/UX Design & Behavior System

Every interface must feel calm, direct, legible, and physically responsive. Follow both the **Visual Rules (How Things Should Look)** and the **Behavioral Rules (How Things Should Behave)**, while adapting to what the user actually wants.

## Part 0: Adapt to the User & Ask About Missing Info

Never force a one-size-fits-all template. Before building or redesigning a UI:
1. **Detect what is already known** from the workspace, Figma MCP (`get_design_context`), or user prompt.
2. **Ask concise, targeted questions for any missing info** (use `ask_question` or a short bulleted list — skip questions already answered by the codebase):
   - **Goal & Audience:** Who uses this screen (students, staff, SaaS customers, shoppers, mobile users) and what is the #1 task on this page?
   - **Visual Finish:** Do you want **Apple HIG Translucent/Fluid** (`backdrop-filter` chrome + spring motion), **Calm Matte Paper** (flat surfaces, zero blur/borders/shadows), or a **Custom Brand Palette**?
   - **Brand Assets:** Do you have primary/accent colors, typography, or a **Figma URL** to pull tokens from?
   - **Device & Platform:** Desktop-first dashboard, mobile-first web app, or native iOS/macOS?
   - **Light / Dark Mode:** Should it default to Light, Dark, or follow the user's system preference?
3. **Adapt the rules below** to the user's answers (for example: if the user chooses Calm Matte Paper, keep Apple's 8pt grid, `44px` touch targets, optical typography, wayfinding, and zero-latency `:active` feedback while keeping surfaces flat and matte).

---

## Part 1: Visual Rules (How Things Should Look)

### 1. Clarity, Deference, and Depth
- **Content first:** Controls, toolbars, and navigation support the content and never compete with it.
- **Clear hierarchy:** Use size, weight, spacing, and surface contrast so the primary action and primary information are immediately obvious.
- **Uncluttered surfaces:** Remove decorative borders, redundant subtitles, and competing buttons. One primary action per screen or card.

### 2. Typography & Optical Sizing
- **System font stack by default:**
  ```css
  font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "SF Pro Display", system-ui, sans-serif;
  ```
- **Size-specific tracking (letter-spacing):**
  - Display & H1 (`28px+`): `-0.02em` to `-0.03em` (tighter as text grows).
  - Body (`15px–17px`): `0` (natural tracking).
  - Small captions/labels (`11px–13px`): `+0.01em` for crisp legibility.
- **Inverse leading (line-height):**
  - Large headings: `1.05` to `1.15`.
  - Body copy: `1.5` to `1.55`.
- **Tabular numerals:** Always apply `font-variant-numeric: tabular-nums;` on prices, timers, scores, counters, and tables so digits never jitter when values update.
- **Dynamic Type:** Use `rem` / `em` for layout spacing and font sizes so text scaling never clips or overlaps controls.

### 3. 8pt Spatial Grid & Touch Targets
- **Spacing scale:** Use multiples of `8px` (`4 / 8 / 16 / 24 / 32 / 48`). Never invent arbitrary `7px`, `13px`, or `21px` gaps.
- **Minimum touch target:** Every interactive button, link, tab, toggle, and form input must be at least **`44px` tall** (`44×44px` minimum hit area on touch and pointer devices).
- **Grouping by proximity:** Place controls directly next to the content they affect; separate distinct groups with `16px–24px` of clean breathing room.

### 4. Semantic System Colors & Adaptive Light/Dark
- **Semantic tokens, never hardcoded raw values in components:**
  - `--bg-page`, `--bg-grouped`, `--bg-elevated`, `--ink-primary`, `--ink-secondary`, `--accent-primary`, `--status-success`, `--status-warning`, `--status-danger`.
- **Contrast:** Maintain at least **4.5:1** contrast for body text and **3:1** for large headings and UI icons in both Light and Dark modes.
- **Warm/calm restraint:** Avoid harsh pure `#000000` or glaring `#FFFFFF` surfaces when system-tinted or warm matte neutrals communicate calm hierarchy.

### 5. Materials, Surfaces & Restraint
- **Surface hierarchy:**
  - Base canvas -> grouped card surface -> elevated popover/sheet.
  - Never stack two translucent layers on top of each other.
- **Translucent chrome (where content scrolls underneath):**
  ```css
  .apple-toolbar {
    background: rgba(246, 243, 236, 0.72);
    backdrop-filter: blur(20px) saturate(180%);
    -webkit-backdrop-filter: blur(20px) saturate(180%);
  }
  ```
- **Scroll-edge separation:** Prefer surface contrast, spacing, or subtle scroll-edge fade over heavy `1px` borders everywhere.

### 6. Direct, Specific Labels
- Name navigation items and buttons for their exact destination or action (`"Sign In to Staff Workspace"`, `"Show All Portals"`, `"Library"`, `"Progress"`), never vague labels (`"Submit"`, `"Click Here"`, `"More"`).

---

## Part 2: Behavioral Rules (How Things Should Behave)

### 1. Zero-Latency Response (Kill Lag)
- **Respond on `pointerdown` / `:active`, not on release:**
  ```css
  .apple-pressable:active {
    transform: scale(0.97);
    transition: transform 100ms ease-out;
  }
  ```
- **Continuous 1:1 tracking:** Sliders, drawers, and sheets must track the pointer continuously during the drag using Pointer Events + `setPointerCapture`, preserving the initial grab offset.

### 2. Interruptibility & Velocity Handoff
- **Never lock out input during a transition.** A user must be able to grab, reverse, or redirect any sheet, drawer, or modal mid-flight.
- **Animate from the live presentation value:** Always start new transitions from the element's current on-screen `transform` / `opacity` (compositor-only properties), never jumping back to a logical start state.
- **Hand off release velocity:** Pass the pointer's release velocity into the spring so there is no visible seam between dragging and settling.

### 3. Springs & Motion Defaults
- **Default UI transitions:** Critically damped (`damping: 1.0`, `response: 0.3–0.4`, `bounce: 0`) — smooth, fast, zero overshoot.
- **Momentum flicks only:** Slight under-damping (`damping: 0.8`, `response: 0.3–0.4`) *only* when the user's gesture carried physical momentum (flicking a card, dismissing a sheet).
- **Symmetric paths & anchored origins:**
  - A panel that enters from the right must exit to the right.
  - Popovers and menus must scale from the trigger element (`transform-origin` anchored to source).
- **Rubber-banding:** Apply progressive resistance past scroll/drag boundaries instead of a hard stop.

### 4. Four Kinds of Feedback
Every interactive flow must provide clear, calm feedback:
1. **Status:** Ongoing progress (loading states, sync status).
2. **Completion:** Subtle confirmation when a task succeeds.
3. **Warning:** Clear heads-up *before* an issue occurs (e.g., Caps Lock, unsaved changes).
4. **Error:** Validate inline on blur, clear the error immediately as the user types, explain *how to fix it*, and never blame the user.

### 5. Wayfinding & Agency
Every screen must answer four questions:
1. *Where am I?* (clear title / active nav state)
2. *Where can I go?* (visible navigation / links)
3. *What's here?* (clear primary content & hierarchy)
4. *How do I get out?* (clear Back / Close / Switch action — never trap the user)
- **Forgiveness over nagging:** Provide easy Undo for reversible actions; reserve confirmation dialogs strictly for irreversible destructive actions.

### 6. Accessibility & Reduced Preferences (Mandatory)
Every component must respect system accessibility settings:
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 150ms !important;
    scroll-behavior: auto !important;
  }
}
@media (prefers-reduced-transparency: reduce) {
  .apple-toolbar {
    backdrop-filter: none !important;
    background: var(--bg-elevated) !important;
  }
}
```
- Always provide visible keyboard focus (`:focus-visible` with `3px` outline and `2px` offset) and full ARIA semantics (`aria-expanded`, `aria-controls`, `role="status"`).
