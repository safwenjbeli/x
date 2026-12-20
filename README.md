# Aws Jana (اوس جنا) — Crosswords in Portuguese, Arabic, French and English

A crossword game for ages 5 and up in **Portuguese (main), Arabic, French and English**.
Package name: `com.awsjana.crossword` · App name: **Aws Jana**.

What's in it:
- **World 1 + World 2**: 160 levels each in Portuguese, French and English, 200 in Arabic (World 2 has bigger grids), plus 80 picture levels for kids per language and a "find the letter" mini-game
- A daily puzzle (365 per language) with a streak counter
- Coins (1 per solved word, more per level and daily puzzle) that pay for hints, 14 trophies
- A first-launch tutorial, a 7-day daily gift, a lucky wheel (one free spin a day)
- Share a result as an image (Android share sheet in the app, Web Share or copy on the web) and invite friends
- Light / dark / automatic mode and 5 color themes, sounds and vibration, animations, read-aloud clues, large text
- Saved progress per language, offline play
- On the phone (Capacitor): bottom tab bar, compact header, Android back button goes back one screen, screen stays on during a puzzle

It's a single web page (`www/index.html`), so the same code runs as a website, a PWA, and inside the Android app (Capacitor 8).

## Live links

- Play in the browser: https://safwenjbeli.github.io/x/
- Privacy policy (paste this into Google Play Console): https://safwenjbeli.github.io/x/privacy.html
- Automatic Android build: **Actions** tab → **Build Android app** → **Run workflow**. After about 2 minutes, download from the run page under **Artifacts**:
  `aws-jana-test-apk` (install on a phone) and `aws-jana-release-aab` (for Google Play; it is signed only once the 4 `KEYSTORE_*` secrets are added in Settings → Secrets and variables → Actions, see LAUNCH.md).
- Update the website after changing the game: `python3 tools/build.py`, then copy `www/` to the `gh-pages` branch and push it.

## Start on your laptop (new developer)

You need: **Git**, **Node.js 22+**, **Python 3**, **Android Studio** (it brings Java 21 and the Android SDK).

```bash
git clone <this repository's URL>
cd aws-jana
npm ci                 # installs Capacitor (node_modules is not in Git)
npx cap sync android   # copies www/ into the Android project
```

Then in Android Studio: **Open** → choose the `android` folder → **Trust Project** → wait for Gradle sync
(if it asks, choose **Use JVM 21**; do **not** accept the Android Gradle Plugin upgrade).
Plug in a phone with USB debugging on, pick it in the device menu, press **Run ▶**.

After every change to the game: `python3 tools/build.py` then `npx cap sync android`, then Run again.

**Signing key**: the upload key (`*.jks`) is **not** in Git, on purpose. For Google Play releases either
get the key file and its passwords from the owner privately (never through Git, email or chat in plain text), or create a new
upload key in Android Studio (**Build → Generate Signed App Bundle → Create new**) if the app has not been uploaded to Play yet.
Bump `versionCode` in `android/app/build.gradle` before every new Play upload.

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

## Languages
The game is in Portuguese (Brazil, the main language: 160 levels), Arabic (200), French (160) and English (160), each with 40 kids picture levels and 365 daily puzzles.
New players start in Portuguese; players who already had Arabic progress stay in Arabic. Players switch language on the home screen; each language keeps its own progress.
- Texts: `tools/strings.js` (one block per language)
- Words: `tools/bank_pt.py`, `tools/bank_ar.py`, `tools/bank_fr.py`, `tools/bank_en.py`; kids pictures: `tools/kids_pt.py` (pt), `tools/kids_bank.py` (ar), `tools/kids_i18n.py` (fr/en)
- Regenerate one language: `python3 tools/generate_levels.py 80 fr`, `python3 tools/generate_kids.py 40 fr`, `python3 tools/generate_daily.py 365 fr`, then `npm run build`
  (regenerating Arabic levels changes the puzzles players already started; avoid it unless needed)

## Everyday tasks

| I want to…                       | Do this |
|----------------------------------|---------|
| Try it on my computer            | `npm run serve` then open http://localhost:8080 |
| Fix a clue or answer             | Edit `levels/levels_ar.json`, then `npm run build` |
| Add new words                    | Add lines `كلمة\|التلميح` to a tier in `tools/bank_ar.py`, then `npm run levels` and `npm run build` |
| Make more levels                 | Add words to the bank, then `python3 tools/generate_world2.py 80 pt` (adds World 2 after World 1; World 1 never changes) and `npm run build` |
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
