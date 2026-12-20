# URL recovery

Check the final URL, declared canonical and actual content. If a publisher [retitles the same article](https://github.com/johnpfeiffer/favorites/pull/78) at the same URL, keep the URL and treat the new headline as evidence for the curated title.

| Observation | Action |
| --- | --- |
| 403, challenge, TLS failure or paywall | Retry in a browser, with a browser user agent or HTTP/1.1. Keep a verified live paywalled original. |
| Podcast app returns a shell, homepage canonical or 404 | Render the episode and match its heading and notes. Page through Load More or search the feed/API by title and date. Find the slug by title and date. Never guess it. [Managing Up](https://github.com/johnpfeiffer/favorites/pull/72) was hidden behind Load More. |
| Missing page, dead domain, parked page or unrelated redirect | Search the same publisher for a moved copy by title and author. Verify identity before changing `url`. |
| Verified move | Use the working canonical. For `archivedAt` prefer the original bookmark's last working capture, then a capture of the destination. For a PDF moved to a landing page, archive the direct file. |
| Confirmed gone with no move | Promote a verified snapshot of the original to `url`. Keep only a different working alternate. Omit the dead original. Report the change or flag unresolved if no copy works. |

Accept working author mirrors or archive.today captures. Reject archived errors even with HTTP 200. Check for duplicates after changes.

If `fav wayback` fails, try [availability](https://archive.org/wayback/available) with `url` and inspect `archived_snapshots.closest`, then [CDX](https://web.archive.org/cdx/search/cdx) with `url`, `filter=statuscode:200` and `limit=-1` (latest) or `1` (earliest). Try www variants. Normalize snapshots to HTTPS. Space requests by 8s, back off at least 25s on throttling and retry. Treat an outage as unknown and report missing coverage.

## Bulk checks

In the first audit, parallel requests caused 83 of 89 errors through Wayback refusals and YouTube throttling. Retry a sample serially before treating a cluster as link rot.
