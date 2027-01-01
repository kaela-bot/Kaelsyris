# Kaelsyris — implementation plan

## Product direction

Kaelsyris is a personal Android-first music player fork based on Metrolist. The visual direction is dark-first glassmorphism: translucent layered surfaces, soft violet illumination, restrained borders, rounded geometry, and motion that does not distract from playback.

## Implementation phases

1. **Fork foundation (started)** — rebrand the app, give it a distinct Android application ID, prevent the fork from installing official Metrolist updates, and establish a violet/lavender theme palette.
2. **Glass UI** — redesign the home, library, mini-player, and full player with reusable translucent surfaces; preserve accessibility, contrast, and low-end-device performance.
3. **Lyrics experience** — refine the existing timed and word-synchronized lyrics into a karaoke-focused presentation. The source already contains lyric synchronization and word-animation infrastructure; this phase should extend it rather than duplicate it.
4. **Listening statistics** — adapt the existing statistics screens and history data into a coherent listening dashboard with daily/weekly/monthly summaries, top tracks, and top artists.
5. **Additional listening tools** — review and selectively add useful features such as sleep timer, queue improvements, and player personalization.
6. **QA and release** — build Android variants, test on a physical device, verify playback/background behavior, and package a separately identifiable APK.

## Repository constraints and feature decisions

- The repository's `AGENTS.md` explicitly lists audio visualizers among rejected additions. Do not implement an audio visualizer unless the project maintainer explicitly approves an exception.
- The repository already includes listening statistics screens and word-synchronized lyric rendering. Prefer extending these existing systems over creating parallel implementations.
- This first change is only the fork foundation. It does not claim that the full glass UI, karaoke refinements, or new statistics dashboard are complete.
