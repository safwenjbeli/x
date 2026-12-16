@echo off
REM Windows version: creates your Android signing key (do this ONCE, keep the file + passwords safe forever).
REM Needs keytool (comes with Android Studio: add its jbr\bin folder to PATH, or run from there).
if exist release.keystore (echo release.keystore already exists. Keep using it. & exit /b 1)
keytool -genkeypair -v -keystore release.keystore -alias kalimat -keyalg RSA -keysize 2048 -validity 10000
certutil -encodehex -f release.keystore keystore-base64.tmp 0x40000001 >nul
type keystore-base64.tmp > keystore-base64.txt & del keystore-base64.tmp
echo.
echo Done. Back up release.keystore somewhere safe. Paste keystore-base64.txt into the GitHub secret KEYSTORE_BASE64, then delete it. KEY_ALIAS is: kalimat
