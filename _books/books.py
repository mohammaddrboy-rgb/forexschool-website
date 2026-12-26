# -*- coding: utf-8 -*-
"""Trading books for books.html (built by build-books.py). Text pairs are (English, Dari). Newest first.

Page layout (owner, 2026-12-26): an overview grid of all books with category filters; tapping a book opens its full
introduction (books.html#<id>). Every book needs `cat` (see CATEGORIES) and a one-sentence `teaser`.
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
    cat="psychology",                         # one of CATEGORIES (filter buttons on the overview)
    teaser=("One sentence for the overview tile.", "یک جمله برای کارت کتاب در فهرست."),
    # author_short=("…", "…"),                # optional shorter author line for the overview tile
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

# Categories for the filter buttons on the overview (only categories that have books are shown).
CATEGORIES = {
    "psychology": ("Trading psychology", "روان‌شناسی معامله‌گری"),
    "technical": ("Technical analysis", "تحلیل تکنیکال"),
    "risk": ("Risk & money management", "مدیریت ریسک و سرمایه"),
    "fundamental": ("Fundamentals & macro", "تحلیل بنیادی و اقتصاد کلان"),
    "strategy": ("Strategy & systems", "استراتژی و سیستم معاملاتی"),
    "history": ("Market history & legends", "تاریخ بازار و اسطوره‌ها"),
}

BOOKS = [
# ---------------------------------------------------------------------------------------------
dict(
    id="the-god-of-trading-honma",
    cat="technical",
    teaser=("The life and rules of Munehisa Honma, the Japanese rice trader behind the candlestick chart and the Sakata five methods.",
            "زندگی و قوانین مونه‌هیسا هونما، معامله‌گر برنج ژاپنی و پدید آورندهٔ نمودار کندل و پنج روش ساکاتا."),
    title=("The God of Trading: Honma", "خدای معامله‌گری: هونما"),
    author=("Lee Hyung-do — from the writings of Munehisa Honma", "لی هیونگ‌دو — بر پایهٔ نوشته‌های مونه‌هیسا هونما"),
    author_short=("Lee Hyung-do", "لی هیونگ‌دو"),
    year="2008",
    pages="335",
    level=("Beginner–intermediate", "مبتدی تا متوسط"),
    focus=("Candlesticks & market psychology", "کندل‌ها و روان‌شناسی بازار"),
    cover="/assets/books/the-god-of-trading-honma.jpg",
    intro=("The God of Trading: Honma (Korean title <em>거래의 신, 혼마</em>) tells the story and the trading wisdom of Munehisa Honma, the 18th-century Japanese rice merchant from Sakata who is traditionally credited with inventing the candlestick chart. "
           "The Korean author and translator Lee Hyung-do compiled and explained Honma's own writings and added the background of his life, so the book is part biography and part trading manual. "
           "It is the story behind the candles every forex trader looks at today — and a reminder that the psychology of the market has not changed in 250 years.",
           "کتاب «خدای معامله‌گری: هونما» داستان زندگی و حکمت معاملاتی مونه‌هیسا هونما را روایت می‌کند — بازرگان برنج ژاپنی در سدهٔ هجدهم از شهر ساکاتا که به‌طور سنتی او را مخترع نمودار کندل می‌دانند. "
           "نویسنده و مترجم کره‌ای، لی هیونگ‌دو، نوشته‌های خود هونما را گردآوری و شرح داده و پیشینهٔ زندگی او را به آن افزوده است؛ بنابراین کتاب بخشی زندگی‌نامه و بخشی راهنمای معامله‌گری است. "
           "این داستانِ پشت کندل‌هایی است که امروز هر معامله‌گر فارکس به آن‌ها نگاه می‌کند — و یادآوری این‌که روان‌شناسی بازار در ۲۵۰ سال گذشته تغییری نکرده است."),
    details=[
        (("Original title", "عنوان اصلی"), ("거래의 신, 혼마 (Korean)", "<bdi>거래의 신, 혼마</bdi> (کره‌ای)")),
        (("Subtitle", "زیرعنوان"), ("The founder of candlestick charts and the Sakata method", "بنیان‌گذار نمودار کندل و روش ساکاتا")),
        (("Published", "ناشر و سال"), ("Iremedia, Seoul — 2008 (revised edition; also as an e-book)", "ایره‌مدیا، سئول — ۲۰۰۸ (ویرایش بازنگری‌شده؛ نسخهٔ الکترونیکی هم دارد)")),
        (("Length", "حجم"), ("335 pages", "۳۳۵ صفحه")),
        (("Who was Honma?", "هونما که بود؟"), ("Munehisa Honma (18th century), rice trader at the Dojima exchange in Osaka", "مونه‌هیسا هونما (سدهٔ هجدهم)، معامله‌گر برنج در بازار دوجیمای اوساکا")),
        (("Language", "زبان"), ("Korean", "کره‌ای")),
    ],
    summary=[
        ("The first part of the book takes you to Japan in the 1700s. Rice was the country's money, and in Osaka the Dojima rice exchange traded not only real rice but also contracts for future rice — one of the first organised futures markets in the world. "
         "Honma, the son of a wealthy merchant family in Sakata, studied this market for years: he recorded prices day after day, followed the weather and harvests, and is said to have used a chain of messengers to bring prices from Osaka faster than anyone else. "
         "He became so rich that a folk song of the time said no one could match the Honma family.",
         "بخش نخست کتاب شما را به ژاپن سدهٔ هجدهم می‌برد. برنج پول آن کشور بود و در اوساکا بازار برنج دوجیما نه‌تنها برنج واقعی، بلکه قراردادهای برنج آینده را هم معامله می‌کرد — یکی از نخستین بازارهای آتی سازمان‌یافته در جهان. "
         "هونما، فرزند یک خانوادهٔ ثروتمند بازرگان در ساکاتا، سال‌ها این بازار را مطالعه کرد: قیمت‌ها را روز به روز ثبت می‌کرد، آب‌وهوا و برداشت محصول را دنبال می‌کرد و گفته می‌شود با زنجیره‌ای از پیک‌ها قیمت‌های اوساکا را زودتر از همه به دست می‌آورد. "
         "او چنان ثروتمند شد که در ترانه‌ای مردمی آن زمان گفته می‌شد هیچ‌کس به پای خانوادهٔ هونما نمی‌رسد."),
        ("The heart of the book is Honma's method. By drawing each day's open, high, low and close as a candle, he could see the emotions of buyers and sellers — joy, fear, hope and doubt — in a single picture. "
         "From these candles he built the \"Sakata five methods\" (in Korea called the Sakata strategy): five groups of three-part patterns that show tops, bottoms, strong trends and pauses. "
         "The author stresses that memorising the shapes is not enough: you must understand which crowd behaviour creates each pattern and why it often leads to the next move.",
         "قلب کتاب، روش هونماست. او با کشیدن قیمت باز شدن، بالاترین، پایین‌ترین و بسته شدن هر روز به شکل یک کندل، احساسات خریداران و فروشندگان — شادی، ترس، امید و تردید — را در یک تصویر می‌دید. "
         "او از این کندل‌ها «پنج روش ساکاتا» را ساخت: پنج گروه الگوی سه‌بخشی که سقف‌ها، کف‌ها، روندهای قوی و توقف‌ها را نشان می‌دهند. "
         "نویسنده تأکید می‌کند که حفظ کردن شکل‌ها کافی نیست: باید بفهمید کدام رفتار جمعی هر الگو را می‌سازد و چرا اغلب به حرکت بعدی می‌انجامد."),
        ("The last part presents Honma's own rules — 58 short lessons on patience, timing and self-control, preserved in his secret notes (\"Honma's vision\"). "
         "Again and again he warns against greed and haste: wait for the right moment, don't chase a market that has already run, admit a mistake quickly, and know that sometimes the best position is to stay out and rest. "
         "The book closes with the idea that a great trader needs not only skill but the honest character of a good merchant.",
         "بخش پایانی، قوانین خود هونما را ارائه می‌کند — ۵۸ درس کوتاه دربارهٔ صبر، زمان‌بندی و خویشتن‌داری که در یادداشت‌های پنهان او («بینش هونما») حفظ شده‌اند. "
         "او بارها از طمع و عجله برحذر می‌دارد: منتظر لحظهٔ درست بمانید، بازاری را که حرکتش را کرده دنبال نکنید، اشتباه را زود بپذیرید و بدانید که گاهی بهترین موقعیت، بیرون ماندن و استراحت است. "
         "کتاب با این ایده تمام می‌شود که یک معامله‌گر بزرگ نه‌تنها به مهارت، بلکه به منش درستکار یک بازرگان خوب نیاز دارد."),
    ],
    ideas=[
        (("The Sakata five methods", "پنج روش ساکاتا"), [
            ("<strong>Three mountains (San-zan):</strong> three peaks at the top of a rise — a sign the uptrend may be ending, like today's triple top or head and shoulders.",
             "<strong>سه کوه (سان‌زان):</strong> سه قله در بالای یک صعود — نشانهٔ پایان احتمالی روند صعودی، مانند سقف سه‌قلو یا سر و شانهٔ امروزی."),
            ("<strong>Three rivers (San-sen):</strong> the mirror image at the bottom — patterns showing that selling is drying up.",
             "<strong>سه رود (سان‌سن):</strong> تصویر آینه‌ای آن در کف — الگوهایی که نشان می‌دهند فشار فروش در حال تمام شدن است."),
            ("<strong>Three gaps (San-ku):</strong> after three gaps in the same direction the move is stretched — time to take profit, not to chase.",
             "<strong>سه گپ (سان‌کو):</strong> پس از سه گپ در یک جهت، حرکت بیش از حد کشیده شده — وقت برداشتن سود است، نه دنبال کردن قیمت."),
            ("<strong>Three soldiers (San-pei):</strong> three strong candles in a row — the start of a powerful advance (or, as three black crows, a decline).",
             "<strong>سه سرباز (سان‌پئی):</strong> سه کندل قوی پشت سر هم — آغاز یک صعود قدرتمند (یا به شکل سه کلاغ سیاه، یک نزول)."),
            ("<strong>Three methods (San-po):</strong> a short pause inside a trend before it continues — and the lesson that resting is part of trading.",
             "<strong>سه روش (سان‌پو):</strong> توقفی کوتاه درون روند پیش از ادامهٔ آن — و این درس که استراحت بخشی از معامله‌گری است."),
        ]),
        (("Honma's lessons that still work in forex", "درس‌های هونما که هنوز در فارکس کار می‌کنند"), [
            ("Every candle is a record of fear and greed — read the emotion, not just the shape.", "هر کندل ثبتی از ترس و طمع است — احساس را بخوانید، نه فقط شکل را."),
            ("Don't rush in: when the market has already moved far, wait for the pullback.", "عجله نکنید: وقتی بازار مسیر زیادی رفته، منتظر پولبک بمانید."),
            ("When everyone is bullish, be careful — the crowd is often wrong at extremes.", "وقتی همه خوش‌بین‌اند، محتاط باشید — جمعیت در نقطه‌های افراطی اغلب اشتباه می‌کند."),
            ("Cut a losing position quickly once you see you were wrong.", "وقتی دیدید اشتباه کرده‌اید، معاملهٔ ضررده را سریع ببندید."),
            ("Not trading is also a position — rest when the picture is unclear.", "معامله نکردن هم یک موقعیت است — وقتی تصویر روشن نیست، استراحت کنید."),
        ]),
    ],
    for_whom=("Traders who already use candlesticks and want to understand where they came from and the psychology behind them, and anyone who enjoys market history. "
              "Read it after our articles on Japanese candlesticks and chart patterns, or Basic course lessons on chart reading — the book will mean much more once you know the basic candles. "
              "Note that in forex, gaps (San-ku) appear mainly at the weekly open, so that method is used less than on stock charts.",
              "معامله‌گرانی که از کندل‌ها استفاده می‌کنند و می‌خواهند بدانند از کجا آمده‌اند و چه روان‌شناسی‌ای پشت آن‌هاست، و هر کسی که تاریخ بازار را دوست دارد. "
              "آن را پس از مقاله‌های ما دربارهٔ کندل‌های ژاپنی و الگوهای نموداری، یا درس‌های خواندن نمودار در دورهٔ مقدماتی بخوانید — وقتی کندل‌های پایه را بشناسید، کتاب معنای بسیار بیشتری پیدا می‌کند. "
              "توجه داشته باشید که در فارکس گپ (سان‌کو) بیشتر در باز شدن هفتگی بازار دیده می‌شود، پس این روش کمتر از نمودار سهام کاربرد دارد."),
    tip=("Open the daily chart of EUR/USD or gold, go back one year and look for each of the five Sakata patterns. Mark every example, then note what price did over the next five candles. "
         "You will quickly see which patterns work best at support and resistance — and which ones fail in the middle of nowhere. We practise exactly this kind of chart reading in our courses.",
         "نمودار روزانهٔ <bdi>EUR/USD</bdi> یا طلا را باز کنید، یک سال به عقب بروید و دنبال هر یک از پنج الگوی ساکاتا بگردید. هر نمونه را علامت بزنید و ببینید قیمت در پنج کندل بعدی چه کرد. "
         "به‌سرعت خواهید دید کدام الگوها در حمایت و مقاومت بهتر کار می‌کنند — و کدام‌ها در وسط نمودار شکست می‌خورند. ما دقیقاً همین نوع خواندن نمودار را در دوره‌های خود تمرین می‌کنیم."),
    note=("This book is protected by copyright, so we don't share it as a file. It is published in Korean (print and e-book) and sold by Korean bookshops online.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. این کتاب به زبان کره‌ای (چاپی و الکترونیکی) منتشر شده و در کتاب‌فروشی‌های آنلاین کره‌ای به فروش می‌رسد."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="trading-in-the-zone",
    cat="psychology",
    teaser=("Why traders who know a good method still lose — and how thinking in probabilities builds confidence and discipline.",
            "چرا معامله‌گرانی که روش خوبی بلدند باز هم ضرر می‌کنند — و چگونه تفکر احتمالاتی اعتمادبه‌نفس و انضباط می‌سازد."),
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
