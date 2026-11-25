# STYLE_GUIDE.md: dashboard look and feel

Version 0.1 · 2026-11-24. Taken from the demo build (orbit-envision-demo, branch mvp-scope, src/index.css). The demo sets the target for polish. The data still comes only from repo files.

## Tokens (from the demo)
| Token | Value | Use |
|---|---|---|
| bg | #05080f | Page background |
| surface | #0a1020 | Cards and panels |
| border | #1e2d45 | Dividers, card edges |
| cyan | #00d4ff | Primary accent, links |
| green | #00ff88 | PASS, healthy |
| amber | #ffb800 | WARN, needs a human |
| red | #ff4757 | FAIL, blocked |
| purple | #a855f7 | AI or agent output |
| text | #e2e8f0 | Body |

Fonts: Segoe UI stack for text, Consolas for IDs and code. No web fonts, no icon libraries (matches the canonicalizer do-not-build list).

## Rules
1. Status always shows as color plus a word (PASS, WARN, FAIL). Never color alone.
2. One card per model or per gate. Cards use surface, a 1px border, and a cyan accent only on the selected item.
3. Agreement and spread: show each criterion's rating per model side by side, and the spread (max minus min) as a number.
4. Every number links to its source file.
5. AI-produced content carries a purple "AI" badge. Human decisions carry none.
6. Screens react on change: new file arrives, the row appears and the totals update. No animation beyond a brief highlight.
7. Print view: white background, black text, hide controls (as the demo does).

## Not copied
Demo seed data, fictional names, and anything that implies a result the files do not contain.
