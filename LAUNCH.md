# Launch guide — اوس جنا, from this folder to Google Play

Everything technical is done: the game, the Android project (icon, splash screen, Arabic name,
portrait mode, Android 16 / API 36 target), an automatic build on GitHub, the website config,
the store images and texts. What's left are the steps only you can do: your accounts, your
signing key, and your testers. Follow them in order.

**Time needed:** about 1–2 hours of your work, then 14 days of testing (a Google rule), then a few days of review.

---

## Step 1 — Contact email ✅ done
The privacy policy lists safwenjbeli74@gmail.com as the contact. Use the same email in Play Console.

## Step 2 — Put the project on GitHub (10 minutes)
1. Create a free account at github.com if you don't have one.
2. New repository → name it `aws-jana` → **Private** → Create.
3. Easiest upload: install **GitHub Desktop**, choose *Add existing repository* → this folder → *Publish*.
   (Uploading through the website can skip the hidden `.github` folder, which holds the automatic build.)

## Step 3 — Put the game online with Netlify (5 minutes)
1. app.netlify.com → *Add new site* → *Import an existing project* → GitHub → pick `aws-jana`.
2. Netlify reads `netlify.toml` by itself. Press *Deploy*.
3. You get a link like `https://aws-jana.netlify.app`. Your privacy policy link is that link + `/privacy.html`.
   You can rename the site in *Site configuration → Change site name*.

## Step 4 — Create your signing key (10 minutes, once in your life for this app)
The key proves future updates come from you. **If you lose it, you can never update the app.**
1. In this folder run `bash tools/make-keystore.sh` (Mac/Linux) or `tools\make-keystore.bat` (Windows).
   Choose a strong password and use the same one when asked twice. Write it down.
2. Back up `release.keystore` and the password somewhere safe (two places).
3. On GitHub: your repo → *Settings* → *Secrets and variables* → *Actions* → *New repository secret*. Add four:

| Name | Value |
|---|---|
| `KEYSTORE_BASE64` | the whole content of `keystore-base64.txt` |
| `KEYSTORE_PASSWORD` | your password |
| `KEY_ALIAS` | `kalimat` |
| `KEY_PASSWORD` | your password (same one) |

4. Delete `keystore-base64.txt`. Never upload `release.keystore` to GitHub (the `.gitignore` already blocks it).

## Step 5 — Build the app (10 minutes, automatic)
1. GitHub repo → *Actions* tab → **Build Android app** → *Run workflow*.
2. Wait about 5–10 minutes for the green check. Open the run, scroll to *Artifacts*:
   - **kalimat-test-apk** → unzip, send the `.apk` to your Android phone, open it and install (allow "unknown sources"). Play with it!
   - **kalimat-release-aab** → the `.aab` file for Google Play.

## Step 6 — Google Play Console (45 minutes)
1. play.google.com/console → create a developer account (one-time **$25**, identity verification can take a few days).
2. *Create app*: name **Aws Jana - Palavras Cruzadas** (Portuguese is the main store language), default language **Arabic**, **Game**, **Free**.
3. *Dashboard → Set up your app*: fill every task using `store/listing.md`:
   privacy policy link (Step 3), app access (*all functionality available without special access*),
   ads (**No**), content rating, target audience (include children's ages, so the Families policy applies:
   the game already follows it), data safety (**no data collected or shared**).
4. *Store listing*: paste the texts from `store/listing.md`; upload `www/icons/icon-512.png`,
   `store/feature-graphic-1024x500.png` and `store/screenshot-1…6.png`.

## Step 7 — Closed test: 12 testers for 14 days (Google's rule for new personal accounts)
1. *Testing → Closed testing → Create track* → *Create new release* → upload the `.aab` from Step 5.
   Accept **Play App Signing** when asked (Google keeps the final key; yours becomes the upload key).
2. *Testers*: add at least **12** Gmail addresses (family, friends, colleagues). 15–20 is safer in case some drop out.
3. Send them the opt-in link, with the ready-made invitation in `store/tester-invite.md` (Arabic, French, English). They must accept, install the app, and **stay opted in for 14 days in a row**.
4. Don't upload new versions during these 14 days unless something is broken.

## Step 8 — Go live
After 14 days: *Dashboard → Apply for production* → answer the questions honestly and in detail
(who tested, what feedback you got, what you changed). After approval: *Production → Create release*
→ pick the same `.aab` → *Start rollout*. Review usually takes a few days.

---

## Updating the app later
1. Change the game (see README), run `npm run build`.
2. In `android/app/build.gradle`, add 1 to `versionCode` (1 → 2 → 3…) and update `versionName` (e.g. `1.1.0`). Play refuses a file with the same `versionCode` twice.
3. Commit and push, run the workflow again (or push a tag like `v1.1.0`), upload the new `.aab` in Play Console.

## App ID ✅ set
The app ID is `com.awsjana.crossword` (in `capacitor.config.json` and the Android project). It becomes permanent with your first upload, so don't change it after that.

## iPhone (later, optional)
Needs a Mac with Xcode and an Apple Developer account ($99/year): `npm install`, `npx cap add ios`,
`npx cap open ios`, set the 1024 px icon (`www/icons/icon-1024.png`) and your team, then *Product → Archive*.
