# Favorite record

One entry from [ai.jsonld](../../../../content/ai.jsonld). Append just the inner object to an existing list.

```json
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "AI",
  "itemListElement": [
    {
      "@type": "PodcastEpisode",
      "name": "Latent Space: Harbor - Agents, Benchmarks and Evals (Alex Shaw, Manifest)",
      "url": "https://latent.space/p/harbor/",
      "archivedAt": "https://podcasts.apple.com/us/podcast/latent-space-the-ai-engineer-podcast/id1674008350?i=1000807724534",
      "datePublished": "2026-12-15",
      "keywords": [
        "AI",
        "Agents",
        "Evals",
        "Harbor",
        "Alex Shaw",
        "Manifest",
        "Podcast"
      ]
    }
  ]
}
```

The [Go reader](../../../../tools/fav/content.go) skips per-entry `@type` and decodes both an absent and a null `datePublished` as nil. Check the raw JSON for the correct media-derived type and an explicit date key. Omit `archivedAt` when no alternate exists.
