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
    id="thinking-in-bets",
    cat="psychology",
    teaser=("A champion poker player explains how to make good decisions when you can't know the outcome — exactly the trader's problem.",
            "یک قهرمان پوکر توضیح می‌دهد چگونه وقتی نتیجه را نمی‌دانیم تصمیم خوب بگیریم — دقیقاً مسئلهٔ هر معامله‌گر."),
    title=("Thinking in Bets", "تفکر در قالب شرط"),
    author=("Annie Duke", "انی دیوک"),
    year="2018",
    level=("All levels", "همهٔ سطح‌ها"),
    focus=("Decision-making & psychology", "تصمیم‌گیری و روان‌شناسی"),
    cover="/assets/books/thinking-in-bets.jpg",
    intro=("Thinking in Bets: Making Smarter Decisions When You Don't Have All the Facts is not written for traders, but it may be one of the most useful books a trader can read. "
           "Annie Duke studied cognitive psychology and then became a professional poker player, winning a World Series of Poker bracelet. Poker, like trading, is a game of decisions made with incomplete information and a lot of luck. "
           "The book teaches you to separate the quality of a decision from the quality of its result — the skill that stops one losing trade from destroying a good plan.",
           "کتاب «تفکر در قالب شرط: تصمیم‌های هوشمندانه‌تر وقتی همهٔ واقعیت‌ها را نمی‌دانید» برای معامله‌گران نوشته نشده، اما شاید یکی از مفیدترین کتاب‌ها برای آن‌ها باشد. "
           "انی دیوک روان‌شناسی شناختی خوانده و سپس پوکرباز حرفه‌ای شد و در مسابقات جهانی پوکر جایزه برد. پوکر هم مانند معامله‌گری، بازی تصمیم‌گیری با اطلاعات ناقص و سهم زیادی از شانس است. "
           "این کتاب به شما یاد می‌دهد کیفیت یک تصمیم را از کیفیت نتیجهٔ آن جدا کنید — مهارتی که نمی‌گذارد یک معاملهٔ ضررده، برنامهٔ خوب شما را نابود کند."),
    details=[
        (("Full title", "عنوان کامل"), ("Thinking in Bets: Making Smarter Decisions When You Don't Have All the Facts", "<bdi>Thinking in Bets: Making Smarter Decisions When You Don't Have All the Facts</bdi>")),
        (("Published", "ناشر و سال"), ("Portfolio (Penguin), 2018", "پورتفولیو (پنگوئن)، ۲۰۱۸")),
        (("Length", "حجم"), ("About 270 pages", "حدود ۲۷۰ صفحه")),
        (("Author's background", "پیشینهٔ نویسنده"), ("Cognitive psychology, professional poker, decision coaching", "روان‌شناسی شناختی، پوکر حرفه‌ای، مشاورهٔ تصمیم‌گیری")),
    ],
    summary=[
        ("Duke's starting point is a mistake she calls \"resulting\": judging a decision only by how it turned out. A good decision can lose and a bad one can win — in poker, in business and in trading. "
         "If you follow your plan, risk 1% and get stopped out, that was still a good trade. If you break your rules and make money, you have just trained yourself to break them again. "
         "Thinking in bets means seeing every decision as a bet on one of several possible futures, each with a probability.",
         "نقطهٔ شروع دیوک اشتباهی است که آن را «نتیجه‌گرایی» می‌نامد: سنجیدن یک تصمیم فقط بر اساس نتیجه‌اش. یک تصمیم خوب می‌تواند ببازد و یک تصمیم بد می‌تواند ببرد — در پوکر، در کسب‌وکار و در معامله‌گری. "
         "اگر طبق برنامه عمل کنید، ۱٪ ریسک کنید و حد ضرر بخورید، باز هم معاملهٔ خوبی بوده است. اگر قوانین را بشکنید و سود کنید، فقط به خود یاد داده‌اید دوباره آن‌ها را بشکنید. "
         "تفکر در قالب شرط یعنی هر تصمیم را شرطی ببینید روی یکی از چند آیندهٔ ممکن، که هر کدام احتمالی دارد."),
        ("The rest of the book shows how to learn honestly from outcomes. Our brains blame bad luck for losses and take credit for wins; Duke suggests asking \"Wanna bet?\" to test our beliefs, building a small group of friends who reward truth over comfort, "
         "and imagining our future selves before acting. Uncertainty is not the enemy — pretending it isn't there is.",
         "بقیهٔ کتاب نشان می‌دهد چگونه صادقانه از نتیجه‌ها بیاموزیم. مغز ما ضررها را گردن بدشانسی می‌اندازد و بردها را به حساب مهارت خود می‌گذارد؛ دیوک پیشنهاد می‌کند با پرسیدن «شرط می‌بندی؟» باورهایمان را بیازماییم، گروهی کوچک از دوستانی بسازیم که حقیقت را بر راحتی ترجیح می‌دهند، "
         "و پیش از عمل، خودِ آیندهٔ خود را تصور کنیم. عدم قطعیت دشمن نیست — تظاهر به نبودن آن دشمن است."),
    ],
    ideas=[
        (("Key lessons for traders", "درس‌های کلیدی برای معامله‌گران"), [
            ("Judge trades by the process, not by the profit or loss of each one.", "معاملات را بر اساس روند کار بسنجید، نه سود یا ضرر تک‌تک آن‌ها."),
            ("Every entry is a bet with a probability — never a certainty.", "هر ورود یک شرط با احتمال مشخص است — هرگز یک قطعیت نیست."),
            ("Watch for self-serving bias: \"my losses are bad luck, my wins are skill\".", "مراقب سوگیری خودخدمتی باشید: «ضررهایم بدشانسی است، بردهایم مهارت»."),
            ("Ask \"How sure am I?\" and put a percentage on your view.", "بپرسید «چقدر مطمئنم؟» و برای دیدگاه خود یک درصد تعیین کنید."),
            ("Find trading friends who will point out your mistakes honestly.", "دوستان معامله‌گری پیدا کنید که اشتباهات شما را صادقانه بگویند."),
        ]),
    ],
    for_whom=("Every trader, from the first week to the tenth year — especially anyone who feels a losing trade means they are a bad trader, or who changes the plan after every loss. No chart knowledge is needed.",
              "همهٔ معامله‌گران، از هفتهٔ اول تا سال دهم — به‌ویژه کسی که احساس می‌کند یک معاملهٔ ضررده یعنی معامله‌گر بدی است، یا پس از هر ضرر برنامه را عوض می‌کند. هیچ دانش نموداری لازم نیست."),
    tip=("Add two columns to your trading journal: \"Did I follow my plan? (yes/no)\" and \"Result (R)\". After 20 trades, look at the yes-trades separately — that is the true quality of your system. Our risk calculator and the Basic course lesson on the trading plan help you set up the rules to judge against.",
         "دو ستون به ژورنال معاملاتی خود اضافه کنید: «آیا طبق برنامه عمل کردم؟ (بله/نه)» و «نتیجه (<bdi>R</bdi>)». پس از ۲۰ معامله، معاملات «بله» را جداگانه بررسی کنید — کیفیت واقعی سیستم شما همین است. ماشین‌حساب ریسک و درس برنامهٔ معاملاتی در دورهٔ مقدماتی به شما کمک می‌کنند قوانینی برای این سنجش بسازید."),
    note=("This book is protected by copyright, so we don't share it as a file. It is sold in bookshops and online stores in English and has been translated into many languages.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است و به زبان‌های زیادی ترجمه شده است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="naked-forex",
    cat="strategy",
    teaser=("Trading forex with a clean chart: support and resistance zones plus a handful of clear candle setups — no indicators.",
            "معامله در فارکس با نمودار تمیز: ناحیه‌های حمایت و مقاومت و چند الگوی کندلی روشن — بدون اندیکاتور."),
    title=("Naked Forex", "فارکس عریان"),
    author=("Alex Nekritin & Walter Peters", "الکس نکریتین و والتر پیترز"),
    year="2012",
    level=("Beginner–intermediate", "مبتدی تا متوسط"),
    focus=("Price action strategy", "استراتژی پرایس اکشن"),
    cover="/assets/books/naked-forex.jpg",
    intro=("Naked Forex: High-Probability Techniques for Trading Without Indicators is a practical forex book about price action — reading the chart itself instead of a screen full of indicators. "
           "Alex Nekritin runs a forex education company and Walter Peters is a trader and coach; together they describe a simple toolkit: zones of support and resistance, and a few named candle setups that signal entries at those zones. "
           "It is one of the few popular trading books written specifically for the currency market.",
           "«فارکس عریان: تکنیک‌های پراحتمال برای معامله بدون اندیکاتور» کتابی کاربردی دربارهٔ پرایس اکشن در فارکس است — خواندن خود نمودار به جای صفحه‌ای پر از اندیکاتور. "
           "الکس نکریتین مدیر یک شرکت آموزش فارکس و والتر پیترز معامله‌گر و مربی است؛ آن‌ها با هم یک جعبه‌ابزار ساده را شرح می‌دهند: ناحیه‌های حمایت و مقاومت، و چند الگوی کندلی نام‌گذاری‌شده که در این ناحیه‌ها سیگنال ورود می‌دهند. "
           "این یکی از معدود کتاب‌های محبوب معامله‌گری است که مخصوص بازار ارز نوشته شده است."),
    details=[
        (("Full title", "عنوان کامل"), ("Naked Forex: High-Probability Techniques for Trading Without Indicators", "<bdi>Naked Forex: High-Probability Techniques for Trading Without Indicators</bdi>")),
        (("Published", "ناشر و سال"), ("Wiley, 2012", "وایلی، ۲۰۱۲")),
        (("Length", "حجم"), ("About 240 pages", "حدود ۲۴۰ صفحه")),
        (("Market", "بازار"), ("Forex (the ideas work on gold and indices too)", "فارکس (ایده‌ها روی طلا و شاخص‌ها هم کار می‌کنند)")),
    ],
    summary=[
        ("The authors argue that most indicators are just price, redrawn and delayed. Instead, they start every chart by marking zones — areas where price has turned many times — and only look for trades when price returns to one. "
         "At the zone they wait for one of their setups, such as the \"kangaroo tail\" (a long-wick rejection candle, similar to a pin bar), the \"big shadow\" (a large engulfing-type candle), the \"last kiss\" (a retest after a breakout) and the \"wammie\" and \"moolah\" (double-bottom and double-top variations).",
         "نویسندگان استدلال می‌کنند که بیشتر اندیکاتورها همان قیمت‌اند که دوباره و با تأخیر کشیده شده‌اند. به جای آن، آن‌ها هر نمودار را با علامت زدن ناحیه‌ها آغاز می‌کنند — جاهایی که قیمت بارها برگشته — و فقط وقتی قیمت به یکی از آن‌ها برمی‌گردد دنبال معامله می‌گردند. "
         "در ناحیه، منتظر یکی از الگوهای خود می‌مانند، مانند «دم کانگورو» (کندل رد قیمت با سایهٔ بلند، شبیه پین‌بار)، «سایهٔ بزرگ» (کندلی بزرگ شبیه اینگلفینگ)، «آخرین بوسه» (برگشت به سطح پس از شکست) و «وامی» و «مولا» (گونه‌هایی از کف و سقف دوقلو)."),
        ("Each setup comes with rules for entry, stop-loss and targets, and many chart examples. The later chapters cover money management, keeping records and the psychology of following simple rules — which, the authors admit, is harder than learning the setups.",
         "هر الگو با قوانین ورود، حد ضرر و هدف و نمونه‌های نموداری فراوان همراه است. فصل‌های پایانی به مدیریت سرمایه، ثبت معاملات و روان‌شناسی پیروی از قوانین ساده می‌پردازند — که به گفتهٔ خود نویسندگان، از یادگیری الگوها سخت‌تر است."),
    ],
    ideas=[
        (("Key lessons", "درس‌های کلیدی"), [
            ("Mark the zones first; a setup in the middle of nowhere is not a trade.", "اول ناحیه‌ها را علامت بزنید؛ الگویی که وسط نمودار است معامله نیست."),
            ("Zones are areas, not exact lines — give them some width.", "ناحیه‌ها محدوده‌اند، نه خط دقیق — به آن‌ها کمی پهنا بدهید."),
            ("A long wick rejecting a zone shows who won the fight.", "سایهٔ بلندی که ناحیه را رد می‌کند، نشان می‌دهد چه کسی برندهٔ نبرد است."),
            ("The daily chart gives the most reliable signals for part-time traders.", "نمودار روزانه برای معامله‌گران پاره‌وقت قابل‌اعتمادترین سیگنال‌ها را می‌دهد."),
            ("Fewer tools, applied consistently, beat many tools applied randomly.", "ابزار کمتر با اجرای پیوسته، از ابزار زیاد با اجرای پراکنده بهتر است."),
        ]),
    ],
    for_whom=("Beginners and intermediate forex traders who feel lost among indicators and want a clear, visual method. It fits perfectly after our articles on support and resistance, candlesticks and breakouts.",
              "معامله‌گران مبتدی و متوسط فارکس که میان اندیکاتورها سردرگم‌اند و روشی روشن و تصویری می‌خواهند. پس از مقاله‌های ما دربارهٔ حمایت و مقاومت، کندل‌ها و شکست سطح، کاملاً مناسب است."),
    tip=("Remove every indicator from one EUR/USD daily chart. Mark the three most obvious zones of the last year, then scroll back and count how many long-wick rejection candles formed there. Test the idea on a demo account for 20 trades before using real money — and size each trade with our risk calculator.",
         "همهٔ اندیکاتورها را از یک نمودار روزانهٔ <bdi>EUR/USD</bdi> حذف کنید. سه ناحیهٔ واضح سال گذشته را علامت بزنید، سپس به عقب بروید و بشمارید چند کندل رد قیمت با سایهٔ بلند در آن‌جا شکل گرفته است. پیش از پول واقعی، این ایده را ۲۰ معامله در حساب دمو آزمایش کنید — و حجم هر معامله را با ماشین‌حساب ریسک ما حساب کنید."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="trade-your-way-to-financial-freedom",
    cat="risk",
    teaser=("Expectancy, R-multiples and position sizing — why how much you trade matters more than where you enter.",
            "امید ریاضی، <bdi>R</bdi> و حجم‌بندی معامله — چرا «چقدر» معامله می‌کنید از «کجا» وارد می‌شوید مهم‌تر است."),
    title=("Trade Your Way to Financial Freedom", "با معامله‌گری به آزادی مالی"),
    author=("Van K. Tharp", "ون کی. تارپ"),
    year="1998",
    level=("Intermediate", "متوسط"),
    focus=("Risk & position sizing", "ریسک و حجم‌بندی معامله"),
    cover="/assets/books/trade-your-way-to-financial-freedom.jpg",
    intro=("Trade Your Way to Financial Freedom is the classic book on building a trading system around risk. "
           "Van K. Tharp (1946–2022) was a psychologist who spent his career coaching traders and studying what makes them successful. "
           "His conclusion was surprising for many readers: entries matter far less than most people think, while expectancy and position sizing decide most of the result. "
           "The book made the idea of measuring every trade in \"R\" — multiples of your initial risk — popular around the world.",
           "«با معامله‌گری به آزادی مالی» کتاب کلاسیک ساختن سیستم معاملاتی بر پایهٔ ریسک است. "
           "ون کی. تارپ (۱۹۴۶–۲۰۲۲) روان‌شناسی بود که عمر کاری خود را صرف مربی‌گری معامله‌گران و مطالعهٔ رمز موفقیت آن‌ها کرد. "
           "نتیجه‌گیری او برای بسیاری از خوانندگان شگفت‌انگیز بود: نقطهٔ ورود بسیار کمتر از آنچه بیشتر مردم فکر می‌کنند اهمیت دارد، در حالی که امید ریاضی و حجم‌بندی بیشتر نتیجه را تعیین می‌کنند. "
           "این کتاب ایدهٔ سنجش هر معامله با «<bdi>R</bdi>» — مضربی از ریسک اولیه — را در سراسر جهان محبوب کرد."),
    details=[
        (("Editions", "ویرایش‌ها"), ("McGraw-Hill, 1998; second edition 2007", "مک‌گرا-هیل، ۱۹۹۸؛ ویرایش دوم ۲۰۰۷")),
        (("Length", "حجم"), ("About 450 pages (2nd edition)", "حدود ۴۵۰ صفحه (ویرایش دوم)")),
        (("Main topics", "موضوع‌های اصلی"), ("Expectancy, R-multiples, stops and exits, position sizing", "امید ریاضی، <bdi>R</bdi>، حد ضرر و خروج، حجم‌بندی")),
        (("Author's background", "پیشینهٔ نویسنده"), ("Psychologist and trading coach (Van Tharp Institute)", "روان‌شناس و مربی معامله‌گری (مؤسسهٔ ون تارپ)")),
    ],
    summary=[
        ("Tharp begins with the trader rather than the market: your system must fit your beliefs, goals and personality, or you will not follow it. He then breaks a system into parts — setups, entries, stops, profit-taking exits and, most importantly, position sizing. "
         "Using his well-known marble game (drawing winning and losing marbles from a bag), he shows that two people with the same system can end with completely different results only because they bet different amounts.",
         "تارپ به جای بازار، با خود معامله‌گر آغاز می‌کند: سیستم شما باید با باورها، هدف‌ها و شخصیت‌تان جور باشد، وگرنه از آن پیروی نخواهید کرد. سپس سیستم را به اجزایش تقسیم می‌کند — الگوها، ورود، حد ضرر، خروج سودده و مهم‌تر از همه، حجم‌بندی معامله. "
         "او با بازی معروف تیله‌ها (بیرون کشیدن تیله‌های برنده و بازنده از یک کیسه) نشان می‌دهد دو نفر با یک سیستم یکسان، فقط به دلیل مبلغ متفاوت شرط، می‌توانند به نتیجه‌هایی کاملاً متفاوت برسند."),
        ("The core tool is expectancy: the average R you earn per trade over many trades. A system that wins only 35% of the time can be excellent if winners average 3R; a system that wins 80% can lose money if the losses are huge. "
         "Once you know your expectancy and how your R-multiples are distributed, position sizing is how you reach your goals — growing faster or keeping drawdowns small.",
         "ابزار اصلی، امید ریاضی است: میانگین <bdi>R</bdi> که در تعداد زیادی معامله در هر معامله به دست می‌آورید. سیستمی که فقط ۳۵٪ مواقع برنده است می‌تواند عالی باشد اگر میانگین بردها ۳<bdi>R</bdi> باشد؛ سیستمی با ۸۰٪ برد می‌تواند ضررده باشد اگر ضررهایش بزرگ باشند. "
         "وقتی امید ریاضی و پراکندگی <bdi>R</bdi>های خود را بشناسید، حجم‌بندی ابزاری است که با آن به هدف‌هایتان می‌رسید — رشد سریع‌تر یا کوچک نگه داشتن افت سرمایه."),
    ],
    ideas=[
        (("Key lessons", "درس‌های کلیدی"), [
            ("1R = the amount you risk on a trade; record every result as a multiple of R.", "۱<bdi>R</bdi> = مبلغی که در یک معامله ریسک می‌کنید؛ هر نتیجه را به‌صورت مضربی از <bdi>R</bdi> ثبت کنید."),
            ("Expectancy = average R per trade — it must be positive.", "امید ریاضی = میانگین <bdi>R</bdi> در هر معامله — باید مثبت باشد."),
            ("Always know your exit before you enter: the stop defines 1R.", "همیشه پیش از ورود، خروج خود را بدانید: حد ضرر، ۱<bdi>R</bdi> را تعیین می‌کند."),
            ("Cut losses short and let profits run — big winners carry the system.", "ضررها را کوتاه کنید و بگذارید سودها ادامه یابند — بردهای بزرگ سیستم را جلو می‌برند."),
            ("Position sizing decides whether you reach your goals or blow up.", "حجم‌بندی تعیین می‌کند به هدف خود می‌رسید یا حساب را از دست می‌دهید."),
            ("\"The Holy Grail is you\": the trader, not a secret indicator, makes the system work.", "«جام مقدس خود شما هستید»: معامله‌گر، نه یک اندیکاتور مخفی، سیستم را به کار می‌اندازد."),
        ]),
    ],
    for_whom=("Traders who already have some experience and want to build or improve a complete system. Some chapters are mathematical, so read our articles on position sizing, drawdown and backtesting first.",
              "معامله‌گرانی که کمی تجربه دارند و می‌خواهند یک سیستم کامل بسازند یا آن را بهتر کنند. برخی فصل‌ها ریاضی‌اند، پس اول مقاله‌های ما دربارهٔ حجم معامله، افت سرمایه و بک‌تست را بخوانید."),
    tip=("Take your last 30 trades (demo or live) and rewrite each result in R. Add them up and divide by 30: that is your expectancy. If it is negative, change the system, not the lot size. We teach this measurement in the Advanced course (advanced risk management and backtesting).",
         "۳۰ معاملهٔ اخیر خود (دمو یا واقعی) را بردارید و نتیجهٔ هر کدام را به <bdi>R</bdi> بنویسید. آن‌ها را جمع کنید و بر ۳۰ تقسیم کنید: این امید ریاضی شماست. اگر منفی است، سیستم را تغییر دهید، نه حجم لات را. ما این سنجش را در دورهٔ پیشرفته (مدیریت ریسک پیشرفته و بک‌تست) آموزش می‌دهیم."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores, and Persian translations have also been published.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است و ترجمهٔ فارسی آن نیز چاپ شده است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="day-trading-and-swing-trading-the-currency-market",
    cat="fundamental",
    teaser=("A forex strategist explains who moves currencies, when each pair is most active, and practical technical and fundamental strategies.",
            "یک استراتژیست فارکس توضیح می‌دهد چه کسانی ارزها را حرکت می‌دهند، هر جفت ارز کی فعال‌تر است، و استراتژی‌های عملی تکنیکال و بنیادی."),
    title=("Day Trading and Swing Trading the Currency Market", "معامله‌گری روزانه و نوسانی در بازار ارز"),
    author=("Kathy Lien", "کتی لین"),
    author_short=("Kathy Lien", "کتی لین"),
    level=("Beginner–intermediate", "مبتدی تا متوسط"),
    focus=("Forex fundamentals & strategies", "مبانی بنیادی و استراتژی‌های فارکس"),
    cover="/assets/books/day-trading-and-swing-trading-the-currency-market.jpg",
    intro=("Day Trading and Swing Trading the Currency Market: Technical and Fundamental Strategies to Profit from Market Moves is a complete guide to how the forex market really works. "
           "Kathy Lien is a well-known currency strategist who worked on the interbank desk at JPMorgan Chase and later as chief strategist at a major forex broker. "
           "The book combines both sides of analysis — what moves currencies fundamentally and how to time trades technically — and is often recommended as the best first serious book about forex itself.",
           "«معامله‌گری روزانه و نوسانی در بازار ارز: استراتژی‌های تکنیکال و بنیادی برای سود از حرکت‌های بازار» راهنمایی کامل دربارهٔ این است که بازار فارکس واقعاً چگونه کار می‌کند. "
           "کتی لین استراتژیست شناخته‌شدهٔ بازار ارز است که در میز بین‌بانکی جی‌پی مورگان چیس کار کرده و سپس استراتژیست ارشد یک بروکر بزرگ فارکس بوده است. "
           "کتاب هر دو بخش تحلیل را با هم دارد — آنچه ارزها را از نظر بنیادی حرکت می‌دهد و چگونه زمان معامله را با تکنیکال انتخاب کنیم — و اغلب به‌عنوان بهترین نخستین کتاب جدی دربارهٔ خود فارکس پیشنهاد می‌شود."),
    details=[
        (("Editions", "ویرایش‌ها"), ("Wiley — first published 2005 as Day Trading the Currency Market; later expanded editions", "وایلی — نخستین بار ۲۰۰۵ با نام <bdi>Day Trading the Currency Market</bdi>؛ سپس ویرایش‌های گسترش‌یافته")),
        (("Length", "حجم"), ("About 300 pages", "حدود ۳۰۰ صفحه")),
        (("Main topics", "موضوع‌های اصلی"), ("Market structure, sessions, economic data, currency profiles, strategies", "ساختار بازار، سشن‌ها، داده‌های اقتصادی، ویژگی هر ارز، استراتژی‌ها")),
        (("Author's background", "پیشینهٔ نویسنده"), ("Interbank FX trader and currency strategist", "معامله‌گر بین‌بانکی ارز و استراتژیست بازار ارز")),
    ],
    summary=[
        ("The first half explains the market: its history from Bretton Woods to the euro, who the participants are (banks, central banks, funds, companies, retail traders), and when each pair is most active across the Asian, London and New York sessions. "
         "Lien then explains which economic reports and interest-rate decisions move currencies most, how currencies relate to each other and to commodities, and gives a profile of each major currency — what drives the dollar, the euro, the pound, the yen, the Swiss franc and the commodity currencies.",
         "نیمهٔ نخست، بازار را توضیح می‌دهد: تاریخچهٔ آن از برتون‌وودز تا یورو، بازیگران آن (بانک‌ها، بانک‌های مرکزی، صندوق‌ها، شرکت‌ها، معامله‌گران خُرد) و این‌که هر جفت ارز در سشن‌های آسیا، لندن و نیویورک کی فعال‌تر است. "
         "سپس لین توضیح می‌دهد کدام گزارش‌های اقتصادی و تصمیم‌های نرخ بهره بیشترین اثر را بر ارزها دارند، ارزها چگونه با یکدیگر و با کالاها مرتبط‌اند، و ویژگی‌های هر ارز اصلی را شرح می‌دهد — چه چیزی دالر، یورو، پوند، ین، فرانک سوئیس و ارزهای کالایی را حرکت می‌دهد."),
        ("The second half is a set of concrete strategies, each with rules and real chart examples: technical setups such as trading breakouts of the Asian range, fading false breaks and using round numbers, and fundamental trades around news releases, interest-rate differences (the carry trade) and big macro events. "
         "Throughout, she stresses keeping risk small and choosing the right pair for the right time of day.",
         "نیمهٔ دوم مجموعه‌ای از استراتژی‌های مشخص است، هر کدام با قوانین و نمونه‌های واقعی نمودار: الگوهای تکنیکال مانند معامله روی شکست محدودهٔ آسیا، معامله خلاف شکست‌های جعلی و استفاده از عددهای رُند، و معاملات بنیادی پیرامون انتشار اخبار، تفاوت نرخ بهره (کری ترید) و رویدادهای بزرگ اقتصاد کلان. "
         "او در سراسر کتاب بر کوچک نگه داشتن ریسک و انتخاب جفت ارز درست در زمان درست روز تأکید می‌کند."),
    ],
    ideas=[
        (("Key lessons", "درس‌های کلیدی"), [
            ("Trade a pair when its home markets are open — that is when it moves.", "هر جفت ارز را زمانی معامله کنید که بازارهای اصلی آن باز است — آن موقع حرکت می‌کند."),
            ("Interest rates and their expected changes are the strongest long-term driver.", "نرخ بهره و تغییرات مورد انتظار آن، قوی‌ترین محرک بلندمدت است."),
            ("Know which reports matter for each currency, and check the calendar daily.", "بدانید کدام گزارش‌ها برای هر ارز مهم‌اند و هر روز تقویم اقتصادی را ببینید."),
            ("Round numbers attract orders and often act as support or resistance.", "عددهای رُند سفارش‌ها را جذب می‌کنند و اغلب نقش حمایت یا مقاومت دارند."),
            ("Combine both views: fundamentals for direction, technicals for timing.", "هر دو دیدگاه را ترکیب کنید: بنیادی برای جهت، تکنیکال برای زمان‌بندی."),
        ]),
    ],
    for_whom=("New and intermediate forex traders who want to understand the market behind the charts. It pairs well with our articles on interest rates, the economic calendar, NFP, risk-on/risk-off and the best time to trade in Kabul.",
              "معامله‌گران تازه‌کار و متوسط فارکس که می‌خواهند بازارِ پشت نمودارها را بفهمند. همراه با مقاله‌های ما دربارهٔ نرخ بهره، تقویم اقتصادی، <bdi>NFP</bdi>، ریسک‌پذیری و ریسک‌گریزی و بهترین زمان معامله به وقت کابل بسیار مفید است."),
    tip=("Choose one pair you trade often. Write a one-page \"profile\" for it, as Lien does: its active hours in Kabul time, the three reports that move it most, its central bank and current interest rate, and which pairs it moves with. Use our economic calendar and market hours tool to fill it in.",
         "یک جفت ارز را که زیاد معامله می‌کنید انتخاب کنید. مانند کار لین، یک «پروفایل» یک‌صفحه‌ای برای آن بنویسید: ساعات فعال آن به وقت کابل، سه گزارشی که بیشترین حرکت را می‌دهند، بانک مرکزی و نرخ بهرهٔ فعلی، و جفت‌هایی که هم‌جهت با آن حرکت می‌کنند. برای پر کردن آن از تقویم اقتصادی و ابزار ساعات بازار ما استفاده کنید."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="the-daily-trading-coach",
    cat="psychology",
    teaser=("101 short lessons from a trading psychologist on becoming your own coach — build on what you do well and fix what keeps going wrong.",
            "۱۰۱ درس کوتاه از یک روان‌شناس معامله‌گری برای این‌که مربی خودتان شوید — روی نقاط قوت بسازید و آنچه مدام خراب می‌شود را درست کنید."),
    title=("The Daily Trading Coach", "مربی روزانهٔ معامله‌گری"),
    author=("Brett N. Steenbarger", "برت ان. استینبارگر"),
    year="2009",
    level=("Intermediate", "متوسط"),
    focus=("Trading psychology & self-coaching", "روان‌شناسی و خودمربی‌گری"),
    cover="/assets/books/the-daily-trading-coach.jpg",
    intro=("The Daily Trading Coach: 101 Lessons for Becoming Your Own Trading Psychologist is a practical workbook for improving yourself as a trader. "
           "Brett N. Steenbarger is a clinical psychologist who has coached traders at hedge funds, banks and proprietary trading firms for many years. "
           "Instead of long theory, the book gives 101 short lessons, each with an exercise you can use the same day, and links to the author's experience with professional traders.",
           "«مربی روزانهٔ معامله‌گری: ۱۰۱ درس برای این‌که روان‌شناس معاملاتی خودتان شوید» کتاب کاری عملی برای بهتر کردن خود به‌عنوان معامله‌گر است. "
           "برت ان. استینبارگر روان‌شناس بالینی است که سال‌ها به معامله‌گران صندوق‌های پوشش ریسک، بانک‌ها و شرکت‌های معاملاتی مشاوره داده است. "
           "کتاب به جای نظریهٔ طولانی، ۱۰۱ درس کوتاه می‌دهد که هر کدام تمرینی دارد که همان روز می‌توانید انجام دهید، همراه با تجربه‌های نویسنده با معامله‌گران حرفه‌ای."),
    details=[
        (("Full title", "عنوان کامل"), ("The Daily Trading Coach: 101 Lessons for Becoming Your Own Trading Psychologist", "<bdi>The Daily Trading Coach: 101 Lessons for Becoming Your Own Trading Psychologist</bdi>")),
        (("Published", "ناشر و سال"), ("Wiley, 2009", "وایلی، ۲۰۰۹")),
        (("Length", "حجم"), ("About 300 pages · 10 chapters", "حدود ۳۰۰ صفحه · ۱۰ فصل")),
        (("How to read it", "روش خواندن"), ("One lesson a day — each is a few pages with an exercise", "روزی یک درس — هر درس چند صفحه با یک تمرین")),
    ],
    summary=[
        ("Steenbarger's main message is that change comes from what you do every day, not from reading. The lessons are grouped into themes: understanding how change happens, coping with stress and losses, breaking old patterns, building new habits, using a journal, and finding your own strengths and edge. "
         "Many lessons borrow techniques from therapy — such as noticing the situations that trigger impulsive trades, or rehearsing the right behaviour in your mind — and turn them into trading tools.",
         "پیام اصلی استینبارگر این است که تغییر از کارهای هر روزه می‌آید، نه از خواندن. درس‌ها در چند موضوع دسته‌بندی شده‌اند: فهمیدن این‌که تغییر چگونه رخ می‌دهد، کنار آمدن با فشار روانی و ضرر، شکستن الگوهای قدیمی، ساختن عادت‌های تازه، استفاده از ژورنال، و یافتن نقاط قوت و لبهٔ معاملاتی خود. "
         "بسیاری از درس‌ها تکنیک‌هایی از روان‌درمانی را — مانند شناختن موقعیت‌هایی که معاملهٔ هیجانی را به راه می‌اندازند، یا تمرین ذهنی رفتار درست — به ابزار معامله‌گری تبدیل می‌کنند."),
        ("A key idea is solution-focused coaching: instead of only studying your mistakes, study the days when you traded well and find out what you did differently. Then do more of it. "
         "The author also reminds readers that emotions are information — frustration can signal that the market has changed — and that a trader's development is a career-long process.",
         "یک ایدهٔ کلیدی، مربی‌گری راه‌حل‌محور است: به جای این‌که فقط اشتباهات خود را بررسی کنید، روزهایی را که خوب معامله کردید بررسی کنید و ببینید چه کاری را متفاوت انجام دادید. سپس همان را بیشتر انجام دهید. "
         "نویسنده همچنین یادآوری می‌کند که احساسات اطلاعات‌اند — ناکامی می‌تواند نشانهٔ تغییر بازار باشد — و رشد یک معامله‌گر فرایندی در تمام طول عمر کاری اوست."),
    ],
    ideas=[
        (("Key lessons", "درس‌های کلیدی"), [
            ("Study your best trading days, not only your worst.", "بهترین روزهای معاملاتی خود را بررسی کنید، نه فقط بدترین‌ها را."),
            ("Write down the situations that trigger rule-breaking — then plan for them.", "موقعیت‌هایی را که باعث شکستن قوانین می‌شوند بنویسید — سپس برایشان برنامه بریزید."),
            ("Set one small, specific goal for each trading day.", "برای هر روز معاملاتی یک هدف کوچک و مشخص بگذارید."),
            ("Use the journal as a coach: what went well, what to change tomorrow.", "از ژورنال مانند یک مربی استفاده کنید: چه چیزی خوب بود، فردا چه چیزی را تغییر دهم."),
            ("Emotions carry information — notice them instead of fighting them.", "احساسات حامل اطلاعات‌اند — به جای جنگیدن با آن‌ها، متوجه‌شان شوید."),
        ]),
    ],
    for_whom=("Traders who know the basics, have traded for a while and keep repeating the same mistakes. Best read slowly, one lesson a day, alongside our articles on trading psychology and overtrading.",
              "معامله‌گرانی که مبانی را می‌دانند، مدتی معامله کرده‌اند و مدام همان اشتباهات را تکرار می‌کنند. بهتر است آرام خوانده شود، روزی یک درس، همراه با مقاله‌های ما دربارهٔ روان‌شناسی معامله‌گری و بیش‌معامله‌گری."),
    tip=("At the end of each trading day for two weeks, write three lines: one thing you did well, one thing to improve, and one specific goal for tomorrow. On Friday, read the week's notes and choose a single habit to work on next week. This is the self-review routine we build in the Advanced course (trading psychology).",
         "به مدت دو هفته، در پایان هر روز معاملاتی سه خط بنویسید: یک کار که خوب انجام دادید، یک چیز برای بهتر شدن، و یک هدف مشخص برای فردا. روز جمعه یادداشت‌های هفته را بخوانید و یک عادت را برای کار در هفتهٔ بعد انتخاب کنید. این همان روتین خودبازبینی است که در دورهٔ پیشرفته (روان‌شناسی معامله‌گری) می‌سازیم."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="trading-for-a-living",
    cat="strategy",
    teaser=("A psychiatrist-trader's complete system: Mind, Method and Money — including the Triple Screen method and the 2% rule.",
            "سیستم کامل یک روان‌پزشکِ معامله‌گر: ذهن، روش و پول — همراه با روش «سه صفحه» و قانون ۲٪."),
    title=("Trading for a Living", "معامله‌گری برای امرار معاش"),
    author=("Alexander Elder", "الکساندر الدر"),
    year="1993",
    level=("Beginner–intermediate", "مبتدی تا متوسط"),
    focus=("Complete trading system", "سیستم معاملاتی کامل"),
    cover="/assets/books/trading-for-a-living.jpg",
    intro=("Trading for a Living is one of the best-selling trading books of all time, updated in 2014 as The New Trading for a Living. "
           "Dr. Alexander Elder is a psychiatrist and professional trader, so the book covers both the human side and the technical side of trading. "
           "Its famous framework is the \"three M's\": Mind (psychology), Method (analysis and the trading system) and Money (risk management). Elder argues that a trader needs all three — a great method with poor discipline or poor money management still fails.",
           "«معامله‌گری برای امرار معاش» یکی از پرفروش‌ترین کتاب‌های معامله‌گری در تمام دوران است که در ۲۰۱۴ با نام «معامله‌گری نوین برای امرار معاش» به‌روزرسانی شد. "
           "دکتر الکساندر الدر روان‌پزشک و معامله‌گر حرفه‌ای است، بنابراین کتاب هم جنبهٔ انسانی و هم جنبهٔ تکنیکال معامله‌گری را پوشش می‌دهد. "
           "چارچوب معروف آن «سه <bdi>M</bdi>» است: ذهن (روان‌شناسی)، روش (تحلیل و سیستم معاملاتی) و پول (مدیریت ریسک). الدر استدلال می‌کند که معامله‌گر به هر سه نیاز دارد — بهترین روش با انضباط ضعیف یا مدیریت سرمایهٔ ضعیف باز هم شکست می‌خورد."),
    details=[
        (("Editions", "ویرایش‌ها"), ("Wiley, 1993; The New Trading for a Living, 2014", "وایلی، ۱۹۹۳؛ <bdi>The New Trading for a Living</bdi>، ۲۰۱۴")),
        (("Length", "حجم"), ("About 290 pages (1993); about 300 pages (2014)", "حدود ۲۹۰ صفحه (۱۹۹۳)؛ حدود ۳۰۰ صفحه (۲۰۱۴)")),
        (("Framework", "چارچوب"), ("Mind · Method · Money", "ذهن · روش · پول")),
        (("Author's background", "پیشینهٔ نویسنده"), ("Psychiatrist, trader and trading educator", "روان‌پزشک، معامله‌گر و آموزگار معامله‌گری")),
    ],
    summary=[
        ("The Mind part explains why most traders lose: they trade on hope and fear, look for a guru, and behave like a crowd. Elder compares losing traders to alcoholics in denial and suggests treating every loss as a business expense, not a personal failure. "
         "The Method part covers chart reading, trends and ranges, and the indicators he uses most — moving averages, MACD and MACD-Histogram, and his own Force Index and Elder-ray — always with the warning that indicators should support price, not replace it.",
         "بخش «ذهن» توضیح می‌دهد چرا بیشتر معامله‌گران ضرر می‌کنند: با امید و ترس معامله می‌کنند، دنبال یک استاد معجزه‌گر می‌گردند و مانند جمعیت رفتار می‌کنند. الدر معامله‌گران بازنده را با کسانی مقایسه می‌کند که اعتیاد خود را انکار می‌کنند و پیشنهاد می‌دهد هر ضرر را هزینهٔ کسب‌وکار ببینید، نه شکست شخصی. "
         "بخش «روش» خواندن نمودار، روند و رنج، و اندیکاتورهای مورد استفادهٔ او را پوشش می‌دهد — میانگین‌های متحرک، <bdi>MACD</bdi> و هیستوگرام آن، و اندیکاتورهای ابداعی خودش <bdi>Force Index</bdi> و <bdi>Elder-ray</bdi> — همیشه با این هشدار که اندیکاتور باید قیمت را تأیید کند، نه جای آن را بگیرد."),
        ("His best-known method is the Triple Screen: decide the trend on a longer timeframe (for example weekly), wait for a pullback against it on the middle timeframe (daily), and fine-tune the entry on a shorter one. "
         "The Money part gives two simple rules that have protected many accounts: never risk more than 2% of your account on one trade, and (in the newer edition) stop trading for the month if your account falls 6%. The book ends with record-keeping — Elder calls a good trading diary one of the trader's most valuable tools.",
         "شناخته‌شده‌ترین روش او «سه صفحه» است: روند را در تایم‌فریم بزرگ‌تر (مثلاً هفتگی) تعیین کنید، در تایم‌فریم میانه (روزانه) منتظر اصلاح خلاف آن بمانید، و ورود را در تایم‌فریم کوچک‌تر دقیق کنید. "
         "بخش «پول» دو قانون ساده می‌دهد که حساب‌های زیادی را نجات داده است: هرگز بیش از ۲٪ حساب را در یک معامله ریسک نکنید، و (در ویرایش جدید) اگر حساب شما ۶٪ افت کرد، معامله را تا پایان ماه متوقف کنید. کتاب با ثبت معاملات تمام می‌شود — الدر یک دفترچهٔ معاملاتی خوب را از ارزشمندترین ابزارهای معامله‌گر می‌داند."),
    ],
    ideas=[
        (("Key lessons", "درس‌های کلیدی"), [
            ("Success needs all three M's: Mind, Method and Money.", "موفقیت به هر سه <bdi>M</bdi> نیاز دارد: ذهن، روش و پول."),
            ("The 2% rule: the most you can lose on one trade.", "قانون ۲٪: حداکثر چیزی که در یک معامله می‌توانید ببازید."),
            ("The 6% rule: a monthly loss limit that stops a bad streak.", "قانون ۶٪: سقف ضرر ماهانه که یک دورهٔ بد را متوقف می‌کند."),
            ("Triple Screen: trend on the big chart, pullback on the middle, entry on the small.", "سه صفحه: روند در نمودار بزرگ، اصلاح در میانه، ورود در کوچک."),
            ("Keep a detailed trading diary with charts of every entry and exit.", "یک دفترچهٔ معاملاتی دقیق با نمودار هر ورود و خروج نگه دارید."),
        ]),
    ],
    for_whom=("Beginners who want one complete book covering psychology, analysis and risk — and intermediate traders who want a structured system. The 2014 edition is the one to buy today. It fits well with our articles on chart timeframes, position sizing and drawdown.",
              "تازه‌کارانی که یک کتاب کامل دربارهٔ روان‌شناسی، تحلیل و ریسک می‌خواهند — و معامله‌گران متوسطی که دنبال یک سیستم ساختارمندند. امروز بهتر است ویرایش ۲۰۱۴ را تهیه کنید. با مقاله‌های ما دربارهٔ تایم‌فریم‌ها، حجم معامله و افت سرمایه به‌خوبی جور است."),
    tip=("Apply the Triple Screen idea with our three-timeframe method: D1 for the trend, H4 for the pullback, H1 for the entry. Add Elder's two limits to your trading plan today — 2% per trade at most (we recommend 1%) and a 6% monthly stop — and calculate every lot with our risk calculator.",
         "ایدهٔ «سه صفحه» را با روش سه تایم‌فریمی ما اجرا کنید: <bdi>D1</bdi> برای روند، <bdi>H4</bdi> برای اصلاح، <bdi>H1</bdi> برای ورود. همین امروز دو سقف الدر را به برنامهٔ معاملاتی خود اضافه کنید — حداکثر ۲٪ در هر معامله (ما ۱٪ را پیشنهاد می‌کنیم) و توقف ماهانه در ۶٪ — و حجم هر معامله را با ماشین‌حساب ریسک ما حساب کنید."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores, and Persian translations have also been published.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است و ترجمهٔ فارسی آن نیز چاپ شده است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="market-wizards",
    cat="history",
    teaser=("Interviews with legendary traders — very different methods, the same respect for risk and discipline.",
            "گفت‌وگو با معامله‌گران افسانه‌ای — روش‌هایی بسیار متفاوت، اما احترامی یکسان به ریسک و انضباط."),
    title=("Market Wizards", "جادوگران بازار"),
    author=("Jack D. Schwager", "جک دی. شواگر"),
    year="1989",
    level=("All levels", "همهٔ سطح‌ها"),
    focus=("Interviews with top traders", "گفت‌وگو با معامله‌گران برتر"),
    cover="/assets/books/market-wizards.jpg",
    intro=("Market Wizards: Interviews with Top Traders is the first of Jack D. Schwager's famous series of conversations with the world's most successful traders. "
           "Schwager, a futures analyst and fund manager, asked each trader the questions every beginner wants to ask: how did you start, what is your method, how do you handle losses? "
           "The result is a book that feels like sitting with masters of the market — and discovering that there is no single secret, but a few principles they all share.",
           "«جادوگران بازار: گفت‌وگو با معامله‌گران برتر» نخستین کتاب از مجموعهٔ معروف جک دی. شواگر از گفت‌وگو با موفق‌ترین معامله‌گران جهان است. "
           "شواگر، تحلیلگر بازار آتی و مدیر صندوق، از هر معامله‌گر همان پرسش‌هایی را پرسید که هر تازه‌کاری دوست دارد بپرسد: چگونه شروع کردید، روش شما چیست، با ضرر چگونه کنار می‌آیید؟ "
           "نتیجه کتابی است که حس نشستن کنار استادان بازار را می‌دهد — و کشف این‌که هیچ راز واحدی وجود ندارد، بلکه چند اصل مشترک میان همهٔ آن‌هاست."),
    details=[
        (("Published", "ناشر و سال"), ("New York Institute of Finance, 1989; later reprinted by Wiley", "انستیتوی مالی نیویورک، ۱۹۸۹؛ بعدها تجدید چاپ توسط وایلی")),
        (("Length", "حجم"), ("About 450 pages", "حدود ۴۵۰ صفحه")),
        (("Traders interviewed include", "از جمله معامله‌گران"), ("Bruce Kovner, Paul Tudor Jones, Ed Seykota, Richard Dennis, Michael Marcus, William O'Neil, Marty Schwartz", "بروس کاوِنر، پل تودور جونز، اد سیکوتا، ریچارد دنیس، مایکل مارکوس، ویلیام اونیل، مارتی شوارتز")),
        (("Series", "مجموعه"), ("Followed by The New Market Wizards (1992) and later volumes", "پس از آن «جادوگران جدید بازار» (۱۹۹۲) و جلدهای بعدی")),
    ],
    summary=[
        ("The book is organised by market — futures and currencies, stocks, and a mix of other approaches — with one long interview per trader. Some are fundamental traders reading the global economy, like Bruce Kovner, a major currency trader; others are pure trend followers, like Ed Seykota; "
         "some trade for hours, some hold positions for months. Each interview is full of real stories: huge wins, painful losses and the moments that changed how they trade.",
         "کتاب بر اساس بازار تنظیم شده — بازارهای آتی و ارز، سهام، و ترکیبی از روش‌های دیگر — با یک گفت‌وگوی طولانی با هر معامله‌گر. برخی معامله‌گران بنیادی‌اند و اقتصاد جهانی را می‌خوانند، مانند بروس کاوِنر که یکی از بزرگ‌ترین معامله‌گران ارز بود؛ برخی دنبال‌کنندهٔ محض روندند، مانند اد سیکوتا؛ "
         "برخی چند ساعت و برخی ماه‌ها معامله را نگه می‌دارند. هر گفت‌وگو پر از داستان‌های واقعی است: بردهای بزرگ، ضررهای دردناک و لحظه‌هایی که روش معامله‌شان را تغییر داد."),
        ("Reading them together, the patterns are clear. Almost every wizard lost money at the start, cut losses quickly, risked a small part of their capital on each idea, and found a method that suited their own personality. "
         "Schwager's conclusion is encouraging: the winners are not gifted with secret knowledge, they are disciplined people who treat risk control as the foundation of everything.",
         "وقتی همه را با هم بخوانید، الگوها روشن‌اند. تقریباً همهٔ این جادوگران در آغاز ضرر کردند، ضررها را سریع بستند، در هر ایده بخش کوچکی از سرمایه را ریسک کردند و روشی پیدا کردند که با شخصیت خودشان جور بود. "
         "نتیجه‌گیری شواگر امیدبخش است: برندگان دانش مخفی ندارند، بلکه افرادی منضبط‌اند که کنترل ریسک را پایهٔ همه چیز می‌دانند."),
    ],
    ideas=[
        (("What the wizards have in common", "وجه مشترک جادوگران بازار"), [
            ("Risk control comes first — profits follow.", "کنترل ریسک در اولویت است — سود به دنبال آن می‌آید."),
            ("They lost early and learned from it instead of quitting.", "در آغاز ضرر کردند و به جای کنار کشیدن، از آن آموختند."),
            ("Each found a method that matched their personality.", "هر کدام روشی پیدا کرد که با شخصیتش جور بود."),
            ("When wrong, they get out — no hoping, no averaging down.", "وقتی اشتباه می‌کنند، بیرون می‌آیند — بدون امید واهی و بدون میانگین کم کردن."),
            ("Patience: waiting for the right trade is part of the job.", "صبر: منتظر معاملهٔ درست ماندن بخشی از کار است."),
        ]),
    ],
    for_whom=("Every trader who needs inspiration and perspective. No technical knowledge is required to enjoy it, and the lessons become more meaningful the more you trade. A great book to read during a drawdown.",
              "هر معامله‌گری که به الهام و نگاه تازه نیاز دارد. برای لذت بردن از آن دانش تکنیکال لازم نیست و هرچه بیشتر معامله کنید، درس‌هایش معنادارتر می‌شوند. کتابی عالی برای خواندن در دورهٔ افت سرمایه."),
    tip=("After each interview, write one sentence: \"The rule I take from this trader is…\". When you finish the book you will have your own list of principles from the world's best traders — add the top five to your one-page trading plan (see our article on building a simple trading plan).",
         "پس از هر گفت‌وگو یک جمله بنویسید: «قانونی که از این معامله‌گر برمی‌دارم این است که…». وقتی کتاب تمام شود، فهرست اصول خود را از بهترین معامله‌گران جهان خواهید داشت — پنج مورد برتر را به برنامهٔ معاملاتی یک‌صفحه‌ای خود اضافه کنید (مقالهٔ ما دربارهٔ ساختن برنامهٔ معاملاتی ساده را ببینید)."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores, and Persian translations have also been published.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است و ترجمهٔ فارسی آن نیز چاپ شده است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="reminiscences-of-a-stock-operator",
    cat="history",
    teaser=("The 100-year-old story of the legendary speculator Jesse Livermore — still the best book about the emotions of trading.",
            "داستان صدسالهٔ سفته‌باز افسانه‌ای جسی لیورمور — هنوز بهترین کتاب دربارهٔ احساسات معامله‌گری."),
    title=("Reminiscences of a Stock Operator", "خاطرات یک معامله‌گر سهام"),
    author=("Edwin Lefèvre", "ادوین لوفور"),
    year="1923",
    level=("All levels", "همهٔ سطح‌ها"),
    focus=("Market history & speculation", "تاریخ بازار و سفته‌بازی"),
    cover="/assets/books/reminiscences-of-a-stock-operator.jpg",
    intro=("Reminiscences of a Stock Operator, first published in 1923, is probably the most loved trading book ever written. "
           "Journalist Edwin Lefèvre tells the life story of \"Larry Livingston\" — a thinly disguised Jesse Livermore, one of the most famous speculators in history, who made and lost several fortunes in American stocks and commodities. "
           "Written as a first-person memoir, it reads like a novel, yet professional traders still say it describes their own mistakes and feelings perfectly.",
           "«خاطرات یک معامله‌گر سهام» که نخستین بار در ۱۹۲۳ منتشر شد، احتمالاً محبوب‌ترین کتاب معامله‌گری است که تاکنون نوشته شده است. "
           "روزنامه‌نگار ادوین لوفور داستان زندگی «لری لیوینگستون» را روایت می‌کند — نام مستعاری برای جسی لیورمور، یکی از معروف‌ترین سفته‌بازان تاریخ که چندین بار در سهام و کالاهای آمریکا ثروتی ساخت و از دست داد. "
           "کتاب به شکل خاطرات اول‌شخص نوشته شده و مانند رمان خوانده می‌شود، اما معامله‌گران حرفه‌ای هنوز می‌گویند اشتباهات و احساسات خودشان را بی‌نقص توصیف کرده است."),
    details=[
        (("First published", "نخستین چاپ"), ("1923, George H. Doran (first as a magazine series)", "۱۹۲۳، جورج اچ. دوران (ابتدا به‌صورت سلسله‌مقاله در مجله)")),
        (("Length", "حجم"), ("About 300 pages · 24 chapters", "حدود ۳۰۰ صفحه · ۲۴ فصل")),
        (("Real person behind the story", "شخصیت واقعی داستان"), ("Jesse Livermore (1877–1940)", "جسی لیورمور (۱۸۷۷–۱۹۴۰)")),
        (("Markets", "بازارها"), ("US stocks, cotton, wheat and other commodities", "سهام آمریکا، پنبه، گندم و کالاهای دیگر")),
    ],
    summary=[
        ("The story starts with a 14-year-old boy chalking prices on a board in a Boston brokerage, noticing patterns in the numbers and beating the \"bucket shops\" — betting parlours on stock prices. "
         "When he moves to New York's real market, his short-term method stops working, he goes broke, and he has to learn trading all over again. Over the years he discovers that the big money is made by understanding the overall trend and sitting patiently through it.",
         "داستان با پسری ۱۴ ساله آغاز می‌شود که در یک کارگزاری در بوستون قیمت‌ها را روی تخته می‌نویسد، الگوهایی در عددها می‌بیند و «باکت‌شاپ‌ها» — شرط‌بندی‌خانه‌های قیمت سهام — را شکست می‌دهد. "
         "وقتی به بازار واقعی نیویورک می‌رود، روش کوتاه‌مدتش دیگر کار نمی‌کند، ورشکست می‌شود و باید معامله‌گری را از نو بیاموزد. در طول سال‌ها کشف می‌کند که پول بزرگ از فهمیدن روند کلی و صبورانه ماندن در آن به دست می‌آید."),
        ("Along the way he makes every classic mistake: following tips, trading too much, averaging down on losers, cutting winners too early, and letting hope and fear rule him. Each mistake costs him dearly — and becomes a lesson. "
         "His most famous observation is that nothing new ever happens in the markets, because speculation is as old as the hills and human nature does not change.",
         "در این مسیر، او همهٔ اشتباهات کلاسیک را مرتکب می‌شود: پیروی از توصیه‌های دیگران، معاملهٔ بیش از حد، میانگین کم کردن روی معاملات ضررده، بستن زودهنگام معاملات سودده، و تسلیم شدن به امید و ترس. هر اشتباه برایش گران تمام می‌شود — و به درسی تبدیل می‌شود. "
         "معروف‌ترین مشاهدهٔ او این است که در بازار هیچ چیز تازه‌ای رخ نمی‌دهد، چون سفته‌بازی به قدمت کوه‌هاست و طبیعت انسان تغییر نمی‌کند."),
    ],
    ideas=[
        (("Timeless lessons", "درس‌های همیشگی"), [
            ("The big money is made in the sitting, not in the thinking: be patient with winners.", "پول بزرگ با نشستن به دست می‌آید، نه با فکر کردن: با معاملات سودده صبور باشید."),
            ("Don't trade on tips — trust only your own analysis.", "با توصیهٔ دیگران معامله نکنید — فقط به تحلیل خود اعتماد کنید."),
            ("Never add to a losing position; add only when you are proven right.", "هرگز به معاملهٔ ضررده اضافه نکنید؛ فقط وقتی درستی‌تان ثابت شد اضافه کنید."),
            ("Trade with the main trend, not against it.", "همسو با روند اصلی معامله کنید، نه خلاف آن."),
            ("Hope and fear are the trader's real enemies.", "امید و ترس دشمنان واقعی معامله‌گرند."),
        ]),
    ],
    for_whom=("Every trader, at any level. It contains no charts or formulas, only experience — which is why traders reread it many times during their careers. Ideal for anyone who wants to understand the psychology behind trends and losses.",
              "همهٔ معامله‌گران، در هر سطحی. هیچ نمودار یا فرمولی ندارد، فقط تجربه — به همین دلیل معامله‌گران آن را در طول عمر کاری خود بارها می‌خوانند. برای هر کسی که می‌خواهد روان‌شناسی پشت روندها و ضررها را بفهمد ایده‌آل است."),
    tip=("While reading, keep a list titled \"Livermore's mistakes I also make\". Next to each one, write the rule from your trading plan that prevents it — for example \"averaging down\" → \"I never move or widen my stop-loss\". Our articles on trading psychology and stop-loss placement can help you write those rules.",
         "هنگام خواندن، فهرستی با عنوان «اشتباهات لیورمور که من هم انجام می‌دهم» نگه دارید. کنار هر کدام، قانونی از برنامهٔ معاملاتی خود بنویسید که جلوی آن را می‌گیرد — مثلاً «میانگین کم کردن» ← «هرگز حد ضرر را جابه‌جا یا بازتر نمی‌کنم». مقاله‌های ما دربارهٔ روان‌شناسی معامله‌گری و حد ضرر در نوشتن این قوانین کمک می‌کنند."),
    note=("First published in 1923, this book is now in the public domain in many countries, so free and printed editions are widely available in English. Persian translations have also been published.",
          "این کتاب که در ۱۹۲۳ منتشر شد، اکنون در بسیاری از کشورها مالکیت عمومی دارد، بنابراین نسخه‌های رایگان و چاپی انگلیسی آن به‌آسانی در دسترس است. ترجمهٔ فارسی آن نیز چاپ شده است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="technical-analysis-of-the-financial-markets",
    cat="technical",
    teaser=("Often called the bible of technical analysis: trends, patterns, indicators and intermarket analysis in one reference book.",
            "کتابی که اغلب «کتاب مقدس تحلیل تکنیکال» خوانده می‌شود: روند، الگوها، اندیکاتورها و تحلیل بین‌بازاری در یک کتاب مرجع."),
    title=("Technical Analysis of the Financial Markets", "تحلیل تکنیکال بازارهای مالی"),
    author=("John J. Murphy", "جان جی. مورفی"),
    year="1999",
    level=("Beginner–advanced", "مبتدی تا پیشرفته"),
    focus=("Technical analysis reference", "مرجع تحلیل تکنیکال"),
    cover="/assets/books/technical-analysis-of-the-financial-markets.jpg",
    intro=("Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications is the standard textbook of technical analysis. "
           "John J. Murphy was for many years the technical analyst of the American business channel CNBC and is also known for his work on intermarket analysis. "
           "The book grew out of his earlier Technical Analysis of the Futures Markets (1986) and explains, step by step and with hundreds of charts, almost every classical tool a chart reader uses.",
           "«تحلیل تکنیکال بازارهای مالی: راهنمای جامع روش‌ها و کاربردهای معامله‌گری» کتاب درسی استاندارد تحلیل تکنیکال است. "
           "جان جی. مورفی سال‌ها تحلیلگر تکنیکال شبکهٔ اقتصادی آمریکایی <bdi>CNBC</bdi> بود و به خاطر کارهایش در تحلیل بین‌بازاری نیز شناخته می‌شود. "
           "این کتاب از کتاب پیشین او «تحلیل تکنیکال بازارهای آتی» (۱۹۸۶) گسترش یافته و تقریباً همهٔ ابزارهای کلاسیک خوانندهٔ نمودار را گام به گام و با صدها نمودار توضیح می‌دهد."),
    details=[
        (("Published", "ناشر و سال"), ("New York Institute of Finance, 1999", "انستیتوی مالی نیویورک، ۱۹۹۹")),
        (("Length", "حجم"), ("About 540 pages", "حدود ۵۴۰ صفحه")),
        (("Earlier version", "نسخهٔ پیشین"), ("Technical Analysis of the Futures Markets (1986)", "<bdi>Technical Analysis of the Futures Markets</bdi> (۱۹۸۶)")),
        (("How to use it", "روش استفاده"), ("Read the first chapters in order, then use the rest as a reference", "فصل‌های نخست را به ترتیب بخوانید و بقیه را به‌عنوان مرجع به کار ببرید")),
    ],
    summary=[
        ("Murphy starts with the philosophy of technical analysis — price discounts everything, prices move in trends, and history repeats itself — and with Dow Theory, the root of modern chart reading. "
         "He then builds the toolbox in a logical order: chart types, trend, support and resistance, trendlines and channels, reversal patterns (head and shoulders, double and triple tops and bottoms), continuation patterns (triangles, flags, pennants), volume, moving averages and oscillators such as RSI, stochastics and MACD.",
         "مورفی با فلسفهٔ تحلیل تکنیکال آغاز می‌کند — قیمت همه چیز را در خود دارد، قیمت‌ها در روند حرکت می‌کنند، و تاریخ تکرار می‌شود — و با نظریهٔ داو، ریشهٔ خواندن نمودار مدرن. "
         "سپس جعبه‌ابزار را با ترتیبی منطقی می‌سازد: انواع نمودار، روند، حمایت و مقاومت، خط روند و کانال، الگوهای برگشتی (سر و شانه، سقف و کف دوقلو و سه‌قلو)، الگوهای ادامه‌دهنده (مثلث، پرچم، پرچم سه‌گوش)، حجم، میانگین‌های متحرک و اسیلاتورهایی مانند <bdi>RSI</bdi>، استوکاستیک و <bdi>MACD</bdi>."),
        ("The later chapters introduce more specialised methods — point-and-figure and candlestick charts, Elliott Wave theory, time cycles — as well as intermarket analysis (how currencies, bonds, stocks and commodities affect each other), money management and putting everything together into a trading plan. "
         "Murphy's tone is calm and balanced: he shows what each tool does well, where it fails, and why combining a few tools is better than trusting any single one.",
         "فصل‌های بعدی روش‌های تخصصی‌تر را معرفی می‌کنند — نمودار نقطه و رقم و کندل، نظریهٔ امواج الیوت، چرخه‌های زمانی — همراه با تحلیل بین‌بازاری (این‌که ارزها، اوراق قرضه، سهام و کالاها چگونه بر یکدیگر اثر می‌گذارند)، مدیریت سرمایه و کنار هم گذاشتن همه چیز در یک برنامهٔ معاملاتی. "
         "لحن مورفی آرام و متعادل است: نشان می‌دهد هر ابزار در چه چیزی خوب است، کجا شکست می‌خورد، و چرا ترکیب چند ابزار بهتر از اعتماد به یک ابزار است."),
    ],
    ideas=[
        (("Key lessons", "درس‌های کلیدی"), [
            ("The trend is the most important thing on the chart — identify it first.", "روند مهم‌ترین چیز روی نمودار است — اول آن را تشخیص دهید."),
            ("Old resistance becomes new support (and the opposite) once it breaks.", "مقاومت قدیمی پس از شکسته شدن به حمایت تازه تبدیل می‌شود (و برعکس)."),
            ("Patterns are confirmed only by a break of the neckline or trendline.", "الگوها فقط با شکست خط گردن یا خط روند تأیید می‌شوند."),
            ("Oscillators work best in ranges and at extremes; follow the trend in trends.", "اسیلاتورها در رنج و در نقطه‌های افراطی بهتر کار می‌کنند؛ در روند، همسو با روند بمانید."),
            ("No single indicator is enough — look for several tools agreeing.", "هیچ اندیکاتوری به‌تنهایی کافی نیست — دنبال هم‌نظری چند ابزار باشید."),
        ]),
    ],
    for_whom=("Every trader who wants a reliable technical reference on the shelf. Beginners can read the first chapters as a course; experienced traders will keep coming back to look up patterns and indicators. It matches our technical articles on trends, support and resistance, chart patterns and RSI.",
              "هر معامله‌گری که یک مرجع تکنیکال قابل‌اعتماد در قفسه می‌خواهد. تازه‌کاران می‌توانند فصل‌های نخست را مانند یک دوره بخوانند؛ معامله‌گران باتجربه بارها برای مرور الگوها و اندیکاتورها به آن برمی‌گردند. با مقاله‌های تکنیکال ما دربارهٔ روند، حمایت و مقاومت، الگوهای نموداری و <bdi>RSI</bdi> همخوان است."),
    tip=("Read one chapter, then spend 30 minutes finding that tool on real charts: after the trend chapter, mark the trend on five pairs on D1; after the patterns chapter, find one double top and one triangle. Learning by marking charts is exactly how we teach in our Basic and Advanced courses.",
         "یک فصل بخوانید و سپس ۳۰ دقیقه همان ابزار را روی نمودارهای واقعی پیدا کنید: پس از فصل روند، روند پنج جفت ارز را در <bdi>D1</bdi> علامت بزنید؛ پس از فصل الگوها، یک سقف دوقلو و یک مثلث پیدا کنید. یادگیری با علامت زدن نمودار دقیقاً همان روشی است که در دوره‌های مقدماتی و پیشرفتهٔ ما آموزش داده می‌شود."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores, and Persian translations have also been published.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است و ترجمهٔ فارسی آن نیز چاپ شده است."),
),
# ---------------------------------------------------------------------------------------------
dict(
    id="japanese-candlestick-charting-techniques",
    cat="technical",
    teaser=("The book that brought candlestick charts to the West — every key pattern explained and combined with Western tools.",
            "کتابی که نمودار کندل را به غرب آورد — همهٔ الگوهای مهم با توضیح و در ترکیب با ابزارهای غربی."),
    title=("Japanese Candlestick Charting Techniques", "تکنیک‌های نمودار کندل ژاپنی"),
    author=("Steve Nison", "استیو نیسون"),
    year="1991",
    level=("Beginner–intermediate", "مبتدی تا متوسط"),
    focus=("Candlestick patterns", "الگوهای کندلی"),
    cover="/assets/books/japanese-candlestick-charting-techniques.jpg",
    intro=("Japanese Candlestick Charting Techniques is the book that introduced candlestick charts to traders outside Japan. "
           "Steve Nison, then a technical analyst on Wall Street, studied old Japanese sources and translated their ideas for Western readers; today candlesticks are the default chart in MetaTrader and almost every platform. "
           "If The God of Trading: Honma tells the story of where candles came from, this book is the practical manual for reading them.",
           "«تکنیک‌های نمودار کندل ژاپنی» کتابی است که نمودار کندل را به معامله‌گران بیرون از ژاپن معرفی کرد. "
           "استیو نیسون که در آن زمان تحلیلگر تکنیکال در وال‌استریت بود، منابع قدیمی ژاپنی را مطالعه کرد و ایده‌های آن‌ها را برای خوانندگان غربی ترجمه کرد؛ امروز کندل نمودار پیش‌فرض متاتریدر و تقریباً همهٔ پلتفرم‌هاست. "
           "اگر «خدای معامله‌گری: هونما» داستان پیدایش کندل‌ها را می‌گوید، این کتاب راهنمای عملی خواندن آن‌هاست."),
    details=[
        (("Editions", "ویرایش‌ها"), ("New York Institute of Finance, 1991; second edition 2001", "انستیتوی مالی نیویورک، ۱۹۹۱؛ ویرایش دوم ۲۰۰۱")),
        (("Length", "حجم"), ("About 300 pages (2nd edition)", "حدود ۳۰۰ صفحه (ویرایش دوم)")),
        (("Structure", "ساختار"), ("Part 1: the candle patterns · Part 2: combining candles with Western tools", "بخش ۱: الگوهای کندلی · بخش ۲: ترکیب کندل با ابزارهای غربی")),
        (("Related book", "کتاب مرتبط"), ("Beyond Candlesticks (1994), by the same author", "<bdi>Beyond Candlesticks</bdi> (۱۹۹۴)، از همین نویسنده")),
    ],
    summary=[
        ("Part one explains how a candle is drawn and what its body and shadows reveal about the battle between buyers and sellers. Nison then goes through the main reversal patterns — hammer and hanging man, bullish and bearish engulfing, dark cloud cover and piercing pattern, morning and evening stars, shooting star, harami — "
         "and continuation patterns such as windows (gaps) and the rising and falling three methods, with special attention to the doji, the candle of indecision. Every pattern comes with its Japanese name, the psychology behind it and real chart examples.",
         "بخش نخست توضیح می‌دهد کندل چگونه کشیده می‌شود و بدنه و سایه‌های آن دربارهٔ نبرد خریداران و فروشندگان چه می‌گویند. سپس نیسون الگوهای برگشتی اصلی را مرور می‌کند — چکش و مرد آویزان، اینگلفینگ صعودی و نزولی، ابر سیاه و الگوی نفوذی، ستارهٔ صبحگاهی و شامگاهی، ستارهٔ دنباله‌دار، هارامی — "
         "و الگوهای ادامه‌دهنده مانند پنجره‌ها (گپ‌ها) و سه روش صعودی و نزولی، با توجه ویژه به دوجی، کندل بلاتکلیفی. هر الگو با نام ژاپنی، روان‌شناسی پشت آن و نمونه‌های واقعی نمودار همراه است."),
        ("Part two is what makes the book special: Nison shows that candles become much more powerful when combined with Western techniques — trendlines, support and resistance, retracement levels, moving averages, oscillators and volume. "
         "A hammer in the middle of nowhere means little; a hammer at a strong support level after an oversold reading is a real signal. The message is clear: candles tell you about the mood of the market, but the location of the pattern decides its importance.",
         "بخش دوم چیزی است که کتاب را خاص می‌کند: نیسون نشان می‌دهد کندل‌ها وقتی با تکنیک‌های غربی ترکیب شوند بسیار قدرتمندتر می‌شوند — خط روند، حمایت و مقاومت، سطح‌های اصلاحی، میانگین‌های متحرک، اسیلاتورها و حجم. "
         "یک چکش در وسط نمودار معنای زیادی ندارد؛ چکشی در یک حمایت قوی پس از اشباع فروش، سیگنالی واقعی است. پیام روشن است: کندل‌ها از حال و هوای بازار می‌گویند، اما جای الگو اهمیت آن را تعیین می‌کند."),
    ],
    ideas=[
        (("Key lessons", "درس‌های کلیدی"), [
            ("The relationship between open and close (the body) shows who is in control.", "رابطهٔ قیمت باز و بسته شدن (بدنه) نشان می‌دهد کنترل دست کیست."),
            ("Long shadows show rejection: price went there and was pushed back.", "سایه‌های بلند نشانهٔ رد قیمت‌اند: قیمت به آن‌جا رفت و پس زده شد."),
            ("A doji after a long trend is a warning that the trend may be tiring.", "دوجی پس از یک روند طولانی هشداری است که روند شاید خسته شده باشد."),
            ("A pattern's location matters more than its shape.", "جای الگو از شکل آن مهم‌تر است."),
            ("Always wait for confirmation and place a stop beyond the pattern.", "همیشه منتظر تأیید بمانید و حد ضرر را آن‌سوی الگو بگذارید."),
        ]),
    ],
    for_whom=("Every trader who uses candlestick charts — which means almost everyone. Read it after our article on Japanese candlesticks for beginners; it is the natural next step, and a perfect companion to The God of Trading: Honma.",
              "هر معامله‌گری که از نمودار کندل استفاده می‌کند — یعنی تقریباً همه. آن را پس از مقالهٔ ما دربارهٔ کندل‌های ژاپنی برای تازه‌کاران بخوانید؛ قدم طبیعی بعدی است و همراهی عالی برای کتاب «خدای معامله‌گری: هونما»."),
    tip=("Pick five patterns from the book (hammer, shooting star, bullish engulfing, bearish engulfing, doji). On the H4 or D1 chart of your main pair, mark every example from the last three months and note whether it appeared at support or resistance. Keep only the patterns that worked at levels — that becomes your candle checklist, as we practise in our courses.",
         "پنج الگو را از کتاب انتخاب کنید (چکش، ستارهٔ دنباله‌دار، اینگلفینگ صعودی، اینگلفینگ نزولی، دوجی). در نمودار <bdi>H4</bdi> یا <bdi>D1</bdi> جفت ارز اصلی خود، همهٔ نمونه‌های سه ماه گذشته را علامت بزنید و ببینید در حمایت یا مقاومت ظاهر شده‌اند یا نه. فقط الگوهایی را نگه دارید که در سطح‌ها جواب داده‌اند — این چک‌لیست کندلی شما می‌شود، همان‌طور که در دوره‌های خود تمرین می‌کنیم."),
    note=("This book is protected by copyright, so we don't share it as a file. It is available in English from bookshops and online stores, and Persian translations have also been published.",
          "این کتاب دارای حق نشر است، بنابراین آن را به‌صورت فایل منتشر نمی‌کنیم. نسخهٔ انگلیسی آن در کتاب‌فروشی‌ها و فروشگاه‌های آنلاین موجود است و ترجمهٔ فارسی آن نیز چاپ شده است."),
),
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
