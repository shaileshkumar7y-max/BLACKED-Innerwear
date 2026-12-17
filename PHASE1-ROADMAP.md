# BLACKED Innerwear — Universe Integration Roadmap

**Phase 1 foundation | 17 December 2026 | Shail GitHub account**

Target production repository: `shaileshkumar7y-max/BLACKED-Innerwear`. Existing GitHub Pages V4 stays unchanged during foundation work. `BLACKED-UNIVERSE` remains the staging/integration project; original source repositories remain intact. Merge tested, reviewed modules into production only after their release gates pass. The separate ChatGPT Site may be newer and is not automatically synchronized.

## Audit

| Source repository | Local image files in source tree | Integration target |
|---|---:|---|
| Art- | 59 | Art gallery, 47 documented artworks and 9 collections, viewer and filters |
| Big-project- | 0 | Shared navigation, campaign gallery, remote image resilience; separate referenced images are not counted |
| New-show- | 2 | Original show, local challenges, voting, trophies and safe skip/stop controls |
| New-product- | 56 | Campaign assets, pose collections, prompt builder and optional authorized generation |
| Game- | 85 | 21 documented game experiences, 26-product catalogue and fit tools |
| Riz- | 5 | Original fictional characters, chat/story UI, preferences and import/export |
| Art-v2- | 41 | Theme, studio shelf, pose/museum viewer, seasonal campaign design |
| BLACKED-Innerwear V4 | 15 | Existing product and lookbook images, cart, filters, fit and private wellness tools |

Seven source-tree inventories: 248 image files, 190 unique Git blob hashes and 58 exact duplicate copies. Adding the locally retained V4 website image copy: 263 image entries, 205 distinct blob hashes and 58 duplicate copies; 31,122,841 total bytes before deduplication. This is an inventory of local image files/icons, not a count of approved product photos. Remote references are not counted. Identical hashes do not detect visually similar images. No new source images have been approved or published in Phase 1.

## Target experience and architecture

One consistent premium mobile-first design, accessible navigation, responsive images, true page routes and bottom navigation. Shared components, CSS tokens, typed product/gallery data, isolated modules and unified search. Build the staging app with Svelte + TypeScript + Vite; use repository-base-safe URLs and hash/static routing suitable for GitHub Pages. Existing V4 static files stay untouched until migration is tested.

| Route | Purpose |
|---|---|
| Home | Campaign hero, featured collections, navigation |
| Shop | Verified catalogue, sizes, filters, wishlist, cart and enquiry |
| Art | Reviewed collections, metadata, large viewer, favourites |
| Play / Show | Original games, opt-in challenges, fashion voting and local achievements |
| Create / Characters | Non-explicit creative prompt studio and fictional character experiences; clear demo labels |
| Wellness | Educational care and optional on-device period/fit tools; no diagnosis or contraception claims |
| Profile | Local preferences first, account/cloud sync only with proper backend |
| Admin | Server-authorized product, stock, moderation, analytics and order management later |

### Media migration rules

1. Use `PHASE1-ASSET-INVENTORY.json` as the inventory snapshot. Keep repo, exact path, blob hash, byte size and review status for provenance.
2. Before importing, inspect actual image content and verify permission, consent, licensing and appropriate public presentation. Retain only approved, non-explicit editorial, product and suitable artistic assets. Do not treat public repository visibility as commercial reuse permission.
3. Deduplicate by binary hash; keep one asset and map source references. Create thumbnails, responsive sizes, WebP/AVIF where useful, alt text, captions and fallback states. Verify remote sources separately; prefer authorized same-origin files for stability.
4. Keep source media inventory private data-free; no credentials, personal data, unreviewed images, or user wellness/chat records in public Git. Use explicit user authorization for private Library images and downstream provider sharing.
5. Add reviewed assets in small phase commits, validate all paths, test production URL and offline navigation, document rollback commit. Image approval requires individual review; Phase 1 does not claim that review occurred.

## Phase roadmap and acceptance gates

| Phase | Deliverable | Must pass before completion |
|---|---|---|
| 1 | Audited inventory, architecture, migration plan, roadmap | Reconcile hashes and counts; preserve V4 runtime; upload planning files |
| 2 | Premium multi-page application shell in staging | Mobile/desktop navigation, route refresh, accessible controls; approved hero assets |
| 3 | Fashion shop, art collections, image migration | Verified approved image links, search/filter, viewer and catalogue tests; label sample prices |
| 4 | Original games, show mode, rewards | Test scoring, skips, reset, local save; no gambling or forced interactions |
| 5 | Creative studio and original fictional characters | Non-explicit content, clear preview vs AI, provider error handling, approved reference images; no client secrets |
| 6 | Secure accounts, database and cloud synchronization | Auth/access control, data isolation, export/delete, wellness privacy, secure backend |
| 7 | Business hub, admin, analytics and monetization | Real inventory/price data, role checks, consented analytics, payment provider test mode; no unverified orders |
| 8 | QA, performance, accessibility, release | Android/desktop E2E, no broken assets, security checks, backup and rollback, verified live deployment |

## Release approach

Work sequentially. Keep feature commits small and preserve the production V4 until Phase 8 acceptance. Where appropriate, release independently tested improvements rather than replacing the entire site blindly. GitHub Pages offers static hosting; live transactions, private profiles, shared voting, cloud data and AI calls require separately configured authorized services, secure backend and testing. Never embed private credentials. Record actual tests, gaps and deployment status in each phase.
