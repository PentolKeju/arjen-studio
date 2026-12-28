# Arjen Studio

**A photo editor for groups, from live camera effects to the final export.** Give each person a different effect before taking the shot. Then swipe between photos, each with its own crop, colors and undo history.

[![Open the web editor](https://img.shields.io/badge/Live_demo-Open_editor-6844DB?style=for-the-badge&logo=vercel&logoColor=white)](https://arjen-studio.vercel.app/)
[![Download the Android APK](https://img.shields.io/badge/Download_APK-Android_10%2B-107258?style=for-the-badge&logo=android&logoColor=white)](https://github.com/PentolKeju/arjen-studio/releases/latest/download/Arjen-Studio.apk)
[![Browse GitHub releases](https://img.shields.io/badge/GitHub-Releases-292537?style=for-the-badge&logo=github&logoColor=white)](https://github.com/PentolKeju/arjen-studio/releases)

[What's new in v1.4.1](./CHANGELOG.md) · [Filter gallery](#filter-gallery) · [Engineering decisions](#engineering-decisions) · [Android updates](#android-updates)

![Arjen Studio photo editor and examples of its effects](assets/arjen-studio.jpg)

## Try it with two photos

Start in **English** or **Bahasa Indonesia**. The camera, manual tools and export work without an account. Sign in only when you want to use the AI assistant.

1. Open the [web editor](https://arjen-studio.vercel.app/). Pick **Butterfly** under **Face effects** before loading a photo.
2. Choose two portraits. Adjust the first image, then tap the second thumbnail and try a different color preset.
3. Swipe back at 100% zoom or use the left arrow key. Undo an edit on the first photo and check that the second one stays the same.
4. Export each photo you want to keep as **JPEG, PNG or WebP**. The gallery lasts for the current session, so save your work before reloading or closing the editor.

## Filter gallery

| Pagi Sakura | Citrus Cat | Biru Laut |
| :---: | :---: | :---: |
| ![Portrait with a flower crown and drifting petals](assets/pagi-sakura.jpg) | ![Cat ears and whiskers positioned on three faces](assets/citrus-cat.jpg) | ![Coastal portrait with butterflies and bubbles](assets/biru-laut.jpg) |
| Blush tones and petals | One effect across three faces | Cool tones and bubbles |

The editor combines **192 color presets**, **156 face effects** and **18 atmosphere effects**. These examples use fixed face positions so the same recipe produces a repeatable preview. The camera detects face positions from live frames.

## Engineering decisions

I built the web editor and Android app around a shared JavaScript and Canvas 2D renderer. Three interactions shaped the design.

| Interaction | Implementation |
| --- | --- |
| Keep an effect on the right person as the group moves | The camera matches new detections to recent face tracks. It smooths the landmarks and uses the eyes to calculate each overlay's position, scale and angle. Face detection runs on the device with WebAssembly and a CPU fallback. |
| Switch photos without losing edits | Each photo keeps its own crop, adjustments and undo history. At 100% zoom a horizontal swipe can change photos. When zoomed in, dragging pans the image. Brush and crop tools keep control of their gestures. |
| Export a large photo on a phone | The renderer processes pixel adjustments in strips to limit temporary memory use. The Android app saves the result to the device gallery through MediaStore. |

### AI and photo privacy

Ordinary edits run on the device, including color adjustments, retouching, the repair brush and background masking. A local command parser can also handle familiar assistant requests.

For a photo recommendation, the editor summarizes brightness, contrast, color, warmth and face count. The cloud suggestion request uses those measurements. Generative image editing asks for permission before sending a reduced copy of the photo and the instruction.

The Node.js API runs on Vercel and manages accounts and usage limits in private Blob storage. It can route requests to Groq, Gemini, OpenRouter or Cloudflare Workers AI. Eligible failures can trigger a fallback. Each attempt counts toward the same daily limit for its request type, even when the provider changes. Availability depends on the configured models and remaining quota.

## Android updates

The Android app includes a bundled editor in a Java WebView. When an update is available, the app checks the signed manifest, package digest and minimum app version before activating the editor on restart. This lets the same installation receive compatible editor and filter releases. Changes to Android permissions or native code require a new APK.

See the [changelog](./CHANGELOG.md) for the Android build number, download checksum and release history.

## Validation

Automated tests cover multi-face tracking, camera interruptions, filter output, export consistency and independent edit histories. API tests use simulated provider responses and storage to exercise sign-in, quota enforcement, fallback and rejection of altered releases.

---

Built by [PentolKeju](https://github.com/PentolKeju). This public repository contains the portfolio, gallery and Android releases. The application source and deployment configuration are maintained privately.
