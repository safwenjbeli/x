# اوس جنا — Arabic Crossword (100 levels + 40 for kids)

An Arabic crossword game for ages 5 and up: 100 easy levels plus 40 picture levels for kids, right-to-left grid, Arabic keyboard,
instant letter checking, hints, stars, sounds, read-aloud clues, large text, a daily puzzle with a streak counter,
saved progress, and offline play.
It's a single web page, so the same code runs as a website, as an installable
phone app (PWA), and inside native Android / iOS apps (Capacitor).

## Folder map

```
www/                    ← the app itself (this is what you ship)
  index.html            ← the game, with all levels built in
  manifest.webmanifest  ← makes it installable ("Add to Home screen")
  sw.js                 ← offline support
  daily.json            ← 365 daily puzzles (one per day, then repeats)
  privacy.html          ← privacy policy page (needed for the stores)
  icons/                ← app icons (192, 512, maskable, 1024 for stores)
levels/levels_ar.json   ← all levels: grid, answers, clues (readable JSON)
levels/levels_kids.json ← the 40 kids picture levels
tools/
  bank_ar.py            ← the word + clue bank, in 5 difficulty tiers
  generate_levels.py    ← lays out the crossword grids from the bank
  generate_daily.py     ← makes the 365 daily puzzles
  kids_bank.py          ← kids picture words: كلمة|صورة|تلميح
  generate_kids.py      ← makes the 40 kids levels
  xw.py                 ← shared grid layout code
  render_logo.py        ← draws the اوس جنا logo: all icons, Android launcher layers and splash screens
  app_template.html     ← the game's design and code (edit this, not www/index.html)
  build.py              ← combines template + levels into www/index.html
store/                  ← store screenshots, feature graphic and listing text (listing.md)
android/                ← the native Android app project
.github/workflows/      ← automatic Android build on GitHub
LAUNCH.md               ← the launch guide
package.json            ← shortcuts: npm run levels / build / serve / android / ios
capacitor.config.json   ← app id and name for the Android / iOS builds
```

## Everyday tasks

| I want to…                       | Do this |
|----------------------------------|---------|
| Try it on my computer            | `npm run serve` then open http://localhost:8080 |
| Fix a clue or answer             | Edit `levels/levels_ar.json`, then `npm run build` |
| Add new words                    | Add lines `كلمة\|التلميح` to a tier in `tools/bank_ar.py`, then `npm run levels` and `npm run build` |
| Make more levels (e.g. 150)      | `python3 tools/generate_levels.py 150` then `npm run build` (needs enough words: about 7 per level on average; must be a multiple of 5) |
| Add kids picture words           | Add lines to `tools/kids_bank.py`, then `npm run kids` and `npm run build` |
| Remake the daily puzzles         | `npm run daily` (after adding words), then upload `www` again |
| Change colours or text           | Edit `tools/app_template.html` (colours are at the top, in `:root`), then `npm run build` |

Notes:
- Regenerating rebuilds every grid, so players' half-finished grids for changed levels may no longer match. Stars are kept.
- In answers, أ إ آ are stored as ا and ى as ي, and players type them the same way. Keep that rule for new words (the bank does it for you).
- Requirements: Python 3 for the tools, Node.js 18+ for `serve` and the phone builds.

## Releasing

**See `LAUNCH.md`** — the step-by-step guide from this folder to Google Play
(GitHub, Netlify, signing key, automatic Android build, Play Console, closed test, going live).

Technical notes:
- `android/` is the native Android project (Capacitor 8, targets Android 16 / API 36, Java 21).
  After any change in `www/`, run `npx cap sync android` (the GitHub build does this for you).
- `.github/workflows/android-release.yml` builds the signed `.aab` and a test `.apk` on GitHub.
- `netlify.toml` publishes `www/` as a website (installable, works offline).
- Fonts are bundled in `www/fonts/` (Rubik, SIL Open Font License), so the app makes no outside requests.
- Requirements to build on your own computer: Node.js 22+, Python 3, and Android Studio (Java 21) for Android.

### Ideas for later versions
- Coins earned per level, spent on hints
- A Tunisian / Maghrebi word pack
- Ads or a one-time "remove ads" purchase (needs a Capacitor plugin such as AdMob)
