---
name: ui-ux-design
description: How to design screens and flows for web and mobile: goals, states, layout rules, wording and accessibility, and how to show them to the user before building. Use before building anything people see.
---

# UI and UX design

For visual style (type, colour, character) also read skill `omni-frontend-design`. This skill covers what the screens must do.

## 1. Start from the person

For each screen write one line: who is here, what they want, and the one action that matters most. If a screen has two main actions, it is probably two screens.

## 2. Draw the flow before the screens

Include the first visit, coming back, making a mistake, giving up halfway and success. Count the steps to the goal and remove those that serve us instead of the user.

## 3. Design every state

| State | What to show |
|---|---|
| Empty | What will be here and the first step |
| Loading | The shape of what is coming. Nothing for very short waits |
| Error | What happened, what to do, and keep what they typed |
| Partly working | What still works |
| No permission | Why, and who can help |
| Success | What changed and what comes next |
| Too much | 1,000 rows, very long names, large text setting |

## 4. In an old project

Collect the existing colours, sizes, components and words first. Reuse them. A new style is a decision for the user.

## 5. Small set of rules

Define names, not loose values: background, text, main action, danger, border; four to six text sizes; one spacing scale; corner and shadow; each component with normal, hover, focus, pressed, disabled and loading.

## 6. Words

Buttons say what happens: "Save changes", not "Submit". Errors say how to fix it: "Enter a date after today". Same word for the same thing everywhere. Leave room for longer languages, and check right-to-left when needed.

## 7. Works for everyone

- Normal text needs contrast of at least 4.5:1, large text and controls 3:1.
- Never use colour alone to give meaning.
- Everything works with a keyboard, in a sensible order, with visible focus.
- Each field has a real label. Placeholder text is not a label.
- Touch areas: about 44 points on iOS, 48 dp on Android, and at least 24 CSS pixels on the web.
- Respect the reduced motion and larger text settings.
- The page works when zoomed to 200%, and on a 320 pixel wide screen without scrolling sideways.

## 8. Mobile

Main actions within reach of the thumb. Follow each system's way of going back. Plan for keyboard, notch, rotation, no network and denied permissions.

## 9. Avoid tricks

No hidden costs, no pre-ticked extras, no buttons that shame, and leaving is as easy as joining.

## 10. Show before building

Show the user the main screens as simple drawings or a clickable page. Ask about style and brand as questions with options. Building starts after they agree.
