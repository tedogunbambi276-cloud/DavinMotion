# Modifications

DavinMotion is a fork of [AbsentMotion](https://github.com/Comett1225/AbsentMotion) (Apache License 2.0),
taken from upstream commit `e16fe42` (version 5.6.1, December 2026). As section 4(b) of the licence asks,
this file states what was changed. Every file in this repository may have been changed as described here.

- **Name:** the app's name "AbsentMotion" was replaced with "DavinMotion" in user-visible text in every language
  (strings, help pages, What's New, community guidelines), in window titles, installer, executable and file names,
  and in build settings. Android application ID `app.davinmotion`, iOS bundle ID `app.davinmotion.ios`.
  Kotlin package names (`app.absentmotion.*`) were left as they are.
- **Icon:** a new DavinMotion icon (play triangle with speed lines, `tools/icon/make_icon.py`) replaces the
  AbsentMotion mark on every platform and in the app.
- **Links:** the project home page, updates, issue reports and community point to this fork (`HOME_PAGE` in
  `shared/kotlin/app/absentmotion/ui/home/AboutScreen.kt`). The AbsentMotion website, Discord and feedback forms
  are no longer linked. The AI models are still downloaded from AbsentMotion's public releases (`UPSTREAM_PAGE`).
- **Build:** the FFamp submodule uses its full GitHub address; the Android build signs the APK so it installs;
  the website deployment workflow was removed.
- **Credits:** LICENSE, NOTICE (with the AbsentMotion credit), THIRD_PARTY_NOTICES.md and CHANGELOG.md
  (AbsentMotion's own history) are kept unchanged apart from the DavinMotion lines added to NOTICE.

DavinMotion is not made, endorsed or supported by the AbsentMotion authors.
