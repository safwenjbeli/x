#!/usr/bin/env bash
# Creates your Android signing key (do this ONCE and keep the file + passwords safe forever).
# Needs Java's "keytool" (comes with Android Studio or any Java JDK).
# Usage:  bash tools/make-keystore.sh
set -e
OUT="release.keystore"
if [ -f "$OUT" ]; then echo "$OUT already exists. Keep using it — never make a second one for the same app."; exit 1; fi
keytool -genkeypair -v -keystore "$OUT" -alias kalimat -keyalg RSA -keysize 2048 -validity 10000
base64 < "$OUT" | tr -d '\n' > keystore-base64.txt
echo
echo "Done."
echo " - $OUT                 → back it up somewhere safe (Google Drive, USB key). If you lose it, you can't update the app."
echo " - keystore-base64.txt  → paste its content into the GitHub secret KEYSTORE_BASE64, then delete this text file."
echo " - KEY_ALIAS is: kalimat"
