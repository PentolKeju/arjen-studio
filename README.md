# Arjen Studio

**A photo editor for groups, from live camera effects to the final export.** Give each person a different effect before taking the shot. Then swipe between photos, each with its own crop, colors and undo history.

[![Open the web editor](https://img.shields.io/badge/Live_demo-Open_editor-6844DB?style=for-the-badge&logo=vercel&logoColor=white)](https://arjen-studio.vercel.app/)
[![Download the Android APK](https://img.shields.io/badge/Download_APK-Android_10%2B-107258?style=for-the-badge&logo=android&logoColor=white)](https://github.com/PentolKeju/arjen-studio/releases/latest/download/Arjen-Studio.apk)
[![Browse GitHub releases](https://img.shields.io/badge/GitHub-Releases-292537?style=for-the-badge&logo=github&logoColor=white)](https://github.com/PentolKeju/arjen-studio/releases)

[What's new in v1.4.1](./CHANGELOG.md) · [Filter gallery](#filter-gallery) · [What to look for](#what-to-look-for) · [Android updates](#android-updates)

![Arjen Studio photo editor and examples of its effects](assets/arjen-studio.jpg)

## Try it with two photos

**[Open the editor in your browser →](https://arjen-studio.vercel.app/)** · [Compare the web and Android versions](#where-to-start)

Start in **English** or **Bahasa Indonesia**. The camera, manual tools and export work without an account. Sign in only when you want to use the AI assistant.

1. Open the [web editor](https://arjen-studio.vercel.app/). Pick **Butterfly** under **Face effects** before loading a photo.
2. Choose two portraits. Adjust the first image, then tap the second thumbnail and try a different color preset.
3. Swipe back at 100% zoom or use the left arrow key. Undo an edit on the first photo and check that the second one stays the same.
4. Export each photo you want to keep as **JPEG, PNG or WebP**. The gallery lasts for the current session, so save your work before reloading or closing the editor.

## Where to start

| I want to… | Start here | What to check |
| --- | --- | --- |
| Try a filter without an account | [Web editor](https://arjen-studio.vercel.app/) | Choose a preset before importing an image. |
| Pan a close-up | Open a photo and zoom in | Dragging moves the image. At 100% zoom, a swipe can change photos. |
| Save to my Android gallery | [Latest release](https://github.com/PentolKeju/arjen-studio/releases/latest) | Check the APK version and digest in the [changelog](CHANGELOG.md). |

## Filter gallery

| Pagi Sakura | Citrus Cat | Biru Laut |
| :---: | :---: | :---: |
| ![Portrait with a flower crown and drifting petals](assets/pagi-sakura.jpg) | ![Cat ears and whiskers positioned on three faces](assets/citrus-cat.jpg) | ![Coastal portrait with butterflies and bubbles](assets/biru-laut.jpg) |
| Blush tones and petals | One effect across three faces | Cool tones and bubbles |

The editor combines **192 color presets**, **156 face effects** and **18 atmosphere effects**. These examples use fixed face positions so the same recipe produces a repeatable preview. The camera detects face positions from live frames.

## What to look for

| Action | Expected result |
| --- | --- |
| Change the filter on one photo, then switch back | Each photo keeps its own edits and undo history. |
| Zoom in and drag across a photo | The image pans. Return to 100% zoom to switch photos with a swipe. |
| Compare the original and the edited image | The comparison lets you inspect the result before exporting. |
| Export a photo | Choose JPEG, PNG or WebP. Save the images you want to keep before closing the tab. |

## Android updates

For Android 10 or newer, use the [latest published APK](https://github.com/PentolKeju/arjen-studio/releases/latest). See the [changelog](CHANGELOG.md) for the version, size and SHA-256 checksum. The app and the bundled editor can have different version numbers.

## Validation

The [public release check](tools/check_release.py) verifies gallery paths, the latest version and the APK checksum against GitHub release metadata. To reproduce it from this repository with GitHub CLI and Python 3.10 or later, run the following command.

```sh
gh api repos/PentolKeju/arjen-studio/releases/latest | python3 tools/check_release.py
```

---

Built by [PentolKeju](https://github.com/PentolKeju). This public repository contains the portfolio, gallery and Android releases.
