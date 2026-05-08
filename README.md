# Chinese CI Library

A curated, view-ranked, tag-filterable index of the most-watched videos in Mandarin Comprehensible Input — built for an independent study in Language Autopedagogy (Mandarin Chinese).

**Live site:** https://k-lauren.github.io/chinese-ci-playlists/

## What this is

400 videos across four levels (Beginner / Intermediate / Advanced / Native), pulled from established Mandarin CI channels plus a small set of popular native-content channels. Ranked by view count with a per-channel cap of 35 to keep the lists diverse. Videos are tagged for HSK level, format, length, and English subtitle availability.

The "Native" tier holds Chinese-language content made for native speakers (老高與小茉, 小Lin说, 阿斗归来了, etc.) — useful as authentic input for advanced learners, kept separate from pedagogical content.

## How it was built

1. **Channel-anchored seed list** — twelve learner-facing CI channels plus six native-content channels.
2. **Full upload pull** via the YouTube Data API — ~6,800 candidate videos.
3. **Two-pass level classification** — title-based HSK / Chinese-keyword override, channel-default fallback. Native channels are exempt from reclassification.
4. **Ranking + per-channel cap** — top 100 per bucket, max 35 from any single channel.
5. **Eight YouTube playlists** (50 each) created via YouTube's internal playlist API.

See [the about page](about.html) for full methodology and Mandarin-specific caveats.

## Companion site

[Japanese CI Library](https://k-lauren.github.io/japanese-ci-playlists/) — same pipeline, three buckets, JLPT instead of HSK.

## Stack

- Vanilla HTML / CSS / JS — no build step
- YouTube Data API v3 + YouTube internal innertube API
- Python for ranking + tag derivation
- GitHub Pages

## License

The site code is MIT. Video content belongs to the respective creators.
