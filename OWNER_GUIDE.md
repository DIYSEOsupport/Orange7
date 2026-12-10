# Website Owner's Guide

Your website is how Port Charlotte finds its spot. This guide walks you through running it: putting it online, keeping the menu and specials fresh, and getting your own web address. No code, no tech talk, just the steps.

> **About the examples.** This guide uses **Seven.com** as a stand-in for your web address. Wherever you see it, use the address you actually buy.

**What's inside:**

1. What you're getting
2. The accounts you'll own
3. Putting the site online with Netlify
4. Netlify plan: which one and what to watch
5. Making everyday updates (the manager login)
6. Fixing a mistake
7. Getting your own domain (web address)
8. Connecting your domain to the site
9. Business email on your domain
10. Google Business Profile
11. After your domain is live: final touches
12. What updates itself
13. Handover checklist
14. Getting help

> **Screens change.** Netlify, GitHub and the domain companies update their websites often. If a button has a slightly different name than this guide says, look for the closest match. The steps stay the same.

---

## 1. What you're getting

Your website is a small set of files plus a **manager login** at `/admin`, where you or your managers change hours, specials, the menu and photos with simple forms. Nothing needs to be installed.

| Page or file | What it is |
|---|---|
| **Home page** (`index.html`) | Menu, Happy Hour, weekly specials, Game Day Specials, the Specials / Game Days calendar, hours and directions. |
| **Schedule page** (`schedule.html`) | Every NFL, NBA and MLB game for today and the next 7 days, with times, TV channels and live scores. |
| **Manager login** (`/admin`) | Sign in with GitHub and edit everything with forms. See section 5. |
| **Content files** (`content/` folder) | The hours, specials, menu, events and photo list the forms save to. You never need to open these. |
| **Server Playbook** (`server_cheat_sheet.html`) | One-page staff sheet. Print it, laminate it, post it at the server station. |
| **PDFs** (`pdf/` folder) | `seven-grill-menu.pdf` (printable menu) and `server-playbook.pdf`. The links inside them are clickable. |
| **Logo files** (`assets/` folder) | Logo images, including the flickering-flame GIFs. Use these anywhere (Facebook, flyers, email). |
| **Photos** (`images/` folder) | Your food and promo photos, ready to be placed on the site. |

**Your logo files** (in `assets/`):

- `logo-mark-flicker.gif`: round medallion with the flame flickering (used in the website header and footer)
- `logo-lockup-flicker.gif`: medallion plus the SEVEN GRILL / SPORTS BAR lettering, see-through background
- `logo-full-flicker.gif`: your full original logo image with the red background, flame flickering
- `logo-mark.png`, `wordmark.webp`, `logo-full.jpg`: still versions

---

## 2. The accounts you'll own

Everything below should be **in the bar's name, with the bar's email**, so the business always owns and controls its website. Save every username and password in one safe place (a password manager, or a notebook kept at the office).

| Account | What it does | Cost |
|---|---|---|
| **GitHub** ([github.com](https://github.com)) | Stores your website files, keeps a history of every change, and is how you and your managers sign in at `/admin`. Each manager makes their own GitHub account. | Included |
| **Netlify** ([netlify.com](https://www.netlify.com)) | Puts your website on the internet, republishes it each time you save a change, and runs the sign-in for the manager login. | **Pro plan**, about $20 a month (see section 4) |
| **Domain registrar** | Where you buy your web address, like Seven.com. | About $10–$20 a year for a .com |
| **Email provider** (optional) | Email on your domain, like info@Seven.com. | A few dollars a month per mailbox (section 9) |
| **Google Business Profile** ([business.google.com](https://business.google.com)) | Your listing on Google Search and Maps. | Included with Google |

**Tip:** use the bar's main email, **SevenGrillPortCharlotte@gmail.com**, for all of these accounts, and turn on two-step verification wherever it's offered.

---

## 3. Putting the site online with Netlify

Your web person will do most of this with you on delivery day. It takes about 15 minutes.

### Step 1: Get the website files into your GitHub account

1. Go to [github.com](https://github.com) and click **Sign up**. Use the bar's email.
2. Send your GitHub username to your web person.
3. Your web person **transfers** the website to your account. You'll get an email from GitHub; open it and click **Accept**.
4. You'll now see a project in your GitHub account holding all the website files.

### Step 2: Create your Netlify account

1. Go to [netlify.com](https://www.netlify.com) and click **Sign up**.
2. Choose **Sign up with GitHub** and approve the request. This links the two accounts.
3. Pick the **Pro** plan (recommended for a business, see section 4).

### Step 3: Connect the website to Netlify

1. In Netlify, click **Add new project** (it may say **Add new site**), then **Import an existing project**.
2. Choose **GitHub**, and allow Netlify to see your website project.
3. Pick the Seven Grill website project from the list.
4. Fill in the settings:
   - **Branch to deploy:** `main`
   - **Build command:** leave it **empty**
   - **Publish directory:** leave it empty (or type a single period: `.`)
5. Click **Deploy**. In about a minute your site is live at an address like `random-name-123.netlify.app`.

### Step 4: Give it a nicer Netlify name

1. In your site's settings, find **Change project name** (or **Change site name**).
2. Type something like `sevengrill`. Your temporary address becomes **sevengrill.netlify.app** (if the name is available).

### Step 5: Turn on the manager login (one time, about 10 minutes)

This lets you and your managers sign in at `/admin` with a GitHub account. Your web person can do it with you.

**A. Create the sign-in key in GitHub**

1. Signed in to GitHub, tap your profile picture, then **Settings**, then **Developer settings** (at the bottom), then **OAuth Apps**, then **New OAuth App**.
2. Fill in:
   - **Application name:** `Seven Grill website editor`
   - **Homepage URL:** your site's address, for example `https://sevengrill.netlify.app`
   - **Authorization callback URL:** `https://api.netlify.com/auth/done` (type it exactly)
3. Tap **Register application**.
4. Copy the **Client ID**. Then tap **Generate a new client secret** and copy the secret. Keep both handy for the next part; the secret is shown only once.

**B. Give the key to Netlify**

1. In Netlify, open your site, then **Project configuration** (or **Site configuration**), then **Access & security**, then **OAuth**.
2. Under **Authentication providers**, tap **Install provider**, choose **GitHub**, paste the **Client ID** and **Secret**, and tap **Install**.

**C. Point the editor at your project**

Your web person changes one line in `admin/config.yml`, `repo: OWNER/REPO`, to your GitHub username and project name (for example `sevengrill/website`). This only needs doing once, after the transfer in Step 1.

**D. Add your managers**

1. Each manager makes an account at [github.com](https://github.com) and sends you their username.
2. In GitHub, open your website project, then **Settings**, then **Collaborators**, then **Add people**, and enter their username.
3. They get an email invite and tap **Accept**. They can now sign in at `/admin`.

To take someone's access away (for example when a manager leaves), go back to **Collaborators** and tap **Remove** next to their name. Every change keeps the name of who made it.

**E. Make sure draft previews are on**

In Netlify, open **Project configuration**, then **Build & deploy**, then **Deploy Previews**, and check it's set to build previews for pull requests (this is the default). That's what makes the private preview copy of each draft.

From now on, **every change you publish at `/admin` (or save in GitHub) goes live automatically**, usually within a minute.

---

## 4. Netlify plan: which one and what to watch

**Recommendation: the Pro plan (about $20 a month).** It's the plan for businesses: 5,000 credits a month (about 330 publishes), and extra credits can be added so the site never pauses. Managers don't need their own Netlify accounts: they sign in at `/admin` with GitHub.

Netlify plans give you a monthly allowance of **credits**. Visitors and updates both use credits. The numbers below are from [Netlify's pricing page](https://www.netlify.com/pricing/) and [how credits work](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/); check those pages for current figures.

| | Uses |
|---|---|
| Monthly allowance on Pro | **5,000 credits** |
| Each time you publish a change | **15 credits** |
| Each GB of visitor traffic | **20 credits** |
| Rolling back to an earlier version | No credits used |

**What that means for you:**

- A first visit to your site downloads a little under 1 MB, so visitors use very few credits. **Publishes** are what add up: 5,000 ÷ 15 = about **330 a month** on Pro.
- **Group your changes.** Make the week's edits, check the preview, then publish once. Each publish uses credits.
- The preview copies made for drafts (section 5) may use credits too; the **Usage** page shows it.
- If a plan runs out of credits, Netlify **pauses** the site (visitors see "Site not available"). On Pro, turn on extra credits (auto-recharge, if offered) so this can't happen.
- Check your usage now and then: Netlify, then **Team** (or **Billing**), then **Usage**.

---

## 5. Making everyday updates (the manager login)

Everything below is done with forms at your website's **`/admin`** page, on a phone or a computer. No code.

### How to edit, every time

1. Go to your website address with **/admin** on the end, for example **sevengrill.netlify.app/admin** (later, **Seven.com/admin**). Bookmark it.
2. Tap **Sign In with GitHub** and approve. (The first time, GitHub asks you to allow the editor; tap **Authorize**.)
3. Pick an area:
   - **Website content:** **Opening hours**, **Happy Hour**, **Weekly & Game Day Specials**, **Events**, **Menu** or **Photos**.
   - **Business info:** name, address, phone and Facebook link.
   - **Page wording:** every other word on the site, page by page.
4. Change what you need in the form.
5. Tap **Save**. This saves a **draft**. The live site doesn't change yet.
6. Wait a minute or two, then open the draft's **preview** (the editor shows a preview link once it's ready). This is a private copy of the whole site with your change in it.
7. If it looks right, tap **Publish**. The live site updates in about a minute. If it doesn't look right, keep editing and save again, or delete the draft.

> **The safety net.** Nothing reaches the live site until you press **Publish**, and you see it in the preview first. The forms check what you type (a phone number must look like 941-979-8657, a ZIP code must be 5 digits, and so on). Every published change is kept in the history and can be undone in seconds (section 6).

### Opening hours

Open **Opening hours**. Each day has **Opens** and **Closes** times to pick from a list, and a **Closed all day** switch (for holidays or a day off). Late closing times say "(next day)".

The site's "Open now / Closed" sign, the hours table, the calendar and the Server Playbook all update from this. Also update your hours on Google (section 10) and Facebook so they match.

### Happy Hour

Open **Happy Hour**:

- **Days:** the words shown on the site, like `Mon – Sun`.
- **Starts** and **Ends:** pick the times. The "Happy Hour live now" banner follows them.
- **Deals:** each has an **Amount** (`$1`) and the **Deal** (`off drafts`). Tap **Add** for a new one; use the item's menu (⋮ or trash icon) to remove one.

### Weekly specials

Open **Weekly & Game Day Specials**, then **Weekly specials**. Each special has:

- **Day**, **Name** (`Nacho Tuesday`), **Price line** (`$9.99 nachos`) and **Description**.
- **Short calendar title** (`$9.99 Nachos`) and **Calendar note** (`All day, dine-in only`) for the calendar and the top banner.
- **Photo** (optional, see Photos below).

To start a special on a new day, tap **Add**. To stop one, remove it.

### Game Day Specials

In the same section, scroll to **Game Day Specials**: the title, the drink and food lists (name, price as you want it shown, like `90¢` or `$14`, and an optional description), the days it shows on the calendar, and the short calendar line.

### One-time events (like Bike Night)

Open **Events** and tap **Add**. Fill in the title, pick the **Date**, then the time, the date line for the card (`Monday, December 7 · 5–8 PM`), the details and an optional flyer photo. The event appears in Specials up to 60 days ahead and on the calendar, and hides itself after the date.

### Menu prices and items

Open **Menu**.

- **Menu sections** lists each section (Starters, Burgers, and so on). Tap one to see its items.
- Each item has a **Name**, **Price** (numbers only, no `$`; leave empty for items without a price), **Description**, an optional **Extras** line (`+$2 chili & queso`) and a **Fan favorite** switch, which shows the logo mark next to it.
- **Add** an item with the **Add** button at the bottom of the list. **Remove** or **reorder** with the item's menu or by dragging.
- **Wings**, **Nachos**, **Sides** and **Bar** (cocktails and beer) have their own settings further down the form: sizes and prices, flavors, proteins, chips, side choices and prices, cocktails and beer lists.

> **After menu changes, update the PDF menu too.** See "Updating the PDFs" below.

### Photos

Every photo spot on the site shows a grey box with a label until a photo is added. To add one:

1. Open the section the photo belongs to (a weekly special, Game Day, Happy Hour, an event, or **Photos** for the big top photo, the photo row and the wing styles photo).
2. In the **Photo** field, tap to choose a file. You can upload a new photo from your phone or computer, or pick one already in your photo library (the `images` folder).
3. **Save.** The grey box is replaced by the photo.

To go back to the grey box, clear the photo field and save. Photos from a phone can be large; the site works best with photos under about 1 MB.

### Business info (name, address, phone)

Open **Business info**, then **Name, address & phone**. Change it **once** here and it updates everywhere: all pages, the tap-to-call buttons, the **Get Directions** links (they search Google Maps for the new address), the footer and the Server Playbook.

- **Phone** must be written like `941-979-8657`.
- **Unit / suite** can be left empty if the new place doesn't have one.
- **Business name** changes the name in page titles and text. The logo images stay as they are; ask your web person for new logo files.
- After a move, also update Google (section 10), Facebook and the PDFs.

### Any other wording

Open **Page wording** and pick a page: **Header, footer & shared messages** (used on every page), **Home page**, **Schedule page** or **Server Playbook**.

- Each page is split into sections in the order they appear (for example **Top of page**, **Menu section**, **Visit Us**). Tap a section to see its text.
- Every piece shows the **Original wording** (grey, can't be changed) above the **Wording** box you edit.
- **To go back to the original, empty the Wording box** and save. The site then shows the original wording again.
- Some sentences are split into pieces around bold words or links (for example "Turn on", **Game Days**, "to see every game"). Edit each piece; they're shown in order.
- **Messages the page shows at certain times** are things like "Open now · until {time}" or "No {league} games this day." The words in **{curly brackets}** are filled in by the site. Keep them.
- **Hidden labels** are read aloud to blind visitors and describe images to Google. Keep them short and accurate.
- The phone number and address inside sentences update from **Business info**, so you don't need to change them here.

What isn't in the forms: the logo images, colors and layout, and the names of weekdays and months. Ask your web person for those.

### Updating the PDFs

The Server Playbook web page updates itself (specials strip, Happy Hour and hours). The **PDF** files don't. After menu or specials changes:

1. Open your website, go to the **Menu**, and tap **View paper menu**.
2. Tap **Print**, choose **Save as PDF**, and name it `seven-grill-menu.pdf`.
3. At `/admin` you can't upload PDFs, so in GitHub open the `pdf` folder, tap **Add file**, then **Upload files**, upload it, and **Commit changes**. It replaces the old one.

The links inside the PDF still work when you save it this way. For the Server Playbook, open `server_cheat_sheet.html` on your website and do the same, naming the file `server-playbook.pdf`. (Your web person can also rebuild both automatically with `node tools/make_pdfs.js`.)

---

## 6. Fixing a mistake

Nothing you do here is permanent. Ways to undo, from smallest to biggest:

**Before you publish:** in the editor, use **Revert changes** (in the ⋮ menu at the top of the form) to throw away unsaved edits, or delete the draft. The live site never saw it.

**One piece of wording:** empty its **Wording** box and publish. The original wording comes back.


**Quickest: roll back in Netlify (about 30 seconds)**

1. In Netlify, open your site and go to **Deploys**.
2. Tap the last version that looked right (the list shows dates and your commit notes).
3. Tap **Publish deploy**. Your site goes back to that version right away.
4. Then make the fix at `/admin` and publish it, or ask your web person.

Note: rolling back changes what visitors see, but the forms at `/admin` still show your latest publish. The next publish sends everything as it is in the forms, so fix the mistake there too.

**In GitHub:** every file has a **History** button showing each change and who made it. Your web person can restore any earlier version.

---

## 7. Getting your own domain (web address)

### Pick a name

- Short, easy to say, easy to spell: for example **Seven.com**.
- Get a **.com** if you can. It's what customers type by habit.
- Avoid hyphens and odd spellings.

### Where to buy

**Recommended: buy it in Netlify**, so the domain, hosting and the padlock (HTTPS) are managed in one place and renew together. Other registrars work too; a .com is usually about $10–$20 a year.

- **Netlify** itself. **Easiest**, because it connects automatically with no settings to type. Buy it under **Domains** in Netlify.
- **Cloudflare** ([cloudflare.com](https://www.cloudflare.com/products/registrar/)): sells domains at cost.
- **Porkbun** ([porkbun.com](https://porkbun.com)) or **Namecheap** ([namecheap.com](https://www.namecheap.com)): low prices, simple.
- **Squarespace Domains** ([domains.squarespace.com](https://domains.squarespace.com)): the former Google Domains.

### When you buy

- Register it **in the bar's name, with your email**. This proves you own it.
- Turn on **auto-renew**. If a domain expires, someone else can buy it.
- Turn on **privacy protection** (usually included) so your home address isn't public.
- Skip the extras the checkout offers (website builders, hosting, "SEO" packages). You don't need them.

---

## 8. Connecting your domain to the site

**If you bought the domain from Netlify,** it's connected automatically. Skip to "Make it secure" below.

**If you bought it somewhere else:**

1. In Netlify, open your site, then **Domain management**, then **Add a domain**. Type your domain (for example `Seven.com`) and confirm.
2. Netlify asks how to connect it. Pick **one** option.

**Option A (recommended): let Netlify handle it ("Netlify DNS")**

1. Choose **Set up Netlify DNS**. Netlify shows you **four "name servers"**: addresses that look like `dns1.p01.nsone.net`.
2. Sign in where you bought the domain, find **Nameservers** (sometimes under **DNS** or **Manage domain**), choose **Custom nameservers**, and paste in Netlify's four.
3. Save. It can take a few hours, occasionally up to 48, to take effect.

**Option B: keep the settings where you bought it**

At your domain company, find **DNS records** and add these two (Netlify's screen shows the exact values for your site; use those if they differ):

| Type | Name / Host | Value / Points to |
|---|---|---|
| A | `@` | `75.2.60.5` |
| CNAME | `www` | `sevengrill.netlify.app` (your Netlify address) |

- If there's already an **A** or **AAAA** record for `@` or `www`, delete it.
- Netlify recommends making the **www** version your main address when you use Option B.

See [Netlify: configure external DNS](https://docs.netlify.com/manage/domains/configure-domains/configure-external-dns/) for details.

**Make it secure (the padlock)**

Netlify adds a security certificate (HTTPS) automatically once your domain is connected. In **Domain management**, under **HTTPS**, wait for it to say the certificate is active. This can take up to a day. If it's still not active after that, click **Verify DNS configuration**.

---

## 9. Business email on your domain

Customers trust **info@Seven.com** more than a Gmail address. **Recommended: Google Workspace**, since the bar already uses Gmail.

| Option | What you get | Cost |
|---|---|---|
| **Google Workspace** ([workspace.google.com](https://workspace.google.com)) | Real mailboxes that work just like Gmail, plus Calendar and Drive. | A few dollars a month per person |
| **Microsoft 365** ([microsoft.com](https://www.microsoft.com/microsoft-365/business)) | Outlook mailboxes plus Word and Excel. | A few dollars a month per person |

**Setting it up (any provider):**

1. Sign up and enter your domain.
2. The provider gives you a few records to add (usually **MX** records plus one **TXT** record).
3. Add them **wherever your domain's settings live**:
   - Option A in section 8: in **Netlify**, under **Domains**, your domain, then **DNS settings**, then **Add new record**.
   - Option B: at the company where you bought the domain.
4. Wait for the provider to confirm. That usually takes minutes to a few hours.

> **Important:** if you switch to Netlify DNS (Option A) after setting up email, re-add the email records in Netlify, or email will stop arriving.

---

## 10. Google Business Profile

This is what people see when they search "Seven Grill" or "sports bar near me" on Google and Maps. It matters more than almost anything else for a local bar.

1. Go to [business.google.com](https://business.google.com) and sign in with the bar's Google account.
2. Search for **Seven Grill Sports Bar**. If it already exists, **claim** it; otherwise **add** it.
3. **Verify** it. Google may ask for a video of the bar, a phone call, or a postcard.
4. Fill in **everything**:
   - **Website:** your new domain (or the Netlify address until you have one)
   - **Hours:** exactly the same as on the website
   - **Phone:** 941-979-8657
   - **Menu:** link to your website menu, for example `Seven.com/#menu`
   - **Categories:** "Sports bar" first, then "Bar & grill"
   - **Photos:** food, drinks, the bar, the TVs, the outside sign
5. **Post your specials** (Nacho Tuesday, Game Day Specials, events) as Google **Posts** each week.
6. **Reply to reviews**, good and bad, kindly and quickly.
7. Get your **review link**: on your profile, choose **Ask for reviews** to get a short link. Put it on the Google review cards your servers hand out (the Playbook says to ask at every check drop). A QR code of this link on each table works great.

Also add your website address to your **Facebook page**.

---

## 11. After your domain is live: final touches

A few links still point to the old test address (**diyseosupport.github.io/7**). Your web person will update them, or you can:

1. In GitHub, open each of these files: `index.html`, `schedule.html`, `server_cheat_sheet.html`.
2. Search for `diyseosupport.github.io/7` and replace each one with your domain, for example `Seven.com`.
3. Re-save both PDFs (section 5, "Updating the PDFs") so their links use the new address.
4. Ask your web person to turn off the old test site.

---

## 12. What updates itself

You never need to touch these:

- **Game schedule, TV channels and live scores** on the Schedule page, the red banner at the top, and the calendar's **Game Days** view. They come from ESPN's public sports data. If ESPN ever changes it, the site shows "couldn't load" with your phone number instead of breaking; tell your web person.
- **"Open now / Closed"** and **today's special** in the banner, from your hours and specials.
- **Bike Night and other one-time events** disappear from the Specials section after their date.
- **The Server Playbook web page** follows the Happy Hour, specials and hours you set at `/admin`.

---

## 13. Handover checklist

- [ ] GitHub account created and website transferred to it
- [ ] Netlify account created (Pro plan), site connected, name set (sevengrill.netlify.app), **Deploy Previews** turned on (the default)
- [ ] Manager login turned on (section 3, Step 5) and tested: sign in at `/admin`, change something small, save, open the preview, publish, check the site
- [ ] Each manager added as a GitHub collaborator and able to sign in
- [ ] Site checked on a phone and a computer
- [ ] Domain bought in the bar's name, auto-renew on
- [ ] Domain connected and the padlock (HTTPS) is active
- [ ] Business email working (if wanted)
- [ ] Google Business Profile verified, with website, hours and menu link
- [ ] Facebook page links to the website
- [ ] Old test links replaced and PDFs re-saved
- [ ] Usernames and passwords saved somewhere safe
- [ ] Server Playbook printed and posted

---

## 14. Getting help

**Your web support:** DIYSEO · Phone: [941-500-3707](tel:+19415003707) · Email: [DIYSEO.support@gmail.com](mailto:DIYSEO.support@gmail.com)

When you ask for help, it's quickest to send:

- what you were trying to change,
- a screenshot of what you see,
- the time you made the change (so it's easy to find in Netlify's **Deploys** list).
