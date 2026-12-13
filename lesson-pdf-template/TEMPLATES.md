# AIVEB PDF template library
All templates share one brand system (builder.py: brand CSS, icons, 3D Nico, QR, closing Create/Sell/Deliver pages).

| # | Template | File | Use |
|---|---|---|---|
| 1 | Lesson Guide | builder.py | Every Classroom lesson: cover, 60-seconds, step cards, prompts, mission, brand pages |
| 2 | Video Breakdown | breakdown.py | Weekly Breakdowns: verdict, chapter map, what to steal, turn it into paid work |
| 3 | Niche Pack | nichepack.py | Sales-led giveaway per niche: 8 clips, 10 hooks, packages + prices, outreach messages, week-one plan |

## Layout law (applies to every template)
No page may end with a blank lower half. Fill it or shrink the page count:
- page content sits in an absolute flex column (`.pagefill` / `.stepwrap`) between header and footer;
- grids of cards use `grid-auto-rows:1fr` so cards stretch;
- any leftover space takes the ruled `.fillnote` Notes block (`.fnbody` rules repeat to any height);
- pages of step cards are balanced (4 steps = 2+2, never 3+1).

## CTA policy (Rehan, 13 Dec)
Free giveaway PDFs are sales-led: a CTA band on most pages plus the three closing brand pages. The CTA always sits *after* the value on that page, never before it. Lesson guides stay quiet (footer + closing pages only).

## Still to build
Client Kit (service menu, proposal, call script, monthly report) · Swipe File / Prompt Pack · Challenge Workbook for Etsy · Template Drop one-pager.
