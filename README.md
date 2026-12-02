<p align="center"><a href="https://journione.ai/"><img src="docs/assets/journione-lockup.svg" alt="JourniOne" width="360"></a></p>

# JourniOne · Travel Journal Creator for DeepSeek Harness

[English](README.md) · [简体中文](README.zh-CN.md)

**Turn the places you dream of into a trip you can actually take.**

Start with a travel idea. JourniOne helps you plan each day, find hotels that fit your route and budget, and bring everything together in a beautiful **Travel Journal—an interactive travel guide** you can explore and share like a flipbook. Spend less time piecing together advice, learn more about your destination, and make your travel budget go further.

![JourniOne travel guide covers featuring Tokyo, Beijing, the Gold Coast, the Maldives, and more](docs/assets/readme/journione-travel-journal-covers.webp)

## From an idea to a plan you can follow

Tell JourniOne where you want to go, what you enjoy, and who is coming—or share an existing itinerary, photos, and notes. It plans daily routes around your interests and pace, checks key places and transport, and makes room for sightseeing, meals, travel, and rest.

![Planning features: information sources, hotel and flight options, and an explorable travel guide](docs/assets/readme/journione-planning-features.webp)

Once you confirm the plan, it becomes a visual guide you can explore like a travel handbook. Use the **Journal view** for images, stories, and daily plans, and the **Map view** for places and routes. Open a place to learn more. Get to know your destination before departure, then check what is next while you travel.

![Map view of a Western Sichuan trip alongside its daily itinerary](docs/assets/readme/journione-map-itinerary.webp)

*See where places are and compare them with each day's itinerary and transport.*

You can plan the route before choosing dates or booking flights and hotels. Adjust it anytime, then say: “Create the Travel Journal from this version.”

## Find hotels and flights for your route

Search hotel and flight quotes when you need them, then compare prices, room terms, availability, airport transfers, and arrival times alongside your daily route. JourniOne connects these results to the same travel plan.

![Hotels and flights alongside a Western Sichuan travel guide](docs/assets/readme/journione-hotel-flight-bookings.webp)

## Share your travel ideas

Send your guide, itinerary cards, or a share link to friends, or post them on social media. Others can enjoy your ideas, understand each day's plans, and see where everything is—making your itinerary a starting point for planning together or inspiration for another trip.

![Illustrated Western Sichuan guide with destination overview and trip highlights](docs/assets/readme/journione-journal-overview.webp)

*An explorable visual guide helps friends understand your route and what makes it special.*

Trip links can be viewed without signing in. Sign in to save your own journal, keep editing, and share it from the page. Daily Google Maps routes show each day's places in order. Refer to the page for the actual images and map presentation.

Before sharing, remove personal details, photos, or document content you do not want to make public. Anyone with a public link may be able to access its contents. See [Privacy and sharing](https://github.com/JourniOne-ai/JourniOne-Planning-Skills/blob/main/PRIVACY.md).

## Install

Requires Node.js 24.9+ and DeepSeek Harness 0.2.2 series (from 0.2.2-rc.1; recommended: 0.2.2-rc.5).

```sh
dsh plugin --profile web add github:JourniOne-ai/JourniOne-DSH-Plugin
dsh --profile web
```

Configure a model in DSH, then describe your trip naturally or invoke `/journione-travel-journal`. The bundle connects to the public JourniOne MCP at `https://journione.ai/api/mcp`. JourniOne creation and status tools need no JourniOne token.

[Installation and verification](INSTALL.md) · [Original JourniOne Skill](https://github.com/JourniOne-ai/JourniOne-Planning-Skills)

## Compatibility and validation

Bundle version 0.1.4 admits `>=0.2.2-rc.1 <0.2.3-0`. DSH rc.2 and rc.5 passed actual host checks on Windows, macOS and Linux: GitHub/tarball installation, Skill loading, five MCP tools, journal creation and status polling. The rc.5 journal reached `full_ready` with map artifacts ready. These are code-driven host checks; natural-language conversation and the user's Desktop UI still require separate acceptance. Other admitted versions have not each been tested. See [Compatibility checks and evidence](docs/COMPATIBILITY.md).

## Credits

Product introduction, logo and screenshots are adapted from the [JourniOne Planning Skills repository](https://github.com/JourniOne-ai/JourniOne-Planning-Skills). [MIT](LICENSE) © 2026 JourniOne.
