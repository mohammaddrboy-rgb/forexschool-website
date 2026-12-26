# -*- coding: utf-8 -*-
"""Trading books for books.html (built by build-books.py). Text pairs are (English, Dari). Newest first.

Owner (2026-12-26): every book = title, author, intro, summary + any useful extras, in English AND Dari.
If the list is empty the page shows a "coming soon" box.

To add a book:
  1. Put the book file in assets/books/ (e.g. assets/books/trading-in-the-zone.pdf) and its cover image
     (portrait JPG, about 600x900) as assets/books/trading-in-the-zone.jpg.
  2. Copy the template below into BOOKS, fill it in, then run:
         python build-books.py && python build-fa.py && python build-geo.py
  Only publish books Forex School is allowed to share (public domain, the author's permission, or our own).
  If a book can't be shared as a file, leave `file` empty and set `link` to the official page instead.

Template:

dict(
    id="trading-in-the-zone",                 # used for the direct link /books.html#trading-in-the-zone
    title=("Trading in the Zone", "معامله در منطقه"),
    author=("Mark Douglas", "مارک داگلاس"),
    year="2000",                              # optional
    level=("Beginner–intermediate", "مبتدی تا متوسط"),   # optional
    pages="216",                              # optional
    focus=("Trading psychology", "روانشناسی معامله"),   # main focus — shown as a chip
    cover="/assets/books/trading-in-the-zone.jpg",
    intro=("One short paragraph introducing the book: what it is about, who the author is, who it is for.",
           "یک پاراگراف کوتاه برای معرفی کتاب: موضوع اصلی، نویسنده و اینکه برای چه کسی مناسب است."),
    summary=[                                 # a couple of paragraphs
        ("First summary paragraph…", "پاراگراف اول خلاصه…"),
        ("Second summary paragraph…", "پاراگراف دوم خلاصه…"),
    ],
    file="/assets/books/trading-in-the-zone.pdf",   # download (leave "" if not shared as a file)
    size="2.4 MB",                                  # shown on the download button (optional)
    lang=("English", "انگلیسی"),                    # language of the book file (optional)
    link="",                                        # optional official page (used when there is no file)
    # optional extras (owner, 2026-12-26: include any useful info):
    details=[(("Full title", "عنوان کامل"), ("…", "…"))],          # "at a glance" facts
    ideas=[(("Key lessons", "درس‌های کلیدی"), [("…", "…")])],      # one or more checklists
    for_whom=("Who should read it…", "…"),
    tip=("How to put it into practice (link to our courses)…", "…"),
    note=("Why there is no download / where to get it…", "…"),
),
"""

BOOKS = [
# ---------------------------------------------------------------------------------------------
dict(
    id="trading-in-the-zone",
    title=("Trading in the Zone", "معامله‌گری در منطقه"),
    author=("Mark Douglas", "مارک داگلاس"),
    year="2000",
    level=("All levels", "همهٔ سطح‌ها"),
    focus=("Trading psychology", "روان‌شناسی معامله‌گری"),
    cover="/assets/books/trading-in-the-zone.jpg",
    intro=("Trading in the Zone — full title <em>Trading in the Zone: Master the Market with Confidence, Discipline and a Winning Attitude</em> — is one of the most widely read books on trading psychology. "
           "Its author, Mark Douglas (1948–2015), was an American trader who lost heavily in his early years and then spent decades coaching traders, including at large trading firms. "
           "The book has no indicators or strategies: it explains why most traders who already know a good method still lose — and how to think so that you can follow your rules consistently.",
           "«معامله‌گری در منطقه» یکی از پرخواننده‌ترین کتاب‌ها در روان‌شناسی معامله‌گری است. "
           "نویسندهٔ آن، مارک داگلاس (۱۹۴۸–۲۰۱۵)، معامله‌گری آمریکایی بود که در سال‌های نخست ضررهای سنگینی کرد و سپس ده‌ها سال به معامله‌گران — از جمله در شرکت‌های بزرگ معاملاتی — آموزش داد. "
           "این کتاب هیچ اندیکاتور یا استراتژی‌ای ندارد: توضیح می‌دهد چرا بیشتر معامله‌گرانی که یک روش خوب را می‌شناسند باز هم ضرر می‌کنند — و چگونه فکر کنیم تا بتوانیم پیوسته به قوانین خود پایبند بمانیم."),
    details=[
        (("Full title", "عنوان کامل"), ("Trading in the Zone: Master the Market with Confidence, Discipline and a Winning Attitude", "<bdi>Trading in the Zone: Master the Market with Confidence, Discipline and a Winning Attitude</bdi>")),
        (("First published", "نخستین چاپ"), ("2000, New York Institute of Finance", "۲۰۰۰، انستیتوی مالی نیویورک")),
        (("Main topic", "موضوع اصلی"), ("Mindset, discipline, thinking in probabilities", "ذهنیت، انضباط، تفکر احتمالاتی")),
        (("Length", "حجم"), ("About 220 pages · 11 chapters", "حدود ۲۲۰ صفحه · ۱۱ فصل")),
        (("Also by the author", "کتاب دیگر نویسنده"), ("The Disciplined Trader (1990)", "«معامله‌گر منضبط» — ۱۹۹۰")),
        (("Reading time", "زمان مطالعه"), ("About 2–3 weeks at one chapter every two days", "حدود ۲ تا ۳ هفته با خواندن یک فصل در هر دو روز")),
    ],
    summary=[
        ("Douglas starts with a simple observation: the market gives every trader the same information, yet a small group wins consistently while most lose. The difference, he argues, is not better analysis but a different state of mind. "
         "Most traders try to be right about every trade. Because no one can know what will happen next, each loss feels like a personal mistake, which creates fear — fear of losing, of missing out, of leaving money on the table. "
         "That fear leads to hesitation, moving stop-losses, closing winners too early and revenge trading.",
         "داگلاس با یک مشاهدهٔ ساده آغاز می‌کند: بازار به همهٔ معامله‌گران اطلاعات یکسانی می‌دهد، اما گروهی کوچک پیوسته برنده‌اند و بیشتر افراد ضرر می‌کنند. به باور او، تفاوت در تحلیل بهتر نیست، بلکه در حالت ذهنی متفاوت است. "
         "بیشتر معامله‌گران می‌خواهند در هر معامله حق با آن‌ها باشد. چون هیچ‌کس نمی‌داند بعداً چه می‌شود، هر ضرر مانند یک اشتباه شخصی احساس می‌شود و این ترس می‌سازد — ترس از باختن، از جا ماندن، از دست دادن سود. "
         "همین ترس به تردید، جابه‌جا کردن حد ضرر، بستن زودهنگام معاملات سودده و معاملهٔ انتقامی منجر می‌شود."),
        ("The heart of the book is thinking in probabilities. Douglas compares a good trader to a casino: the casino does not know the result of the next spin, and does not care, because it knows its small edge pays off over many spins. "
         "In the same way, a trading edge only tells you that one outcome is more likely than another. Wins and losses arrive in a random order, so the result of any single trade means very little — only the result of a large series of trades matters.",
         "قلب کتاب، تفکر احتمالاتی است. داگلاس معامله‌گر خوب را با یک کازینو مقایسه می‌کند: کازینو نتیجهٔ دور بعد را نمی‌داند و برایش مهم هم نیست، چون می‌داند برتری کوچکش در تعداد زیادی دور سود می‌دهد. "
         "به همین شکل، لبهٔ معاملاتی فقط می‌گوید یک نتیجه از نتیجهٔ دیگر محتمل‌تر است. بردها و باخت‌ها با ترتیبی تصادفی می‌آیند، پس نتیجهٔ یک معاملهٔ تکی معنای چندانی ندارد — فقط نتیجهٔ یک سری بزرگ از معاملات مهم است."),
        ("When a trader truly accepts this — and accepts the risk of each trade before entering — losses stop hurting emotionally, and the mind becomes free to see what the market is offering. Douglas calls this carefree but disciplined state \"the zone\". "
         "The final chapters explain how beliefs are formed and how to replace old, fearful beliefs with new ones through practice. The book ends with a concrete exercise: take the next 20 trades of one clearly defined setup exactly by the rules, with the risk defined in advance, and judge only the result of the whole sample.",
         "وقتی معامله‌گر واقعاً این را بپذیرد — و ریسک هر معامله را پیش از ورود قبول کند — ضرر دیگر از نظر احساسی آزارش نمی‌دهد و ذهن آزاد می‌شود تا آنچه بازار عرضه می‌کند را ببیند. داگلاس این حالت آرام اما منضبط را «منطقه» می‌نامد. "
         "فصل‌های پایانی توضیح می‌دهند باورها چگونه شکل می‌گیرند و چگونه می‌توان با تمرین، باورهای کهنه و ترس‌آلود را با باورهای تازه جایگزین کرد. کتاب با یک تمرین عملی تمام می‌شود: ۲۰ معاملهٔ بعدی یک الگوی دقیقاً تعریف‌شده را کاملاً طبق قوانین و با ریسک از پیش تعیین‌شده بگیرید و فقط نتیجهٔ کل این نمونه را بسنجید."),
    ],
    ideas=[
        (("The five fundamental truths about the market", "پنج حقیقت بنیادین دربارهٔ بازار"), [
            ("Anything can happen.", "هر اتفاقی ممکن است بیفتد."),
            ("You don't need to know what will happen next to make money.", "برای سود کردن لازم نیست بدانید بعداً چه اتفاقی می‌افتد."),
            ("Wins and losses are randomly distributed for any edge.", "بردها و باخت‌ها در هر لبهٔ معاملاتی به‌صورت تصادفی پخش می‌شوند."),
            ("An edge is only a higher probability of one thing happening over another.", "لبهٔ معاملاتی فقط یعنی احتمال بیشتر یک نتیجه نسبت به نتیجهٔ دیگر."),
            ("Every moment in the market is unique.", "هر لحظه در بازار منحصربه‌فرد است."),
        ]),
        (("The seven principles of consistency", "هفت اصل ثبات در معامله‌گری"), [
            ("Identify your edges objectively — with clear rules.", "لبهٔ معاملاتی خود را عینی و با قوانین روشن تعریف کنید."),
            ("Define the risk of every trade in advance.", "ریسک هر معامله را از پیش تعیین کنید."),
            ("Completely accept that risk — or be ready to let the trade go.", "این ریسک را کاملاً بپذیرید — یا آماده باشید از معامله بگذرید."),
            ("Act on your edges without hesitation.", "بدون تردید بر اساس لبهٔ خود عمل کنید."),
            ("Take profits as the market makes them available.", "وقتی بازار سود را در دسترس می‌گذارد، آن را بردارید."),
            ("Keep watching yourself for mistakes.", "پیوسته مراقب اشتباهات خود باشید."),
            ("Understand why these principles matter — and never break them.", "بفهمید چرا این اصول مهم‌اند — و هرگز آن‌ها را زیر پا نگذارید."),
        ]),
    ],
    for_whom=("Every trader who already has a method but struggles to follow it: if you move your stop-loss, hesitate before entries, close winners too early or trade to win back a loss, this book is for you. "
              "Complete beginners will get more out of it after learning the basics of analysis and risk management (our Basic course, lessons 1–5).",
              "هر معامله‌گری که روشی دارد اما در اجرای آن مشکل دارد: اگر حد ضرر را جابه‌جا می‌کنید، پیش از ورود تردید دارید، معاملات سودده را زود می‌بندید یا برای پس گرفتن ضرر معامله می‌کنید، این کتاب برای شماست. "
              "تازه‌کاران کامل پس از آموختن مبانی تحلیل و مدیریت ریسک (دورهٔ مقدماتی ما، درس‌های ۱ تا ۵) بهرهٔ بیشتری از آن می‌برند."),
    tip=("Do the book's 20-trade exercise on a demo account: choose one setup, write its rules on one page, risk the same 1% on every trade, and record all 20 trades in your journal without skipping any. "
         "Judge yourself on how well you followed the rules — not on whether each trade won. It is the same idea we teach in the Advanced course (trading psychology and the trading plan).",
         "تمرین ۲۰ معامله‌ای کتاب را در حساب دمو انجام دهید: یک الگو انتخاب کنید، قوانین آن را روی یک صفحه بنویسید، در هر معامله همان ۱٪ را ریسک کنید و هر ۲۰ معامله را بدون رد کردن حتی یکی در ژورنال ثبت کنید. "
         "خود را بر اساس میزان پایبندی به قوانین بسنجید — نه بر اساس برد یا باخت هر معامله. این همان ایده‌ای است که در دورهٔ پیشرفته (روان‌شناسی معامله‌گری و برنامهٔ معاملاتی) آموزش می‌دهیم."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available from bookshops and online stores in English, and Persian translations are also published.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است و ترجمه‌های فارسی آن نیز چاپ شده‌اند."),
),
]
