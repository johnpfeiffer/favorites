# Episode lookup

Stop once the exact episode, canonical and original release are verified. Keep feed titles intact.

1. Run `tools/fav/fav podcast lookup --show <slug> <keyword>` or search `podcasts/<slug>.json`. Compare guest, topic, show and date. Episode numbers, slugs and mirror headlines can drift. Inspect `canonicalPattern` and `notes` in `podcasts/registry.json`. Prefer the publisher's specific episode page over a player or show homepage.
2. For Apple `/id<showId>?i=<trackId>` run `tools/fav/fav date <apple-url>`. Match the track ID exactly. A bare track lookup fails. From a video or transcript verify the show spelling and ID via `itunes.apple.com/search?term=<show>&entity=podcast`, then match `trackName`, `releaseDate` and `trackViewUrl` in `itunes.apple.com/lookup?id=<showId>&entity=podcastEpisode&limit=200`.
3. Older episodes can fall outside that window. Check the Apple episode page, search the exact `i=<trackId>` or follow `feedUrl` from `https://itunes.apple.com/lookup?id=<showId>` through redirects. Match the RSS item, link and pubDate. Check original airing on reruns. For rebrands match topic and series position and report title changes.
4. For recurring unindexed shows add the verified feed to the registry. Refresh only a missing or stale show with `tools/fav/fav podcast refresh --show <slug>`. Use `--check` for read-only drift detection. Preserve the submitted Apple URL as `archivedAt` when using a different canonical. If Apple is the only working source, keep it canonical without duplicating it.
