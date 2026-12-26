# Forex School (forexschool.store) — notes for Claude

Read `README.md` for how the site is built. Key rules:

- **Bilingual:** English pages at the root are the source of truth; `/fa/` (Dari) is generated.
  After editing any root page run `python build-fa.py` then `python build-geo.py`.
  Lessons: edit `_lessons/*.py` (never `lessons/*.html`), then run `python build-lessons.py` before build-fa.
  Articles: edit `_articles/articles.py` (newest first), then run `python build-articles.py` before build-fa.
  Books: edit `_books/books.py` (template inside; book file + cover in `assets/books/`), then `python build-books.py`
  before build-fa. STANDING (owner, 2026-12-26): every book the owner names = EN + FA entry with title, author, intro,
  summary + useful extras (`details` quick facts, `ideas` key lessons, `for_whom`, `tip` linked to our courses, `note`).
  Page = overview grid + category filters; tap a book → its full card (`#id`). Each book needs `cat` + `teaser`.
  Copyrighted books: NO file — `note` says where to get it; cover = our own branded card (see the first book's JPG).
  Books so far (12): Trading in the Zone, The God of Trading: Honma (owner's picks), + 10 chosen by Claude (2026-12-26):
  Thinking in Bets, Naked Forex, Trade Your Way to Financial Freedom, Day Trading & Swing Trading the Currency Market (Lien),
  The Daily Trading Coach, Trading for a Living, Market Wizards, Reminiscences of a Stock Operator, Murphy's Technical
  Analysis of the Financial Markets, Nison's Japanese Candlestick Charting Techniques. Don't add duplicates.
  Brokers: edit `_brokers/brokers.py`, then run `python build-brokers.py` before build-fa.
  Live brokers: TraderTok (2026-12-03). EVERY broker follows the same format (owner, 2026-12-03, template in the file):
  short intro + company/regulation, accounts & costs (spread, commission, swap, leverage), platforms, deposits &
  withdrawals, pros/cons, "Best for" — only the facts traders need from the owner's material, EN + FA;
  the owner's sign-up link as `register_url` (a big "Register now" button, never the raw link); the owner's
  step-by-step PDFs/videos as `guides` → files in `assets/brokers/<id>/` (+ same-name .jpg video poster), downloadable.
  Old profiles (8 brokers) are in `_brokers/archive_2026-10.py` / branch `archive/brokers-v1` — don't republish unasked.
  Testimonials: add them to the carousel in `index.html` only, then run `python build-students.py`
  (before build-fa) — it syncs `students.html` and all student/city counts.
  After editing CSS/JS run `python bump-assets.py` first. Every visible string needs both
  `<span class="lang-en">` and `<span class="lang-fa">`.
- **Brand names:** "Forex School" in English, «مکتب فارکس» in Dari.
- **Wording (owner, 2026-11-01):** in Dari use «سشن», never «جلسه», for sessions (market sessions and class/service
  sessions alike). Only a central bank's *meeting* (e.g. FOMC) may stay «جلسه».
- **Workflow agreed with the owner:** make changes on the working branch, open a PR and merge it into
  `main`; a separate Claude session deploys `main` to the server when the owner asks. Since 2026-12-22 the server's web root
  is not a git checkout: deploying = merge to `main`, then run `publish-site` on the server (copies only public files and
  deletes removed pages automatically — see `DEPLOY-NOTES.md`). Still add a short `DEPLOY-NOTES.md` entry per change.
- **Motion:** GSAP + ScrollTrigger (`assets/vendor/`). Never put CSS `transition: transform` on elements
  GSAP animates; respect `prefers-reduced-motion`.

## Archived content
- **Islamic Finance section** — removed 2026-10-01, kept for possible return:
  branch `archive/islamic-finance` (full site before removal) and `_archive/islamic-finance/`
  (`RESTORE.md` explains exactly what was removed and how to put it back).

## Masters Class (DRAFT — owner reviewing since 2026-12-23, do NOT publish)
12 Dari PowerPoint lessons + overview deck, sent to the owner in chat. Generator (python-pptx, `engine.py`, `l00.py`, `l01_04.py`…)
is kept OUT of `main`: restore with `git checkout 966684a -- _masters` (commit on branch `claude/vibrant-hawking-e78l6p`).
Wait for the owner's approval/sample PPT before changing or uploading anything.
Since 2026-12-27 the Courses page has a "Masterclass — Coming soon..." teaser section (`#masterclass`, below Advanced) — only that.

## Improvement backlog
- Owner (2026-11-01): do NOT remind them of suggestions after each task any more.
- Parked idea — "Next class dates" on the Join page (if courses run in groups): not to be built now. Mention it ONLY
  when the owner explicitly asks what could make the website better, together with any other suggestions.
- Weekly market outlook = the owner's weekly bilingual .md files. Publish each one as an article: `cat="outlook"`,
  newest first, keep the owner's wording (incl. «دالر»), swap "[WHATSAPP CHANNEL LINK]" for the real channel (`wa` block),
  "comments" → Instagram/Facebook group, sources as a `links` block, hashtags left off the page.
  **NEVER mention "Forex TradeChi" or an edition number anywhere on the website** (owner, 2026-11-02) — not in the title,
  label/series chip, slug/URL, description, hashtags or body; drop such headers from the owner's file.
  First one (2026-11-02): `triple-central-bank-week-november-2026`.
Article topics the owner declined (2026-11-12) — don't write unless asked: demo vs. live account, how to keep a trading
journal, how to spot a forex scam.
Dropped by the owner 2026-10-30 — do NOT suggest again: beginner self-test quiz + certificate, visitor analytics,
setting up the email address (`info@forexschool.store` in the footer is still a placeholder).
Done: lesson pages (intro-only, full content archived — see README), Student Stories, more tools, WhatsApp contact,
Brokers section (profiles on hold), Services page (2026-10-30), Articles (2026-11-01: 6 evergreen; 2026-11-12: +4 —
support & resistance, stop-loss/take-profit & R:R, trading costs, gold for beginners; 2026-12-01: +4 — candlesticks,
trends & moving averages, interest rates & central banks, trading psychology (new `psychology` category); 2026-12-11: +4 — currency
pairs, order types, Fibonacci retracement, one-page trading plan; 2026-12-22: +1 — chart timeframes; 2026-12-25: +10 — weekend gaps, RSI, chart patterns, breakouts/fakeouts, NFP,
risk-on/risk-off, drawdown maths, overtrading, lot sizes, backtesting),
Podcast Episode 1 (2026-11-01).

## Podcast — STANDING INSTRUCTIONS (owner, 2026-11-01): every new episode = exactly the Episode 1 package
Full step-by-step + scripts: `_podcast/production/README.md` (synth.py, assemble.py, design.html, render.js,
bars.py, mkvideo3.sh). Episode data: `_podcast/episodes.py` → `python build-podcast.py` (before build-fa). Media: `assets/podcast/`.
For each new recording the owner sends: the **title comes from the file name**; Claude writes the subtitle + English title/subtitle
itself (owner, 2026-11-30). Dari letters in uploaded file names arrive as underscores — if so, ask the owner to type the titles.
1. **Audio**: voice chain (highpass 75 Hz, light afftdn, EQ −2.5 dB@200 Hz / +2.5 dB@3.2 kHz / +2 dB shelf@9 kHz, de-esser,
   compressor 3:1, long pauses trimmed to ~0.6 s) + the SAME original jingle (synth.py: 112 BPM, Am–F–C–G) as intro/outro.
2. **Website MP3**: −16 LUFS, **96 kbps joint stereo**, cover + ID3 tags → `assets/podcast/forex-school-podcast-eNN.mp3`,
   1400² cover JPG, new dict in `episodes.py` (newest first), build-podcast → build-fa → build-geo, PR + merge, DEPLOY-NOTES.
3. **Artwork** (design.html, same layout): 3000² episode cover, 1080² Instagram image, **1080×1920 Reel cover** (render-rc.js,
   static bars, fits the 3:4 grid crop), 1080² + 1080×1920 video backgrounds.
   Episode number in the ring («قسمت دوم», …), Dari title with one key word highlighted, English title, host photo.
4. **Social video** (−14 LUFS, `mkvideo3.sh`, CRF 24, 20 fps, AAC 128 kbps — scrolling orange level-bars, NOT the raw
   waveform; owner wants SMALL files with no visible quality loss): the full episode 1:1 (≈ 1.7 MB/min; E01 was 30.8 MB).
   Then embed the 1080² Instagram image as the MP4's cover thumbnail (`-map 0 -map 1 -c copy -disposition:v:1 attached_pic`).
   Deliver per episode: MP4 + 1080² Instagram image + 1080×1920 Reel cover.
   **NO teasers** for future episodes (owner, 2026-11-02) — E01 had a Reel + square teaser, don't make them again.
5. **Deliver** the files in the chat with SendUserFile `display: "render"` (owner: "in the chat, not in the outputs").
6. **Always give a ready-to-paste caption + hashtags** (Dari first, short English line optional) for Instagram and the
   Facebook group — hook question/title, 1–2 lines on what the episode covers, "listen on forexschool.store (link in bio)",
   then hashtags, e.g. #فارکس #مکتب_فارکس #پادکست #ترید #معامله_گری #مدیریت_ریسک #افغانستان #forex #trading
   plus 2–4 topic-specific tags. Template in `_podcast/production/README.md`.
Episodes so far: E01 (2026-11-01) «چرا اکثر معامله‌گران تازه‌کار ضرر می‌کنند؟» — سه علت اصلی ضرر‌ده بودن تریدرهای تازه‌کار.
  E02 (2026-11-13) «قانون ریسک ۱ تا ۲ درصد» — چرا این قانون نجات‌دهنده هست (6:57; cover badge «٪»; title split «قانون ریسک» / «۱ تا ۲ درصد»).
  E03–E06 (2026-11-30): «قمارباز در برابر تریدر» (badge VS), «چرا به جفت ارز پوند-دالر کیبل می‌گویند؟» (£, title 72px),
  «دالر آمریکا و لقب گرین بک» ($), «فرانک سوئیس و لقب پناهگاه امن» (CHF). Mastering note: after assemble.py the mix needs
  volume −2.2 dB (social) / −4.5 dB (podcast) before the limiter to hit −14 / −16 LUFS.
Brand: navy #060C17, orange #FA9939, Vazirmatn/Jakarta fonts, host photo assets/img/founder.jpg (480², keep it small).
Note: speech-to-text models can't be downloaded here (HuggingFace blocked), so ask the owner for the title/topic.
