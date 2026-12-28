# Third Person Maps (UNOFFICIAL)

Fabric 1.21.1 compatibility port of Third Person Maps by Pepperoni__Jabroni__.
This community port is not affiliated with or endorsed by the original author.

## Features

- Displays held maps in the HUD while using a third-person camera.
- Supports maps held in either hand and updates them as the player explores.
- Configurable map scale and per-hand screen offsets.

## Requirements

Minecraft 1.21.1, Java 21, Fabric Loader, Fabric API and Cloth Config are required.
Mod Menu is optional and provides an in-game configuration screen.

## Source and license

Upstream: https://github.com/Pepperoni-Jabroni/ThirdPersonMaps
Port source: https://github.com/JustHari01/ThirdPersonMaps-1.21.1-Fabric-Port

The upstream source and artwork remain credited to their original author.
The included GPL version 3 license applies to this port. See LICENSE.

## Port changes

2026-12-28: Updated the Fabric build and dependencies for Minecraft 1.21.1,
adjusted client-only metadata and HUD initialization, and added port attribution.
Based on upstream revision `b7ac2a572c03456b17dafdd273944e7502f32470`.

## Verification

Run `gradlew build` with Java 21. An isolated Fabric 1.21.1 client smoke test
created a temporary single-player world, equipped synthetic maps in both hands,
and rendered both HUD maps in third person. Multiplayer and other mod
combinations remain untested.

The optional smoke harness can be built with
`gradlew runClient --init-script test-harness/smoke.init.gradle`.
Run it in a separate test environment because it creates a local test world.

AI tools assisted with compatibility changes and documentation.
The separate listing icon was generated with an AI-assisted drawing script
in `tools/generate_listing_icon.py` using Pillow.
