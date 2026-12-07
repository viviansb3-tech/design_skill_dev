---
name: ridgefield-site-guidelines
description: Visual and UX rules for Ridgefield Academy web pages (login, sign-up, forgot/reset password, then the rest of the site). Use when building or reviewing any screen so the site stays modern, consistent and easy to navigate.
---
# Ridgefield Academy site guidelines

Reference build: `applicante-site.html` (published demo). Match it before inventing anything new.

## Matte finish (applies to everything)
The look is flat and calm, like printed paper: no gloss.
- **No gradients, glows, glass blur, or glossy highlights.** Use flat colour only.
- **No drop shadows.** Separate things with 1px borders and a change of surface colour.
- **No lifting or bouncing buttons.** Hover darkens the colour about 8%; pressed darkens about 15%.
- **Off-white, never pure white:** text on dark surfaces is warm `#F4F1EA`, button text `#F6F3EC`. Pure `#FFFFFF` and pure black are not used anywhere.
- **Dusty, chalky colours** with low saturation (below), like painted paper, never neon or glossy.
- **Paper grain:** a very fine noise texture at 8% opacity over the whole page. It must not be visible as a pattern, only felt.
- **Muted, slightly warm colours** (below). Backgrounds are warm off-white, never pure white or pure black.
- Focus is a flat 2px blue border on fields and a 3px orange outline on everything else.
- Decorative shapes come only from the logo (see Ridgefield patterns), always flat and unblurred.

## Palette (from the logo, matte versions)
| Role | Light | Dark | Use |
|---|---|---|---|
| Blue | `#4A6F8A` | `#8AA6BB` | Primary buttons, links, active nav |
| Orange | `#B98A55` | `#C4A074` | Accents only: focus ring, warning bars, meter mid-step. Never small text |
| Green | `#7D8A5C` | `#9AA684` | Success, strong-password step |
| Ink | `#2B3338` | `#E2E3E1` | All body text |
| Muted | `#565D62` | `#979EA3` | Sub-text, hints |
| Page | `#E7E3DB` | `#1C1F21` | Page background |
| Card | `#EEEBE4` | `#24282A` | Cards, nav pill |
| Field | `#DFDAD1` | `#2C3134` | Input background |
| Line | `#CFC9BE` | `#3A4044` | Borders |
| Error | `#8F4A42` | `#D9A098` | Errors only |
| Brand panel | `#3A5568` flat | same | Left panel on every page |

Define everything as CSS variables on `:root`; redefine for dark under `prefers-color-scheme`. The brand panel stays the same in both modes.

## Ridgefield patterns (taken from the logo)
The logo is two figures rising from an open book. Every decorative element comes from it. Do not invent other motifs.

**The three elements**
- **Open book (green):** two sweeping pages meeting in a centre point. Used as the base of a composition, the "ground" things grow from.
- **Learner (blue):** a curved, reaching arc with a round head. Used for the learner or supported side.
- **Teacher/achiever (orange):** a tall, tapering upward stroke with a round head. Used for growth and achievement.
- **Heads are always perfect circles**; strokes are smooth, tapered curves. No sharp corners, no outlines, no hatching.

**Where each pattern is used**
1. **Brand panel mark (on top of the panel waves):** the logo’s own figures and book, traced as flat shapes and placed along the bottom of the left panel, full width and cropped to the panel. Blue appears as a lighter tint (`#A8B9C6`) so it reads on the dark panel; orange `#C19A6B`; green `#9FAB82`. Hidden on phones.
2. **Dot bullets:** list bullets are 10px circles cycling orange, blue, green (the heads).
3. **Active states:** blue marks "where you are" (nav, selected item); orange marks "what needs a look" (focus, warnings); green marks "done or good" (success, strong password).
4. **Empty states and illustrations:** only ever a simplified version of the book-and-figures mark in a single flat tint. No stock cartoons.
5. **Page transitions or loaders:** two circles (blue and orange) rising and settling, on a green line. Keep it under 250ms; static if reduced motion is on.
6. **Documents:** a thin green-and-blue line sits along the bottom of Word reports and letters.

**Background waves (the main pattern)**
Patterns live in the background, never on top of content. They are the logo’s flowing curves drawn as thin, calm lines. Less is more: if a page feels busy, remove a line.
- **Shape:** long, smooth, gently wavy lines that taper to a fine point at both ends, like a pen stroke. Built from a long swell plus a faint secondary curve. No straight lines, no hard corners, no loops.
- **Thickness:** hairline to thin only. Page background lines are 6 to 16px at their widest point; brand-panel lines 9 to 22px. Never wider.
- **Count:** page background has three lines along the bottom (green thickest, then blue, then orange thinnest, spaced about 40px apart) and two along the top edge (blue and green). Brand panel has three lines. No more.
- **Space:** bottom group fills at most 30% of the height, top group at most 14%. Lines never overlap each other.
- **Opacity:** page lines about 45 to 55% of their colour on the page background, brand-panel lines 30 to 50%. Flat fills only, no blur or gradient. Text over them must still pass 4.5:1.
- **Colours** use the palette variables so dark mode switches automatically.
- **Crop, don’t squash:** lines keep their natural proportions and crop at the edges on narrow screens.
- **Placement:** anchored to the bottom and top edges, never behind form fields, buttons or long text. Pages where content reaches the bottom may drop the bottom group.
- **Ghost mark:** one very large, very faint traced logo (about 440px, 5% opacity) bleeding off the bottom-right corner of the page background, never rotated or recoloured. Shrinks to about 260px on phones. No second ghost.
- **Phones:** page-background lines and ghost mark stay; brand-panel lines are hidden with the panel.
- **Documents:** one thin green-and-blue line along the bottom edge of the page in Word reports and letters.
- **Same pattern on every page:** reuse identical lines so the site feels like one place.

**Rules**
- Colours never swap roles: blue = learner and action, orange = growth and attention, green = ground and success.
- Never rotate, mirror, outline, or recolour the figures except the blue tint on dark backgrounds.
- Never place the mark behind text; it sits in its own area, with at least 24px clear space from any copy.
- One mark per screen.

## Layout
1. **Split screen.** Left: brand panel (flat deep blue `#3A5568`, logo on an off-white rounded tile, one headline, one line of copy, up to three outlined chips, and the traced logo mark along the bottom; see Ridgefield patterns). Right: one task.
2. **Pill navigation** top-right: Sign in, Create account, Guidelines. Current page filled blue (`aria-current="page"`).
3. Same panel, nav and footer on every page. Only the right-hand content changes.
4. Every page links onward: sign in ↔ create account; forgot → reset → sign in. No dead ends.
5. Content width: forms 400px, reading pages 640px. Page padding 32px (20px on phones).
6. **Phones (≤880px):** brand panel shrinks to a slim logo bar; form comes first.

## Type and shape
- Font: Plus Jakarta Sans, fallback system-ui. Weights 400, 600, 700, 800 only.
- **Wordmark:** "Ridgefield Academy" is always set in DM Serif Display (fallback Georgia), 26px, regular weight, white on the brand panel and navy on light backgrounds. Use it only for the school name; never for headings or body text.
- H1 34px / 800 / -0.03em tracking; body 16px / 1.55; labels 14px / 600.
- Radius: fields and buttons 12px, cards 14px, nav and chips fully round.
- Flat surfaces separated by 1px borders; no shadows and no glassmorphism.

## Forms
- Visible label above every input; placeholder only for format hints.
- Fields 52px tall, filled (`--field`) with a 1.5px `--line` border; hover darkens the border; focus = flat blue border, no glow.
- Validate on blur, clear the error as the user types, say how to fix it, never blame.
- One primary button per screen: flat blue, 54px, verb-first (Sign in, Create account, Send reset link, Save new password). No shadow, no lift.
- Password fields: Show/Hide toggle inside the field. New-password fields add a 4-segment meter: red, orange, blue, green.
- Forgot-password never reveals whether an email has an account.
- Correct `autocomplete` values on every field.

## Messages
- Success note: green left bar on a flat soft-green surface. Warning or demo note: orange left bar on soft orange.
- Error text sits under the field, 13.5px, never colour alone.

## Quality bar
- Visible keyboard focus (orange outline), text contrast ≥ 4.5:1, touch targets ≥ 44px.
- Motion: short fade/slide (≤250ms) only; honour `prefers-reduced-motion`.
- Works from 375px up with no sideways scroll; respects safe-area insets on phones.

## Behaviour by device
The same pages and the same rules apply everywhere. Only layout and input style change. Breakpoint: **880px**. At or below it use the phone rules, above it use the website rules.

### On the website (desktop and tablet landscape, above 880px)
- **Layout:** split screen, brand panel left (about 45%), task right. Panel and nav stay in view on every page.
- **Navigation:** pill nav top-right. Hover shows a text-colour change; active page is filled blue. Footer line sits at the bottom of the right column.
- **Forms:** centred in the right column at 400px wide. Pressing Tab moves through fields, "Show" toggle, then the button; Enter submits. Focus ring is always visible.
- **Pointer feedback:** hover states on links, nav items, fields and buttons (colour change only). Cursor is a pointer on every clickable thing.
- **Content pages** (Guidelines, later news and policies): 640px reading width, never full-bleed text.
- **Brand panel:** shows headline, one line of copy and the three chips. Decorative circles may overlap the edge of the panel, never the form.
- **Scroll:** page scrolls normally; the right column grows, the panel stays full height.

### On the phone (880px and below)
- **Layout:** one column. The brand panel collapses to a slim bar with the logo and school name only. No headline, copy or chips. The form is visible without scrolling.
- **Navigation:** the pill nav is centred under the logo bar and stays on one line (labels: Sign in, Create account, Guidelines). Tapping a tab changes page instantly and scrolls to the top.
- **Touch:** every tappable item is at least 44px tall; fields are 52px, buttons 54px, with at least 8px between targets. No hover-only information; anything shown on hover must also be visible without it.
- **Keyboard:** each field sets its type and `autocomplete` so the right keyboard opens (email keyboard for email, password manager offer for passwords). Fields stay above the on-screen keyboard; the focused field scrolls into view.
- **Forms:** full width with 20px side padding. One primary button, full width, always reachable. Errors appear under the field and the first invalid field is focused after a failed submit.
- **Screen edges:** respect safe-area insets (notch, home bar); nothing sits under system bars.
- **Orientation:** works in portrait and landscape; in landscape the bar stays slim and the form scrolls.
- **Text:** body never below 16px (smaller sizes make iPhones zoom into fields). H1 drops to 28px.
- **Motion:** same short fade; no hover effects.
- **Network:** buttons show a pending state while working and are disabled to prevent double taps; failures say what happened and offer a retry.

### Same on both
- Same colours, wording, validation rules, password meter and page flow.
- Dark mode follows the device setting.
- Reduced-motion setting turns off all animation.
- Back button and links go to the previous step, using plain hash links such as `#login`, `#signup`, `#forgot`, `#reset`, `#guidelines`.

## Roles and access
- Four roles: **Learner, Parent/Guardian, Teacher, Admin**. Sign-up asks "I am a…" first; the rest of the form follows from the answer.
- Parents are linked to one or more learners (by learner number plus a school-approved code). Teachers and admins are invited or approved by the office, never self-approved.
- Each role sees only its own data. A parent sees their own children, a teacher sees their classes, a learner sees themselves.
- The signed-in header shows the person's name, role and a sign-out control. Parents with several children get a child switcher in the header.

## Signed-in screens
**Home (dashboard)**
- One screen per role, same card style as the login card. Top row: greeting and today's date. Then 3 to 6 cards, most important first.
- Learner: today's timetable, upcoming tests and deadlines, latest results, notices.
- Parent: child summary, results, attendance, fees or forms due, notices, contact the school.
- Teacher: today's classes, mark entry, attendance, messages.
- Admin: enrolments, approvals, notices, reports.

**Navigation after login**
- Website: left sidebar (icons plus labels), brand colour for the active item, pill nav is dropped. Maximum 7 items; group the rest under "More".
- Phone: bottom tab bar with 4 to 5 items (Home, Results, Calendar, Messages, More), 56px tall, icon plus label, active tab in blue with an orange dot.
- Same item names and order on both. Current page always visible in the title and in the nav.

**Lists, tables and cards**
- Website tables: sticky header, zebra-free (use lines), row hover, 48px rows, sort and filter above the table.
- Phone: tables become stacked cards showing the 2 or 3 most important fields; tap opens the detail page.
- Results and marks use plain numbers with a coloured chip: green (pass or on track), orange (needs attention), red only for errors, not for marks.
- Detail pages have a back link, a title, then content in cards. One primary action per page.

## States every screen must handle
- **Loading:** skeleton blocks for anything over 1 second, nothing for under 100ms, a small inline spinner in between.
- **Empty:** a short plain sentence saying what will appear here and one button to get started (for example "No results yet. They appear here once your teachers publish them."). No cartoons.
- **Error:** say what happened and what to do next, with a Try again button. Never blame the person. Keep their typed data.
- **Offline or slow:** show a banner "You’re offline. Changes will send when you reconnect." Do not lose input.
- **Success:** a green note or short toast, one line, that fades after 4 seconds and never covers the navigation.
- **No access:** say the page isn’t available for their role and link back to Home.

## Security and safety
- Passwords: at least 8 characters; reject common passwords; never show or email them back.
- Lock for 15 minutes after 5 failed sign-ins; show a calm message, not the reason a specific account exists.
- Sessions end after 30 minutes of inactivity on shared devices and after 30 days on "Remember me" devices. Warn one minute before ending.
- Offer two-step verification for teachers and admins; required for admins.
- Under-18 learners: the account is created with a parent or school, no public profile, no direct messages between learners, and no marketing.
- Password reset links expire after 30 minutes and work once.
- Comply with South Africa’s POPIA: collect only what the school needs, say why on the form, and let parents see and correct their child’s data.
- Never put learner names, results or IDs in page addresses or browser storage.

## Content and wording
- **Tone:** warm, clear, respectful, plain English. Short sentences. Address people as "you". No jargon, no exclamation marks except in celebrations.
- **School motto and tagline:** to be confirmed by the school. Until then use "Where every learner rises." as a placeholder only.
- **Languages:** English first; layout must allow Sesotho and isiZulu (text can run about 30% longer; no fixed-width buttons or labels). Language switcher goes in the header and the choice is remembered.
- **Formats:** dates as 19 November 2026 (or 19 Nov on small spaces); 24-hour time; South African rand as R1 250,00; phone numbers as 051 123 4567.
- **Names:** use the person’s own name in full; never truncate surnames.
- **Buttons:** verb-first. Never "OK", "Submit" or "Proceed".

## Accessibility
- Target **WCAG 2.2 level AA**.
- Contrast: text 4.5:1, large text and icons 3:1; never use colour alone (add an icon or word to green, orange and red states).
- Every control works by keyboard and shows focus; focus moves into dialogs and returns after.
- Screen readers: headings in order, labels on every field, `aria-current` on the active page, errors announced when they appear.
- Text can be zoomed to 200% without losing content or sideways scrolling.
- Touch targets at least 44px.
- Images that carry meaning have alt text; decorative ones have none.

## Logo
- Use the full-colour logo (blue and orange figures, green book) on white or very light backgrounds.
- On dark or coloured backgrounds, place it on a white rounded tile (as on the brand panel) rather than recolouring it.
- Clear space equal to the width of one figure’s head on every side. Minimum size 32px high on screen.
- Never stretch, recolour, rotate or add shadows to the logo.
- Keep two versions: symbol only (for icons, favicons, stamps) and symbol with "Ridgefield Academy" beside it (for headers and documents). The symbol-only file is the one currently uploaded; a transparent PNG or SVG of both is still needed.

## School documents
- Word documents (report, exam template, letters) use the same palette: blue headings, orange only as a thin rule or accent, navy body text, green for positive notes.
- Header: logo with the school name, a thin blue rule beneath. Footer: school contact line and page number.
- Same font family rules: if Plus Jakarta Sans isn’t installed, use Calibri or Arial.
- Student reports keep their existing rules (principal’s comment only, no Change column).

## Before anything ships
1. Check every page at 375px, 768px and 1280px, in light and dark mode.
2. Tab through every page with the keyboard only.
3. Test with a screen reader on one key flow (sign in, then check results).
4. Confirm each role sees only its own data.
5. Replace all demo behaviour with a real backend (accounts, saved data, emailed reset links) and remove "Demo only" notes.
6. Have the school confirm the motto, contact details and the language list.
7. Run automated site-wide design consistency verification:
```sh
python3 .agents/skills/design-security/scripts/audit_design_consistency.py
node tests/matte-guidelines-verification.test.cjs
```

## 5 Spacing Rules (Strict Layout Rhythm)
1. **Pick one scale**: Only `8px`, `16px`, `24px` (`--rf-space-1`, `--rf-space-2`, `--rf-space-3`). No random spacing numbers.
2. **Group things**: `8px` inside a group (`gap: 8px`), `24px` between groups (`margin-bottom: 24px` / `gap: 24px`).
3. **One margin**: Everything in a stack starts on the exact same vertical alignment line.
4. **Equal padding**: Uniform padding on every side of a card (`padding: 16px` or `padding: 24px`).
5. **Room for thumbs**: Buttons at least `48px` tall (`min-height: 48px`; primary CTAs `54px`) with `8px` gap between adjacent buttons.
