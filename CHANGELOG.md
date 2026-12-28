# Arjen Studio changelog

[Project overview](./README.md) · [Web editor](https://arjen-studio.vercel.app/) · [Android releases](https://github.com/PentolKeju/arjen-studio/releases)

## v1.4.1 · 28 December 2026

### Explore the tools before choosing a photo

- The editor now opens with the toolbars visible and a **Choose photo** prompt in the center. There is no sample portrait to replace.
- Illustrated previews let you browse effects and color presets before importing a photo. Your initial selections carry over to the first photo.
- Tools that need image pixels, such as cropping and erasing, wait until a photo is loaded. The camera is available immediately.
- The Android download includes this layout on first launch, even before the app checks for an editor update.

### Android download

[Download Arjen-Studio.apk for v1.4.1](https://github.com/PentolKeju/arjen-studio/releases/download/v1.4.1/Arjen-Studio.apk) · Android 10 or later · 9.22 MiB

| Build detail | Value |
| --- | --- |
| Application ID | `id.arjen.studio` |
| Android version | `1.4.1` (build `7`) |
| APK SHA-256 | `f01482a144bf6b17f94a86e6f6ff75bb1e2dfe25c7d353ba1db071d1e4389b44` |

The APK uses the same signing certificate as v1.4.0. Export open photos before installing. Android and editor versions advance separately. The bundled editor includes the layout patch on the 1.4.0 baseline, so the update screen may initially show **APK 1.4.1** and **Editor 1.4.0**.

If the updated toolbars already appear on a compatible installation, you can keep using that installation. A signed editor update can deliver the layout independently of this APK.

## v1.4.0 · 28 December 2026

### Edit multiple photos in one session

- Import several photos together and add more from the camera or file picker.
- Switch with thumbnails, arrow keys or a horizontal swipe at 100% zoom.
- Keep separate crops, filenames, effects, adjustments and undo histories for each photo.
- Reserve drag gestures for panning, cropping and painting when those tools are active.

The gallery is temporary. Export each finished photo before leaving the session.

## v1.3.0 · 28 December 2026

### Accounts for the AI assistant

- Introduced username and password sign-in for the assistant. Ordinary editing, camera capture and export remain available to guests.
- Replaced individual access codes with accounts and moved provider selection and request limits into the admin workflow.
- Added recommendations based on the current photo's light, color and detected faces.
- Updated OpenRouter and Cloudflare response handling and fallback behavior.
- Removed the default portrait from the opening screen.

## v1.2.1 · 27 December 2026

### Shared AI quotas and Android updates

- Added per-user daily allowances and separate tracking for text and image requests.
- Added a provider usage view to the admin dashboard.
- Set the production update channel as the Android default while preserving custom channels.

## v1.2.0 · 27 December 2026

### Local and cloud editing

- Added server-managed and personal API options with fallback between eligible providers.
- Kept familiar edit commands on the device to reduce cloud requests.
- Required confirmation before sending an image for cloud editing.
