# Havana Club Salsa — redesign

A proposed rebuild of [havanaclubsalsa.com](https://havanaclubsalsa.com/): the same words and
photos, plus newer photos from the club's Instagram, in a new look that also works on a phone.
This is an unofficial proposal for the club to look at. The photos and the logo belong to Havana
Club and their original authors.

## Just want the files?

Everything here can be used on its own, without the new site:

- **Logo** — `brand/mambo-lady.png` (1285 × 1880, transparent background), a smaller
  `brand/mambo-lady-512.png`, and `brand/mambo-lady-poster-colours.png` with the colours exactly as
  the original poster was scanned. See "Logo" below for where it comes from.
- **Photos** — `public/photos/floor/` (148 dance-floor photos) and `public/photos/party/` (14
  group photos), 1200 px wide, WebP. The ones from the old site's slideshow have been cleaned up
  and enlarged; the versions as they were on the old site are in `photos-original/`.

Built with [Astro](https://astro.build). It compiles to plain static HTML/CSS with a few lines of
JavaScript, so it is fast, cheap to host and has nothing to maintain on a server.

## Run it

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # static site in ./dist
```

## Change the content

Everything the site says is in **`src/data/site.ts`** — the weekly schedule, prices, age limits,
dress codes, music mix, the New Year's Eve party, directions, phone and email. Edit that file and
every page of every design updates.

- **"Open tonight" strip** — worked out automatically from the weekly schedule and the current
  date in Boston. No more editing the date by hand. One-off closures are not known to it; put a
  line in `site.announcement` (empty by default) and it appears next to the status.
- **Night names** — every night is named "<style> <day>s" (`style` in the data: "Bachata & Salsa
  Fridays"). The live site calls Friday "Friday Night Bachata/Salsa"; change `title` to rename one.
- **Instagram** — `site.instagram` is linked from every footer and contact page.
  `src/components/InstagramEmbed.astro` shows the six latest posts on each home page. It is a plain
  lazy iframe of Instagram's own embed: nothing loads from Instagram until a visitor scrolls near it.
- **Logo** — `public/mambo-lady.webp` is cut from the Library of Congress scan of Conrado
  Massaguer's "Visit Cuba" poster (c. 1950), the artwork the old 130×149 logo came from. The
  poster's lettering was retouched out of the trousers, and the colours were pushed towards the
  old logo's (yellow trousers, crimson sash). `/logo` shows the colour versions side by side
  (`public/logo/`); delete that page and folder once a version is chosen. The scripts that made
  the cut-out and the colours are in `scripts/assets/` for reference (they expect the scan and
  an image-processing setup that is not part of this repository). The poster's copyright
  status has not been checked.
- **Map** — `src/components/MapEmbed.astro`, a lazy Google Maps iframe (no API key) under the
  directions in all three designs.
- **New Year's Eve** — set `nye.show` to `false` after the party to hide the section, the page link
  and the countdown.
- **Photos** — `public/photos/floor` (148) and `public/photos/party` (14), each with a `thumb/`
  folder. Floor photos 1–121 and the party photos come from the old site's slideshow
  (`scripts/import-photos.mjs` produced them at 720 px from a 256-colour GIF). They were then
  cleaned up and enlarged to 1200 px with an AI upscaler (Real-ESRGAN); the untouched versions are
  kept in `photos-original/`, which is not deployed. Photos 122–148 come from the club's own
  Instagram posts (2021–2026) and open every slideshow, in the order of `recentPicks` in
  `src/data/site.ts`.

## Three designs, one site

The project currently holds three designs of the same site so they can be compared side by side.
They share the content file, the photos and the "open tonight" logic; only the look and layout
differ. A small **Design** pill at the bottom right of every page (Classic / Poster / After dark)
switches between them and keeps you on the same page.

| Design | URL | Layout | Stylesheet | Pages |
| --- | --- | --- | --- | --- |
| **Classic** (default) | `/` | `src/layouts/Classic.astro` | `src/styles/classic.css` | `src/pages/*.astro` |
| **Poster** | `/poster` | `src/layouts/Base.astro` | `src/styles/global.css` | `src/pages/poster/` |
| **After dark** | `/after-dark` | `src/layouts/AfterDark.astro` | `src/styles/afterdark.css` | `src/pages/after-dark/` |

- **Classic.** The current site's structure and colours (red notice, maroon masthead with the
  mambo lady, slideshow next to "Learn & Dance", six night boxes, directions, a band for groups
  and parties) rebuilt so it is sharp and works on a phone. The header stays at the top of the
  window: it starts tall, with the tagline, and shrinks to a slim bar once the page is scrolled
  (links on a wide screen, a menu button on a phone).
- **Poster.** Cream paper, big italic lettering, sun rays, a shuffling stack of photo prints.
- **After dark.** Dark, photo-led: a wall of photo tiles that swap one at a time, a "tonight"
  card, and the week drawn as a 7pm–2am timetable.

Poster and After dark carry `<meta name="robots" content="noindex">` while they live under a
prefix.

### Classic: title font

The "Aa" button in the design pill (bottom right, Classic pages only) swaps the font of the titles
between eight options; the choice is remembered in that browser, and `?font=<id>` on any Classic
URL selects one (`abril`, `yeseva`, `limelight`, `alfa`, `lilita`, `righteous`, `shrikhand`,
`pacifico`). Abril Fatface is the default.

To keep one: in `src/styles/classic.css` move that font's values from the "title fonts on trial"
block at the end of the file into `:root` (`--display`, `--ds`, `--name-scale`) and delete the
block; in `src/layouts/Classic.astro` delete the `@fontsource` imports of the others, the
`<TitleFont />` inside the design pill and the three `font` lines in the script at the top of
`<head>`; delete `src/components/TitleFont.astro`.

### Picking one

1. If the winner is Classic: delete `src/pages/poster/`, `src/pages/after-dark/` and the other two
   designs' layout, stylesheet and components.
2. If the winner is Poster or After dark: move its pages from `src/pages/poster/` (or
   `after-dark/`) up into `src/pages/`, replacing Classic's, change the prefix constant
   (`const P = '/poster'` / `const C = '/after-dark'`, in the layout and in the pages that declare
   it) to `''`, and remove the `noindex` line from its layout. Then delete the other two.
3. Delete `src/components/VersionSwitch.astro` and the `<VersionSwitch … />` line in the layout.
4. Delete the review page `src/pages/logo.astro` with `public/logo/`.

Shared by all three: `src/data/site.ts`, `src/components/Tonight.astro`,
`src/components/MapEmbed.astro`, `public/photos/`.

## Pages

| URL | What |
| --- | --- |
| `/`, `/poster`, `/after-dark` | Home |
| `…/mondays` … `…/sundays` | One page per night (generated from `[night].astro`) |
| `…/nye` | New Year's Eve |
| `…/contact` | Contact (in After dark this page also holds the directions) |
| `/directions`, `/poster/directions` | Directions, same URL as the old site |
| `/poster/photos` | All 162 photos (Poster only) |
| `/logo` | Review page: logo colour versions (delete before launch) |

`vercel.json` redirects the old `.php` addresses (`/nye.php`, `/tuesdays.php`, …) to the new ones.

## Deploy to Vercel

Vercel detects Astro on its own — no settings needed.

```bash
npx vercel          # preview deployment
npx vercel --prod   # production
```

Or push the folder to a GitHub repository and import it at vercel.com/new.

While this is a proposal, `vercel.json` sends `X-Robots-Tag: noindex` on every page so the copy
does not show up in search results next to the real site. Delete that entry when the site goes
live on the club's own domain.

## Not carried over

The original site loads a Facebook Pixel and a StatCounter tracker. Neither is included here; add
them to the chosen design's layout if they are still wanted.
