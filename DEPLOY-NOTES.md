# Deploy notes (for whoever updates the server)

## How to deploy (since 2026-12-22)
The site runs on a new server. Its web root is **not** a git checkout — don't run `git pull` there.

1. Merge the finished work into `main` (PR + merge, as before).
2. On the server, run the **`publish-site`** command.

`publish-site` takes the latest `main`, copies **only the public files** into the web root and **deletes pages/files that
were removed from the repo** automatically. There is nothing to upload by hand and no file list to delete by hand.

The change log below is kept as history: the "upload …" lines were instructions for the old manual process, and
nothing needs to be done for them any more — every deploy is just step 1 + step 2.

## Not public (never copied to the web root — `publish-site` leaves these out)
- `_archive/` (archived content, not part of the live site)
- `_lessons/` (lesson source text used by `build-lessons.py`; the built pages are `lessons/` and `fa/lessons/` — DO upload those)
- `_brokers/` (broker data used by `build-brokers.py`; the built pages are `brokers.html` and `fa/brokers.html` — DO upload those.
  Since 2026-10-29 they show a "coming soon" box instead of the broker profiles — overwrite the old copies on the server)
- `_articles/` (article source text used by `build-articles.py`; the built pages are `articles/` and `fa/articles/` — DO upload those)
- `_podcast/` (episode data used by `build-podcast.py`; the media lives in `assets/podcast/` — DO upload that)
- `_books/` (book data used by `build-books.py`; the built pages are `books.html` / `fa/books.html`, files go in `assets/books/` — DO upload those)
- `*.md`, `*.py`, `.git*` (docs and build scripts)

## New pages (2026-10-30)
- `services.html` and `fa/services.html` — new Services page. Every HTML page changed too (menu/footer link and
  asset version `?v=20261030`), so upload all `*.html`, `fa/`, `lessons/`, `fa/lessons/`, `sitemap.xml` and `assets/css/global.css`.

## New pages (2026-11-01)
- New folders `articles/` and `fa/articles/` (6 article pages each). `articles.html` and `fa/articles.html` changed,
  and every HTML page has the new asset version `?v=20261101b` — upload all `*.html`, `fa/`, `lessons/`, `fa/lessons/`,
  `articles/`, `fa/articles/`, `sitemap.xml` and `assets/css/global.css`.

## Wording update (2026-11-01)
- Dari «جلسه» → «سشن» across the site: upload `index.html`, `students.html`, `services.html`, `tools.html`,
  `market-hours.html`, `articles.html`, `articles/` and the matching `fa/` pages (or simply all `*.html` + `fa/` + `articles/`).

## Podcast (2026-11-01)
- New folder `assets/podcast/` (episode MP3 ~13.6 MB at 96 kbps — replaced 2026-11-01 from the first 18 MB upload, overwrite it — + cover JPGs) — upload it. `podcast.html` / `fa/podcast.html` now show
  Episode 1 with an audio player; every HTML page has asset version `?v=20261101c` (upload all `*.html`, `fa/`, `lessons/`,
  `articles/`, `fa/lessons/`, `fa/articles/`, `sitemap.xml`, `assets/css/global.css`).
- The web server must serve `.mp3` with byte-range support (nginx/Apache do this by default) so listeners can skip/seek.
  Check after deploy: `curl -sI -H "Range: bytes=0-99" https://forexschool.store/assets/podcast/forex-school-podcast-e01.mp3`
  should answer `206 Partial Content`.

## New article (2026-11-02)
- `articles/triple-central-bank-week-november-2026.html` + `fa/articles/…` (weekly outlook).
  (It was first published as `…/tradechi-15-triple-central-bank-week.html` — see "Removed pages" below.)
  `articles.html` / `fa/articles.html` and all article pages changed; every HTML page has asset version `?v=20261102`
  — upload all `*.html`, `fa/`, `lessons/`, `articles/`, `fa/lessons/`, `fa/articles/`, `sitemap.xml`, `assets/css/global.css`.

## New page (2026-11-02): Books
- `books.html` and `fa/books.html` (new, "coming soon" for now) + a "Books / کتاب‌ها" footer link on every page; asset
  version `?v=20261102b` — upload all `*.html`, `fa/`, `lessons/`, `articles/`, `fa/lessons/`, `fa/articles/`, `sitemap.xml`,
  `assets/css/global.css`. Later, book files will be added under `assets/books/`.

## New articles (2026-11-12)
- 4 new pages in `articles/` and `fa/articles/`: `support-and-resistance`, `stop-loss-take-profit-risk-reward`,
  `spreads-commissions-swaps-trading-costs`, `gold-xauusd-for-beginners` (.html). `articles.html`, `fa/articles.html`,
  every article page (prev/next links) and `sitemap.xml` changed — upload `articles/`, `fa/articles/`, `articles.html`,
  `fa/articles.html`, `sitemap.xml`. No CSS/JS change.

## Podcast Episode 2 (2026-11-13)
- New files `assets/podcast/forex-school-podcast-e02.mp3` (5.1 MB) and `assets/podcast/e02-cover.jpg`;
  `podcast.html` and `fa/podcast.html` changed (Episode 2 on top) — upload those four files. No CSS/JS change.

## Podcast Episodes 3–6 (2026-11-30)
- New files in `assets/podcast/`: `forex-school-podcast-e03.mp3` … `forex-school-podcast-e06.mp3` (5.6 / 4.2 / 3.8 / 5.0 MB)
  and `e03-cover.jpg` … `e06-cover.jpg`; `podcast.html` and `fa/podcast.html` changed (Episode 6 on top) — upload those
  ten files. No CSS/JS change.

## New WhatsApp channel link (2026-11-30)
- Every "WhatsApp channel" link now points to `https://whatsapp.com/channel/0029VbE6hC2HwXb6TT8JoV2N`. Almost every page
  changed (footer link) — upload all `*.html`, `fa/`, `lessons/`, `fa/lessons/`, `articles/`, `fa/articles/` and `llms.txt`.
  No CSS/JS change.

## New articles (2026-12-01)
- 4 new pages in `articles/` and `fa/articles/`: `japanese-candlesticks-for-beginners`,
  `how-to-identify-a-trend-moving-averages`, `interest-rates-and-currencies-central-banks`,
  `trading-psychology-fear-greed-revenge-trading` (.html). New topic filter "Trading psychology" on the Articles page.
  `articles.html`, `fa/articles.html`, `articles/support-and-resistance.html`, `fa/articles/support-and-resistance.html`
  (prev/next link) and `sitemap.xml` changed — upload `articles/`, `fa/articles/`, `articles.html`, `fa/articles.html`,
  `sitemap.xml`. No CSS/JS change.

## New testimonial (2026-12-01)
- Monika Haidari (Kabul) added to the home-page carousel and Student Stories; student count 22 → 23.
  Upload `index.html`, `students.html`, `fa/index.html`, `fa/students.html`. No CSS/JS change.

## 7 new testimonials (2026-12-02)
- Azizullah Fakoori (Uruzgan), Ahmad Hamed Ziayee (Kabul), M. A. H. (Ghazni), Sharif Hasani (Ghazni), Rahim Ranjbar (Tehran),
  Safar Ali Amiri (Mashhad), Mojtaba Danesh (Daikundi) — home-page carousel + Student Stories; 30 students from 11 cities.
  Upload `index.html`, `students.html`, `fa/index.html`, `fa/students.html`. No CSS/JS change.

## New testimonial (2026-12-02, second)
- Mohammad Zaher Mohammadi (Ghazni) — home-page carousel + Student Stories; 31 students from 11 cities.
  Upload `index.html`, `students.html`, `fa/index.html`, `fa/students.html`. No CSS/JS change.

## New testimonial (2026-12-03)
- Tawfiq (Kabul) — home-page carousel + Student Stories; 32 students from 11 cities.
  Upload `index.html`, `students.html`, `fa/index.html`, `fa/students.html`. No CSS/JS change.

## New testimonial (2026-12-03, second)
- Mohammadi (Mazar-i-Sharif) — home-page carousel + Student Stories; 33 students from 12 cities.
  Upload `index.html`, `students.html`, `fa/index.html`, `fa/students.html`. No CSS/JS change.

## Brokers: TraderTok profile (2026-12-03)
- `brokers.html` / `fa/brokers.html` now show the TraderTok profile ("Register now" button + downloadable guides)
  instead of "coming soon". New folder `assets/brokers/tradertok/` (2 PDFs, 2 MP4s, 2 JPG posters, ~17 MB) — upload it.
- `assets/css/global.css` changed and every HTML page has the new asset version `?v=20261203` — upload all `*.html`,
  `fa/`, `lessons/`, `fa/lessons/`, `articles/`, `fa/articles/`, `sitemap.xml` and `assets/css/global.css`.
- `_brokers/` is source data only — do not upload it (as before).

## Brokers: TraderTok update (2026-12-03, second)
- Regulation badge removed; 3rd guide added — new files `assets/brokers/tradertok/tradertok-connect-metatrader5-guide.pdf`,
  `.mp4` and `.jpg` (~7 MB). `assets/css/global.css` changed again and every HTML page now has `?v=20261203b` —
  upload all `*.html`, `fa/`, `lessons/`, `fa/lessons/`, `articles/`, `fa/articles/`, `assets/css/global.css` and the
  whole `assets/brokers/tradertok/` folder.

## Articles: 4 new (2026-12-11)
- New pages `articles/` + `fa/articles/`: `currency-pairs-explained-majors-minors-exotics.html`,
  `order-types-market-limit-stop.html`, `fibonacci-retracement-for-beginners.html`, `how-to-build-a-simple-trading-plan.html`.
- Changed: `articles.html`, `fa/articles.html`, every other page in `articles/` and `fa/articles/` (structured data),
  `sitemap.xml`. No CSS/JS changes — upload the whole `articles/` and `fa/articles/` folders, both list pages and the sitemap.

## New article (2026-12-22)
- `articles/chart-timeframes-multiple-timeframe-analysis.html` + `fa/…` (EN + FA); article lists, the other article pages
  (prev/next + structured data) and `sitemap.xml` changed. Deploy: merge to `main`, then run `publish-site`.

## Articles: 10 new (2026-12-25)
- New pages in `articles/` and `fa/articles/`: weekend-gaps-monday-open, rsi-indicator-overbought-oversold-divergence,
  chart-patterns-double-top-head-and-shoulders, breakout-or-fakeout, nfp-us-jobs-report-explained,
  risk-on-risk-off-safe-haven-currencies, drawdown-math-losing-and-recovering, overtrading-fewer-better-trades,
  lot-sizes-standard-mini-micro, how-to-backtest-a-trading-strategy. `articles.html`, `fa/articles.html` and `sitemap.xml` updated.
- Deploy: merge to `main`, then run `publish-site` on the server.

## Books: first book (2026-12-26)
- `books.html` / `fa/books.html` now show the first book, Trading in the Zone (Mark Douglas) — intro, summary, quick facts,
  key lessons, who it is for, practice tip. New file: `assets/books/trading-in-the-zone.jpg` (Forex School cover card).
  No book file is shared (copyrighted). CSS changed (`global.css`, assets re-stamped ?v=20261226).
- Deploy: merge to `main`, then run `publish-site` on the server.

## Books: second book (2026-12-26)
- `books.html` / `fa/books.html`: added The God of Trading: Honma (Lee Hyung-do, Korean, 2008) at the top.
  New file: `assets/books/the-god-of-trading-honma.jpg` (Forex School cover card). No book file (copyrighted).
- Deploy: merge to `main`, then run `publish-site` on the server.

## Books page: overview grid (2026-12-26)
- `books.html` / `fa/books.html` now open with an overview of all books (cover tiles + category filter buttons);
  tapping a book shows its full introduction (`books.html#<book-id>`, old links still work). CSS changed:
  `assets/css/global.css`, assets re-stamped `?v=20261226b` on all pages.
- Deploy: merge to `main`, then run `publish-site` on the server.

## Books page: mobile scroll fix (2026-12-26)
- `books.html` / `fa/books.html`: opening a book (tile, next/previous, shared link) now always lands at the top of the book on
  phones; going back returns to that book's tile. Only these two pages changed (inline script).
- Deploy: merge to `main`, then run `publish-site` on the server.

## Books: 10 new books (2026-12-26)
- `books.html` / `fa/books.html`: +10 books (now 12): Thinking in Bets, Naked Forex, Trade Your Way to Financial Freedom,
  Day Trading and Swing Trading the Currency Market, The Daily Trading Coach, Trading for a Living, Market Wizards,
  Reminiscences of a Stock Operator, Technical Analysis of the Financial Markets, Japanese Candlestick Charting Techniques.
  New cover files in `assets/books/` (10 JPGs). On phones the category buttons are now one swipeable row
  (`global.css`, assets re-stamped `?v=20261226c` on all pages).
- Deploy: merge to `main`, then run `publish-site` on the server.

## Books in the main menu (2026-12-27)
- All pages (EN + `/fa/`): "Books" / «کتاب‌ها» added to the top menu between Podcast and FAQ (also in the phone menu);
  highlighted on the Books page. Menu spacing tightened slightly at 961–1180 px so the 9 items fit (`global.css`,
  assets re-stamped `?v=20261227`).
- Deploy: merge to `main`, then run `publish-site` on the server.

## Courses: group / one-to-one note + Private Courses section (2026-12-27)
- `courses.html` / `fa/courses.html`: a short paragraph under the page intro saying both courses can be taken in a
  group or individually (links down to the new section), and a new "Private Courses" / «دوره‌های خصوصی» section
  (`#private`, after the Advanced course) with a WhatsApp button that opens a chat with the owner's number and a
  ready-made message. Lesson pages rebuilt (they copy the courses header/footer). CSS in `global.css`, assets re-stamped `?v=20261227b`.
- Deploy: merge to `main`, then run `publish-site` on the server.

## Courses: Masterclass "Coming soon" section (2026-12-27)
- `courses.html` / `fa/courses.html`: new "Masterclass" / «مستر کلاس» section (`#masterclass`) right below the Advanced
  course: one-line description + "Coming soon..." / «به‌زودی...». The course content itself is still a draft (not published).
  CSS in `global.css`, assets re-stamped `?v=20261227c`; lesson pages rebuilt.
- Deploy: merge to `main`, then run `publish-site` on the server.

## Removed pages (history — `publish-site` now deletes removed files automatically)
| Since | File(s) | Why |
|---|---|---|
| 2026-10-01 | `islamic-finance.html`, `fa/islamic-finance.html` | Islamic Finance section removed (archived in `_archive/islamic-finance/`) |
| 2026-11-02 | `articles/tradechi-15-triple-central-bank-week.html`, `fa/articles/tradechi-15-triple-central-bank-week.html` | Article renamed to `triple-central-bank-week-november-2026.html` (owner: no brand/edition in URLs) — delete if it was uploaded |

After a deploy, these old URLs should return the site's 404 page.
