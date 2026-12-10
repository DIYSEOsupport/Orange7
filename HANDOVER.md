# Seven Grill Sports Bar: Website Handover

**Date:** December 5, 2026
**Repository:** https://github.com/DIYSEOsupport/7
**Working branch:** `website-update-dec-2026`. All work is here, one commit per change, so any change can be undone with `git revert <hash>`.
**Live branch:** `main`. It hasn't changed and is still the October 27 site (`03b02e7`). Nothing on the working branch is live yet. No pull request has been opened, and nothing will be merged until the owner asks.

---

## 1. Business facts

| Item | Value |
|---|---|
| Name | Seven Grill Sports Bar |
| Address | 1100 El Jobean Rd Unit 128, Port Charlotte, FL 33948 |
| Phone | 941-979-8657. It's on every promo image and is now used on every page, Server Playbook included. |
| Email | SevenGrillPortCharlotte@gmail.com (from the nachos promo) |
| Facebook | facebook.com/profile.php?id=61585700823777 · handle @SevenGrillSportsBar |
| Hours | Sun–Thu 11 AM–9 PM, Fri–Sat 11 AM–10 PM (confirmed from Facebook) |
| Happy hour | Every day, 2–6 PM: $1 off drafts, $1 off wells, $3 off buckets |
| Weekly specials | Tue Nachos $9.99 · Wed Burger Day $9.99 · Thu Quesadilla Day $9.99 (dine-in only) |
| Game Day specials | During any game: $14 buckets (Bud, Bud Light, Ultra), $20 buckets (NÜTRL/Surfside), 90¢ wings, $18 appetizer sampler, $10 spinach & artichoke dip, $10 chili cheese fries |
| One-time event | Bike Night, Monday Dec 7, 5–8 PM, in the parking lot |
| Website support | DIYSEO · 941-500-3707 · DIYSEO.support@gmail.com |

---

## 2. What the site does now

- **Pages:**
  - `index.html`: home page with the menu, specials, happy hour, games calendar and visit info.
  - `schedule.html`: Schedule tab with NFL, NBA and MLB games for today plus 7 days, from ESPN's public feed.
  - `server_cheat_sheet.html`: the Server Playbook for staff.
- **Header:** the animated flame medallion (`assets/logo-mark-flicker.gif`) and the lettering (`assets/wordmark.webp`), with the nav tabs underneath. The red ticker shows today's special, happy hour and live scores.
- **Phone layout:** works now; all pages have a viewport tag.
- **Manager login (`/admin`):** runs on Sveltia CMS, with GitHub sign-in through Netlify.
  - Managers edit hours, Happy Hour, specials, Game Day, events, the menu, photos, the business info, and every word on the pages.
  - Saves become drafts with a Netlify preview, and go live when Publish is clicked.
- **Editable content:**
  - `content/*.json` holds the menu, specials, hours, events, happy hour and photos.
  - `content/business.json` holds the name, address, phone and Facebook link.
  - `content/text/*.json` holds all the page wording. `assets/site-text.js` applies it when a page loads.
  - If a field is empty or a file is broken, the page shows the original wording, so a bad edit can't break it.
- **Photos:** labeled placeholders show the file name of the intended photo (for example "Photo: burger-sweet-potato-fries.jpg").
- **PDFs** (`pdf/`):
  - `seven-grill-menu.pdf` and `server-playbook.pdf`, rebuilt with `node tools/make_pdfs.js`.
  - `owner-guide.pdf`, rebuilt with `python3 tools/make_owner_guide.py`.

> The pages load their content from JSON files, so they must be viewed over http(s), on the live site or with `python3 -m http.server`. Opening `index.html` straight from disk shows a "didn't load" message.

---

## 3. Files

### Website
| File | What it is |
|---|---|
| `index.html`, `schedule.html`, `server_cheat_sheet.html` | The three pages |
| `owner-guide.html` | Owner's guide as a webpage (built from `OWNER_GUIDE.md`, don't edit by hand) |
| `admin/index.html`, `admin/config.yml` | Manager login and its settings |
| `content/` | Editable content (see section 2) |
| `assets/site-text.js` | Applies the editable wording and business info. `NAP0` holds the defaults written into the pages. |

### Images in use (`assets/`)
| File | Used for |
|---|---|
| `logo-mark-flicker.gif` | Header medallion with the flame flickering |
| `logo-mark.png` | Still medallion: Server Playbook, `/admin`, owner guide cover, and the source for the GIFs |
| `wordmark.webp` | "SEVEN GRILL / SPORTS BAR" lettering |
| `logo-full.jpg` | Whole logo: footer, link previews |
| `favicon.png`, `apple-touch-icon.png` | Browser tab and phone home-screen icons |
| `diyseo-logo-small.gif` | Animated DIYSEO logo (spinning arrow) on the owner guide webpage |
| `diyseo-logo-wide.png` | DIYSEO logo with a transparent background, used in the owner guide PDF. It is an exact copy of `form-header-logo.png` from the DIYSEOsupport/intake-form repo. |

### Tools (`tools/`)
| File | What it does |
|---|---|
| `build_text.js` | Rebuilds `content/text/*.json` from the pages. **Run it after any change to page text in code.** Edits made at `/admin` are kept, and any edit whose original text is gone is listed. |
| `make_pdfs.js` | Rebuilds the menu and Server Playbook PDFs |
| `make_owner_guide.py` | Rebuilds `pdf/owner-guide.pdf` and `owner-guide.html` from `OWNER_GUIDE.md` |
| `make_flame_gif.py` | Rebuilds the flame GIFs from `seven_grill_logo.png`, `logo-mark.png`, `wordmark.webp` and `flame-mask.png` |

### Documents
| File | What it is |
|---|---|
| `HANDOVER.md` | This document |
| `OWNER_GUIDE.md` | Owner's guide: Netlify hosting, everyday updates, domain, business email, Google Business Profile, help contact |
| `README.md` | Project overview and file guide |
| `seven_grill_menu_current.md` | Current menu as text, plus specials and happy hour |
| `seven_grill_menu_copy.md` | Menu descriptions and social post copy |
| `seven_grill_brand_voice.md` | Brand voice guide |
| `seven_grill_logo_spec.md` | Current logo spec (colors, typography, web guide) |
| `seven_grill_logo.png` | Master logo: the owner's original, with only the Gemini watermark covered |
| `images/` | Owner photos and promo images (section 6) |
| `archive/` | History only: the old project log, the earlier site code and the original website plan (section 7) |

---

## 4. Owner's guide PDF

`pdf/owner-guide.pdf` has 20 pages: the cover, then pages 1–19, with the linked table of contents on page 1. Each section starts on a new page. **It has been sent to the owner for review, and we're waiting for feedback.**

**How the PDF is built:** `tools/make_owner_guide.py` turns the markdown into HTML and prints it with Playwright. It renders the cover separately and merges it in with `pypdf`, and fills in the table-of-contents page numbers in a second pass. PDF viewers label the cover "Cover" and number the pages after it from 1.

**Cover:**
- Cream background (`#f6efd9`) with thin red stripes at the top and bottom, and no dark area, no footer and no page number.
- From top to bottom:
  - the medallion;
  - the lettering;
  - "Website Owner's Guide" (Big Shoulders 900, 36pt), centered vertically between the lettering and the DIYSEO block;
  - the DIYSEO block: the logo and slogan in one row, with `941-500-3707 · DIYSEO.support@gmail.com` underneath.

**Footer on every other page:**
- The page number "x / N" is centered *above* the red line.
- Below the line on the left: the DIYSEO logo and slogan.
- Below the line on the right, right-aligned: the phone and email in Inter SemiBold, cog blue, with an orange dot between them.
- No "Owner's Guide" label, no "Website by DIYSEO" and no website link.

**Technical details to keep:**
- **The slogan is SVG text on fixed baselines.** "No budget." is orange `#dc763a`, "No tech skills." is cog blue `#446386` and "No problem." is dark navy `#1c2d3d`, all in Inter 800. The owner asked several times for the lines to be perfectly level and evenly spaced, and only the SVG version achieves that. Don't switch it back to HTML text or the image.
- The footer template needs `-webkit-print-color-adjust:exact`, or the orange prints brown.

**DIYSEO brand:**
- Colors: Cog Blue `#446386`, Dark Navy `#1c2d3d`, Cream `#f6efd9`, Orange `#dc763a`.
- Font: Inter.
- The slogan source image is `slogan-email.png` on Drive.

**Guide wording rules:** the business pays for everything. Recommend only paid plans, and never suggest free options, but don't say in the guide who pays. Netlify Pro was chosen.

**Webpage version (built December 5):** `owner-guide.html` at the repo root, made by the same script from `OWNER_GUIDE.md`. Add `--web-only` to rebuild just the webpage.
- It keeps the PDF look: a full-screen cream cover with the same layout, a linked table of contents, and "Back to contents" after each section.
- It uses the animated logos for both brands: `assets/logo-mark-flicker.gif` and `assets/diyseo-logo-small.gif` (the DIYSEO spinning arrow, an exact copy of `logo-small.gif` from Drive).
- The phone and email are clickable on the cover and in the footer. There is no DIYSEO website link.
- It works on phones, and it's marked `noindex` so Google won't list it.
- Once `main` is merged and live, it will be at `/owner-guide.html`.

---

## 5. Before go-live (to do)

1. **Repo transfer.** Set `repo:` in `admin/config.yml` (currently `OWNER/REPO`) to the owner's repo.
2. **Sign-in setup.** Create the GitHub OAuth app (callback `https://api.netlify.com/auth/done`) and install it in Netlify (Access & security → OAuth). Then add managers as GitHub collaborators.
3. **Domain.** Replace the `diyseosupport.github.io/7` links once the domain is bought.
4. **Merge** the working branch into `main`, only when the owner says so.
5. **Real photos.** Swap each placeholder for its photo from `images/`. Save credits: don't process or optimize these images until they're placed.
6. **Test the live ESPN feed** (schedule and ticker scores) on the live site.
7. **Check with the owner:**
   - the "fan favorite" picks (`FAVS` in `index.html`) are placeholders;
   - Game Day: every weekend is marked on the calendar for now;
   - remove the Bike Night card after Dec 7;
   - the owner's response to the owner guide PDF.
8. **Still unknown:** the story behind the name, owner names, opening date, and Instagram and TikTok handles.
9. **Delete the old branch** `claude/wonderful-goldberg-4pk25d` on GitHub when possible. It is an exact copy of `website-update-dec-2026` from before the rename and is not live. Deleting it from here was refused (403), and the owner could not delete it from their phone either.

---

## 6. Owner images (`images/`, about 3.4 MB)

| File | What it shows |
|---|---|
| `burger-sweet-potato-fries.jpg` | Burger with grilled onions and sweet potato fries |
| `buffalo-chicken-wrap-fries.jpg` | Buffalo chicken wrap with seasoned fries |
| `nachos-burger-onion-rings.jpg` | Loaded nachos, burger and onion rings |
| `cocktail-grapefruit-logo-glass.jpg` | Cocktail in a glass printed with the original line-art logo |
| `promo-nachos-tuesday.jpg` | Tuesday nachos, $9.99 |
| `promo-burger-days-wednesday.jpg` | Wednesday burger day, $9.99 |
| `promo-quesadilla-day-thursday.jpg` | Thursday quesadilla day, $9.99, dine-in only |
| `promo-happy-hour-2-6pm.jpg` | Happy hour, every day 2–6 PM |
| `promo-football-specials.jpg` | Game Day specials (any game) |
| `event-bike-night-dec-7.jpg` | Bike Night, Dec 7 (one-time) |
| `flyer-great-food-full-bar.jpg` | General flyer with the line-art logo and a Facebook QR code |
| `facebook-profile-bio.jpg` | Facebook profile: "EAT. DRINK. CHEER. REPEAT." |
| `menu-photo-starters-wings-nachos-salads.jpg`, `menu-photo-burgers-handhelds-sides-entrees.jpg` | Printed menu pages |

There is also an original line-art logo (a circle with a crossed knife and fork, a flame and the name) on the glassware and the flyer. It is different from the brass medallion.

---

## 7. Cleanup (deleted and archived files)

Everything stays in git history, so anything removed can be restored.

### Deleted December 5 (owner approved)
`assets/diyseo-logo.png`, `menufront.jpeg`, `barmenu.jpeg`, `7logo.md` and `NOTES_NEXT_HANDOVER.md`. They're still in git history if ever needed. Start a new notes file when there's something to save for the next handover.

### Archived December 5 (moved to `archive/`)
| File | What it is |
|---|---|
| `archive/SESSION_UPDATES.md` | March 2026 log. It lists about 20 files that aren't in this repo, and its placeholders are now in section 5. |
| `archive/seven_sports_bar_grille_code.md` | Older version of the site code |
| `archive/seven_grill_website_blueprint.pdf` | Original website plan |

### Keep, but note
| File | Why |
|---|---|
| `assets/logo-lockup-flicker.gif`, `assets/logo-full-flicker.gif` | Animated logos made for later use (for example the webpage owner guide). They're not on the site yet. |
| `assets/flame-mask.png`, `seven_grill_logo.png` | Needed only to rebuild the GIFs, but keep them as source files. |

---

## 8. Working rules (owner's standing requests)

- Work only on `website-update-dec-2026`. Make one commit per change and push. Keep `main` untouched. Don't merge or open a pull request unless asked.
- Keep every change easy to undo.
- Send **one sharp screenshot per change**.
- **Use the owner's images exactly**, with no editing, redrawing or restyling (or recreate them exactly when the owner allows it).
- **Ask clarifying questions** rather than guessing, and **save credits**.
- The owner works from the Claude mobile app.
- Skip the old repo `mylife3737/cuddly-octo-barnacle`.
- Never put the owner's email or other private details into requests to outside services.
- The business pays for everything. Recommend only paid options.
