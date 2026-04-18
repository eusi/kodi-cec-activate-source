# Kodi CEC Activate Source

Kodi service addon that sends CEC Active Source when Kodi becomes active again. Switches your TV or AVR back to the Kodi input when playback starts, the screensaver is dismissed, or the display wakes.

## Repository layout

    kodi-cec-activate-source/
    ├── service.cec.activate.source/
    ├── LICENSE
    └── README.md

The addon folder must be named `service.cec.activate.source`.

## What it does

The addon listens for Kodi events and sends `CECActivateSource` in these cases:
- video playback starts
- the screensaver is dismissed
- the display wakes

To avoid duplicate triggers, repeated events within 3 seconds are ignored.

## Requirements

- Kodi
- HDMI-CEC enabled in Kodi
- A TV and/or AVR with CEC support

## Installation

1. Download or clone this repository
2. Copy the folder `service.cec.activate.source` into your Kodi addons directory
3. Start Kodi
4. Go to `Settings -> Add-ons -> My add-ons -> Services`
5. Enable the addon manually

## Notes

CEC behavior depends on your TV, AVR, and their CEC implementation.
Some devices may ignore source activation commands or react differently.

## License

MIT