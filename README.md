# Seven Grill Sports Bar

Website and marketing materials for **Seven Grill Sports Bar**, an independently owned sports bar and grill in Port Charlotte, FL.

> **Orange design option.** This repo is the orange version of the December 2026 site (copied from Red7's `website-update-dec-2026` branch). Same pages, content and features; only the colors change: orange `#FF6B00` with gold `#FFB800` on charcoal in dark mode, and a darker burnt orange `#B04500` in light mode and on printed sheets so text stays readable on cream. The logo images are unchanged. The PDFs in `pdf/` were not regenerated and still show the red colors.

## Website

| File | What it is |
|---|---|
| `index.html` | The main website. It loads its menu and specials from `content/`, so view it through the live site or a local web server (`python3 -m http.server`), not by double-clicking the file. |
| `server_cheat_sheet.html` | Server Playbook, a quick reference for staff |
| `admin/` | Manager login at `/admin` (Sveltia CMS). Managers sign in with GitHub and edit hours, Happy Hour, specials, Game Day, events, the menu, photos, business info and all page wording. Saves are drafts with a Netlify deploy preview until published. Settings in `admin/config.yml`; setup steps in `OWNER_GUIDE.md` section 3, Step 5 |
| `content/` | The site's editable content as JSON (`hours`, `happy-hour`, `specials`, `events`, `menu`, `photos`). The pages read these on load; `/admin` saves to them |
| `content/business.json`, `content/text/` | Business info (name, address, phone, Facebook) and every other piece of page wording, applied by `assets/site-text.js`. Empty or missing = the original wording in the page. After changing page text in code, run `node tools/build_text.js` to refresh the wording lists (edits are kept) |
| `schedule.html` | Game Schedule page (Schedule tab): NFL, NBA and MLB games for today + 7 days, live from ESPN's free public feed (no key) |

## Brand and content

| File | What it is |
|---|---|
| `seven_grill_brand_voice.md` | Brand voice guide: tone, audience, key messages |
| `seven_grill_menu_current.md` | Current menu as text, from the owner's photos, plus specials and happy hour |
| `seven_grill_menu_copy.md` | Menu descriptions |
| `images/` | Owner photos, promo images and menu photos (see `HANDOVER.md` section 6) |
| `seven_grill_logo_spec.md` | Exact logo spec: colors, typography, web guide (current) |
| `seven_grill_logo.png` | Original full-size logo (made in Gemini) |
| `assets/` | Website copies of the logo: full image, tab icon, home-screen icon, and `logo-mark-flicker.gif` (header medallion with the flame flickering) |
| `OWNER_GUIDE.md` | Website owner's guide: Netlify hosting, everyday updates, domain, business email, Google Business Profile. PDF copy in `pdf/owner-guide.pdf` and webpage `owner-guide.html` (rebuild both with `python3 tools/make_owner_guide.py`) |
| `pdf/` | `seven-grill-menu.pdf`, `server-playbook.pdf` and `owner-guide.pdf`, with clickable links (website, specials, schedule, call, directions, Facebook). Rebuild with `node tools/make_pdfs.js` after menu changes |
| `tools/make_flame_gif.py` | Rebuilds the flame GIFs from the exact logo images (only the flame moves): `assets/logo-mark-flicker.gif` (medallion, used in header), `assets/logo-lockup-flicker.gif` (medallion + lettering, transparent), `assets/logo-full-flicker.gif` (whole original image) |
| `HANDOVER.md` | Detailed handover: files, changes, open items |
| `archive/` | History only, not used by the site: the March 2026 project log (`SESSION_UPDATES.md`), the earlier site code (`seven_sports_bar_grille_code.md`) and the original website plan (`seven_grill_website_blueprint.pdf`) |

## Quick facts

- **Hours:** Sun–Thu 11 AM – 9 PM, Fri–Sat 11 AM – 10 PM
- **Happy hour:** every day, 2 – 6 PM
- **Price range:** $10–20 per person
- **Seating:** 130 seats plus a private room (~10)
- **Screens:** 10 large-screen TVs

## License

See `LICENSE`.
