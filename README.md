![Arjen Studio — a photo editor for web and Android](assets/arjen-studio.jpg)

# Arjen Studio

`JavaScript`  `Canvas 2D`  `WebAssembly`  `Android · Java`  `Node.js`  `Vercel Blob`

Arjen Studio lets people preview face effects together before taking a photo, then refine the shot with color, lighting, and background layers. The editor runs on the web and inside an Android app. It supports English and Indonesian.

**Project scope** · Camera and photo editor, on-device face tracking, AI-assisted editing, and a dashboard for publishing signed filter updates.

<!-- Replace the URLs with verified public links, then remove the comment markers.
[Open the web editor](https://YOUR-PROJECT.vercel.app) · [Download the Android APK](https://github.com/YOUR-USERNAME/arjen-studio/releases/latest)
-->

[Filter gallery](#filter-gallery) · [Engineering decisions](#engineering-decisions) · [Release workflow](#release-workflow) · [Validation](#validation)

## Filter gallery

| Pagi Sakura | Citrus Cat | Biru Laut |
| :---: | :---: | :---: |
| ![A flower crown and drifting petals over a portrait](assets/pagi-sakura.jpg) | ![Three people with individually positioned cat ears and whiskers](assets/citrus-cat.jpg) | ![A coastal portrait with butterflies and bubbles](assets/biru-laut.jpg) |
| Blush tones, flowers and petals | Warm light and cat ears on three faces | Ocean tones, butterflies and bubbles |

These examples use the editor’s rendering code and built-in sample photos with predefined face positions. They show the resulting styles. Live camera tracking uses landmarks detected from incoming frames.

## Editing a group portrait

1. **Frame the shot.** Open the camera and choose a face effect. Preview it across the group or customize a single face.
2. **Build a look.** Combine a color preset, a face effect, and an atmosphere layer. The built-in catalog includes **192 color presets, 156 face effects, and 18 atmosphere effects**.
3. **Refine the image.** Crop the frame, adjust exposure, remove a distraction with the repair brush, or replace the background using a subject mask.
4. **Reuse the result.** Save the look on the device and apply it to another picture.

## Engineering decisions

### Keeping effects aligned

A group can change position between frames. The camera matches detected faces to recent tracks, smooths landmark movement, and keeps effect selections attached to tracks. Eye position, distance, and angle determine where each overlay is drawn. Manual placement is available when detection misses a face.

### Limiting API use

In automatic mode, a local command parser handles familiar edits first. For example, a request to apply a known filter can be resolved directly against the catalog. The assistant can reuse cached plans and enforce a request budget before contacting a provider.

Cloud tools are optional. Text planning can use Groq, Gemini, OpenRouter, or Cloudflare Workers AI with configured credentials. Cloud image edits can transmit image data and instructions to the selected provider. Availability depends on the provider, credentials, and quota.

### Sharing the editor across platforms

The Android app uses a Java WebView shell with a bundled editor. The web and mobile versions share the same filter format. A filter recipe stores nine color settings, a face effect, an atmosphere layer, and intensity values. That lets the dashboard publish a new combination without rebuilding the APK.

## Release workflow

```mermaid
flowchart TD
    A["Admin previews and saves a draft"] --> B["Browser signs the release"]
    B --> C["API checks signature, version and filter data"]
    C --> D["Private Vercel Blob storage"]
    D --> E["Web editor loads the catalog"]
    D --> F["Android downloads a signed manifest and editor package"]
    F --> G["App verifies signature and package digest"]
    G --> H["Editor activates on restart"]
```

The dashboard supports **64 custom filter slots** and keeps the six most recent releases alongside the baseline. Restoring a previous collection publishes it under a higher version number, so Android can continue rejecting outdated packages.

Signing happens in the owner’s browser. The release service verifies the signature with a public key. Native Android changes, including new permissions, still require a new APK.

## Validation

| Area | Checks completed locally |
| --- | --- |
| Editor and dashboard | Three-person preview, draft persistence after reload, custom filter selection in the editor |
| Release API | Rejection of unsigned, altered, and duplicate submissions, plus release history checks |
| Android update reader | Verification of a signed test package, rejection of corrupted content, and minimum app version checks |
| Build | Clean dependency installation, project build, and automated tests from the packaged source |

The release tests used in-memory storage and the Android package reader. Production deployment and end-to-end testing on a physical phone remain separate verification steps.

## Repository scope

This repository presents the product, its design decisions, and sample output. The application source and deployment configuration are maintained in a separate private repository.
