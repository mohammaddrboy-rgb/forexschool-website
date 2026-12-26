#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build books.html (the "Books" page, linked from the footer under Resources) from _books/books.py.

Each book is a card: cover, title and author, chips (main focus, level, pages, year), an introduction,
a short summary and a download button for the book file (or a link to its official page).
While the list is empty the page shows a "coming soon" box. The page shell is copied from courses.html.

Run after editing _books/books.py (or the nav/footer), BEFORE build-fa.py:

    python build-books.py && python build-fa.py && python build-geo.py
"""
import io, os, re, sys, html

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "_books"))
import books as B  # noqa: E402

FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
WA = "https://whatsapp.com/channel/0029VbE6hC2HwXb6TT8JoV2N"

def read(p): return io.open(p, encoding="utf-8").read()
def write(p, s): io.open(p, "w", encoding="utf-8").write(s)
def fa(s): return str(s).translate(FA_DIGITS)
def bi(pair):
    if isinstance(pair, str):
        pair = (pair, pair)
    return '<span class="lang-en">%s</span><span class="lang-fa">%s</span>' % pair

DL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4h2v8.2l3.3-3.3 1.4 1.4L12 16l-5.7-5.7 1.4-1.4 3.3 3.3zM5 18h14v2H5z"/></svg>'

def tile(b):
    cat = B.CATEGORIES[b["cat"]]
    return """
          <a class="bk3-tile" href="#%(id)s" data-cat="%(cat)s">
            <span class="bk3-cover"><img src="%(cover)s" alt="%(alt)s" loading="lazy"></span>
            <span class="bk3-info">
              <span class="bk3-chip">%(catn)s</span>
              <span class="bk3-title">%(title)s</span>
              <span class="bk3-author">%(author)s</span>
              <span class="bk3-teaser">%(teaser)s</span>
              <span class="bk3-more">%(more)s</span>
            </span>
          </a>""" % {"id": b["id"], "cat": b["cat"], "cover": b["cover"],
                     "alt": html.escape("%s — %s" % (b["title"][0], b["author"][0])),
                     "catn": bi(cat), "title": bi(b["title"]), "author": bi(b.get("author_short", b["author"])),
                     "teaser": bi(b["teaser"]), "more": bi(("Read the introduction & summary →", "معرفی و خلاصهٔ کتاب ←"))}

def detail(b, prev, nxt):
    def nav(x, dirn):
        if not x:
            return "<span></span>"
        lab = {"prev": ("← Previous book", "→ کتاب قبلی"), "next": ("Next book →", "کتاب بعدی ←")}[dirn]
        return '<a class="bk3-nav-%s" href="#%s"><small>%s</small><b>%s</b></a>' % (dirn, x["id"], bi(lab), bi(x["title"]))
    return """
      <section class="bk3-detail" id="book-%(id)s" data-book="%(id)s" data-title-en="%(ten)s" data-title-fa="%(tfa)s">
        <a class="bk3-back" href="#all">%(back)s</a>%(card)s
        <nav class="bk3-nav" aria-label="Book navigation">%(prev)s%(next)s</nav>
      </section>""" % {"id": b["id"], "ten": html.escape(re.sub("<[^>]+>", "", b["title"][0]) + " | Forex School"),
                       "tfa": html.escape(re.sub("<[^>]+>", "", b["title"][1]) + " | مکتب فارکس"),
                       "back": bi(("← All books", "→ همهٔ کتاب‌ها")), "card": book_card(b),
                       "prev": nav(prev, "prev"), "next": nav(nxt, "next")}

def book_card(b):
    chips = ['<span class="chip-lite bk2-focus">%s</span>' % bi(b["focus"])]
    if b.get("level"):
        chips.append('<span class="chip-lite">%s</span>' % bi(b["level"]))
    if b.get("pages"):
        chips.append('<span class="chip-lite">%s</span>' % bi(("%s pages" % b["pages"], "%s صفحه" % fa(b["pages"]))))
    if b.get("year"):
        chips.append('<span class="chip-lite">%s</span>' % bi((b["year"], fa(b["year"]))))
    summary = "".join("<p>%s</p>" % bi(p) for p in b["summary"])
    if b.get("file"):
        meta = ""
        if b.get("size") or b.get("lang"):
            en = " · ".join(x for x in [b.get("lang", ("", ""))[0], b.get("size", "")] if x)
            f = " · ".join(x for x in [b.get("lang", ("", ""))[1], fa(b.get("size", "")).replace(".", "٫").replace("MB", "مگابایت")] if x)
            meta = ' <span class="bk2-meta">(%s)</span>' % bi((en, f))
        action = ('<a class="btn btn-gold bk2-dl" href="%s" download>%s<span>%s</span>%s</a>'
                  % (b["file"], DL_ICON, bi(("Download the book", "دانلود کتاب")), meta))
    elif b.get("link"):
        action = ('<a class="btn btn-outline bk2-dl" href="%s" target="_blank" rel="noopener">%s <span aria-hidden="true">↗</span></a>'
                  % (html.escape(b["link"]), bi(("Official page", "صفحهٔ رسمی کتاب"))))
    else:
        action = ""
    if b.get("note"):   # e.g. why there is no download, where to get the book
        action += '<p class="bk2-note"><span aria-hidden="true">📖</span> %s</p>' % bi(b["note"])
    extra = ""
    if b.get("details"):   # quick facts table: [(label pair, value pair)]
        extra += '<h3 class="bk2-h">%s</h3><dl class="bk2-facts">%s</dl>' % (
            bi(("The book at a glance", "کتاب در یک نگاه")),
            "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (bi(k), bi(v)) for k, v in b["details"]))
    if b.get("ideas"):     # [(title pair or None, [pairs])] — one or more lists
        for t, items in b["ideas"]:
            extra += '<h3 class="bk2-h">%s</h3><div class="prose"><ul class="check">%s</ul></div>' % (
                bi(t), "".join("<li>%s</li>" % bi(i) for i in items))
    if b.get("for_whom"):
        extra += '<h3 class="bk2-h">%s</h3><p>%s</p>' % (bi(("Who should read it", "این کتاب برای چه کسی است")), bi(b["for_whom"]))
    if b.get("tip"):
        extra += '<div class="bk2-tip"><h3 class="bk2-h">%s</h3><p>%s</p></div>' % (bi(("Put it into practice", "از خواندن تا اجرا")), bi(b["tip"]))
    return """
        <article class="card bk2-book" id="%(id)s">
          <div class="bk2-cover"><img src="%(cover)s" alt="%(alt)s" loading="lazy"></div>
          <div class="bk2-body">
            <h2 class="bk2-title">%(title)s</h2>
            <p class="bk2-author">%(by)s</p>
            <div class="bk2-chips">%(chips)s</div>
            <h3 class="bk2-h">%(intro_t)s</h3>
            <p>%(intro)s</p>
            <h3 class="bk2-h">%(sum_t)s</h3>
            <div class="bk2-summary">%(summary)s</div>%(extra)s
            <div class="bk2-actions">%(action)s</div>
          </div>
        </article>""" % {
        "id": b["id"], "cover": b["cover"], "alt": html.escape("%s — %s" % (b["title"][0], b["author"][0])),
        "title": bi(b["title"]), "by": bi(("by " + b["author"][0], "نویسنده: " + b["author"][1])),
        "chips": "".join(chips), "intro_t": bi(("About the book", "معرفی کتاب")), "intro": bi(b["intro"]),
        "sum_t": bi(("Summary", "خلاصهٔ کتاب")), "summary": summary, "extra": extra, "action": action,
    }

BOOKS_JS = r"""
(function () {
  var root = document.getElementById('bk3'); if (!root) return;
  root.classList.add('bk3-js');
  var fa = document.documentElement.lang === 'fa', baseTitle = document.title;
  var details = root.querySelectorAll('.bk3-detail'), last = null;
  function show() {
    var id = decodeURIComponent(location.hash.slice(1)), open = null;
    details.forEach(function (d) { var on = d.getAttribute('data-book') === id; d.classList.toggle('is-open', on); if (on) open = d; });
    root.classList.toggle('bk3-reading', !!open);
    if (open) {
      document.title = open.getAttribute(fa ? 'data-title-fa' : 'data-title-en');
      if (window.gsap) gsap.set(open.querySelectorAll('.card, .prose > *'), { opacity: 1, y: 0 });
    } else {
      document.title = baseTitle;
    }
    if (window.ScrollTrigger) ScrollTrigger.refresh();
    var target = open || (id === 'all' ? root : (last && root.querySelector('.bk3-tile[href="#' + last + '"]')));
    last = open ? open.getAttribute('data-book') : null;
    if (target) { jump(target); requestAnimationFrame(function () { jump(target); }); setTimeout(function () { jump(target); }, 250); }
  }
  function jump(el) {   // instant (not smooth) so it lands at the top of the book on every phone
    var nav = document.querySelector('.nav'), off = (nav ? nav.getBoundingClientRect().bottom : 70) + 12;
    window.scrollTo({ top: Math.max(0, el.getBoundingClientRect().top + window.pageYOffset - off), behavior: 'instant' });
  }
  root.querySelectorAll('.bk3-filter').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-f');
      root.querySelectorAll('.bk3-filter').forEach(function (x) { x.classList.toggle('is-on', x === b); });
      root.querySelectorAll('.bk3-tile').forEach(function (t) { t.hidden = !(f === 'all' || t.getAttribute('data-cat') === f); });
    });
  });
  window.addEventListener('hashchange', show);
  show();
})();
"""

def build():
    src = read("courses.html")
    head_end = src.index('<div class="nav-backdrop"></div>\n') + len('<div class="nav-backdrop"></div>\n')
    foot_start = src.index('  <!-- Disclaimer band -->')
    top, bottom = src[:head_end], src[foot_start:]

    top = top.replace('data-title-en="Courses | Forex School"', 'data-title-en="Trading Books | Forex School"')
    top = top.replace('data-title-fa="درس‌ها | مکتب فارکس"', 'data-title-fa="کتاب‌های معامله‌گری | مکتب فارکس"')
    top = re.sub(r"<title>.*?</title>", "<title>Trading Books | Forex School</title>", top, count=1)
    desc = "Trading books recommended by Forex School — an introduction to each book and its author, a summary, key lessons and how to put them into practice. In Dari and English."
    top = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, top, count=1)
    top = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + "Trading Books | Forex School", top, count=1)
    top = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + "Trading books with an introduction, summary and key lessons", top, count=1)
    top = top.replace("https://forexschool.store/courses.html", "https://forexschool.store/books.html")
    top = re.sub(r'  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", top)
    top = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', "", top, flags=re.S)
    top = top.replace('<a href="/courses.html" class="active">', '<a href="/courses.html">')
    top = top.replace('<a href="/books.html">', '<a href="/books.html" class="active">', 1)   # Books is in the main menu (2026-12-27)
    bottom = re.sub(r'  <script src="/assets/js/lessons\.js[^"]*" defer></script>\n', "", bottom)
    bottom = bottom.replace("Join the WhatsApp channel to get the lessons", "Join the Forex School WhatsApp channel")
    bottom = bottom.replace("برای دریافت درس‌ها به کانال واتساپ بپیوند", "به کانال واتساپ مکتب فارکس بپیوندید")

    n = len(B.BOOKS)
    seen = set()
    for b in B.BOOKS:
        assert b["id"] not in seen, b["id"]; seen.add(b["id"])
        for k in ("title", "author", "focus", "cover", "intro", "summary", "cat", "teaser"):
            assert b.get(k), (b["id"], "missing " + k)
    if n:
        used = [c for c in B.CATEGORIES if any(b["cat"] == c for b in B.BOOKS)]
        chips = '<button type="button" class="bk3-filter is-on" data-f="all">%s <span>%s</span></button>' % (
            bi(("All books", "همهٔ کتاب‌ها")), bi((str(n), fa(n))))
        for c in used:
            k = sum(1 for b in B.BOOKS if b["cat"] == c)
            chips += '<button type="button" class="bk3-filter" data-f="%s">%s <span>%s</span></button>' % (c, bi(B.CATEGORIES[c]), bi((str(k), fa(k))))
        bs = B.BOOKS
        listing = """
      <div class="bk3" id="bk3">
        <div class="bk3-overview" id="all">
          <div class="bk3-filters" role="toolbar" aria-label="Filter books">%s</div>
          <div class="bk3-grid">%s
          </div>
        </div>
        <div class="bk3-details">%s
        </div>
      </div>
      <script>%s</script>""" % (chips, "".join(tile(b) for b in bs),
                                 "".join(detail(b, bs[i - 1] if i else None, bs[i + 1] if i + 1 < len(bs) else None) for i, b in enumerate(bs)),
                                 BOOKS_JS)
    else:
        listing = """
      <div class="empty-state">
        <span class="empty-ic" aria-hidden="true">📚</span>
        <h2>%s</h2>
        <p>%s</p>
        <a class="btn btn-gold" href="%s" target="_blank" rel="noopener">%s</a>
      </div>""" % (bi(("The first books are on their way", "نخستین کتاب‌ها در راه است")),
                   bi(("Here we will introduce the trading books we recommend — what each book focuses on and who wrote it, a short summary, and a link to download it. Join our WhatsApp channel to hear when the first books are added.",
                       "در اینجا کتاب‌های معامله‌گری پیشنهادی ما را معرفی می‌کنیم — موضوع اصلی هر کتاب و نویسندهٔ آن، خلاصه‌ای کوتاه و لینک دانلود. به کانال واتساپ ما بپیوندید تا از افزوده شدن نخستین کتاب‌ها باخبر شوید.")),
                   WA, bi(("Follow on WhatsApp", "دنبال کردن در واتساپ")))

    body = """
  <section class="page-head">
    <div class="container">
      <h1>%(h1)s</h1>
      <p>%(intro)s</p>
    </div>
  </section>

  <section class="section">
    <div class="container bk2-wrap">%(listing)s
    </div>
  </section>

""" % {
        "h1": bi(('Trading <span class="accent">Books</span>', 'کتاب‌های <span class="accent">معامله‌گری</span>')),
        "intro": bi(("Good books shorten the learning curve. Browse the trading books we recommend, then tap a book to read its introduction, summary, key lessons and how to put them into practice.",
                     "کتاب‌های خوب مسیر یادگیری را کوتاه‌تر می‌کنند. کتاب‌های معامله‌گری پیشنهادی ما را ببینید و روی هر کتاب بزنید تا معرفی، خلاصه، درس‌های کلیدی و راه به کار بستن آن را بخوانید.")),
        "listing": listing,
    }
    write("books.html", top + body + bottom)
    print("Built books.html with %d book(s)%s." % (n, "" if n else ' ("coming soon" box shown)'))

if __name__ == "__main__":
    build()
