# -*- coding: utf-8 -*-
"""Broker profiles for brokers.html (built by build-brokers.py). Text pairs are (English, Dari).

Facts are from the brokers' public information as of October 2026 and are written as
"from / about / up to" on purpose: brokers change conditions often, and the entity a
client is opened under (and therefore leverage, protection and payment methods) depends
on the client's country. Update CHECKED when you re-verify.
"""

CHECKED = ("December 2026", "دسمبر ۲۰۲۶")

# Regulation tiers used for the coloured badge on each broker.
TIERS = {
    "t1": ("Top-tier regulated", "نظارت سطح یک"),
    "mix": ("Top-tier + offshore", "نظارت سطح یک + آفشور"),
    "off": ("Offshore regulation only", "فقط نظارت آفشور"),
}

# Live broker profiles. Empty for now (owner's request, 2026-10-29): the page shows a
# "coming soon" box until the owner sends broker details. The previous 8 profiles (Exness, XM,
# IC Markets, Pepperstone, Tickmill, AvaTrade, Admirals, RoboForex) are kept in archive_2026-10.py
# and on the git branch archive/brokers-v1.
#
# Template for one broker (copy into the list and fill in; every text is (English, Dari)):
#
# dict(
#     id="exness",                          # used for the direct link /brokers.html#exness
#     name="Exness",
#     url="https://www.exness.com",         # official website
#     register_url="https://...",           # OPTIONAL: registration / sign-up link from the owner —
#                                           # shows an "Open an account" button (row + details).
#     color="#FFDE02", ink="#1A1A1A",       # logo-badge background / letter colour
#     tier="mix",                           # one of TIERS above, or None for no badge
#     tagline=("One-line summary.", "خلاصهٔ یک‌خطی."),
#     chips=[("From $10", "از ۱۰ دلار"), ("MT4 · MT5", "MT4 · MT5")],
#     clusters=[                            # boxes; icons: shield, coins, screen, wallet
#         (("Company & regulation", "شرکت و نظارت"), "shield", [
#             (("Founded", "تأسیس"), ("2008", "۲۰۰۸")),
#         ]),
#     ],
#     pros=[("…", "…")],
#     cons=[("…", "…")],
#     best=("Who it suits.", "مناسب چه کسی است."),
#     guides=[                              # OPTIONAL: step-by-step guides the owner sends (PDF and/or video),
#         dict(                             # files in assets/brokers/<id>/ — each gets a Download button
#             title=("Registration", "ثبت‌نام"),
#             desc=("…", "…"),
#             pdf="/assets/brokers/exness/exness-registration-guide.pdf",
#             video="/assets/brokers/exness/exness-registration-guide.mp4",   # + same-name .jpg poster
#         ),
#     ],
#     guides_lang=("in Dari", "به دری"),  # OPTIONAL: language of the guide files
# ),
#
# FORMAT FOR EVERY BROKER (owner, 2026-12-03): short company intro (tagline + "Company & regulation"),
# accounts & costs (spread, commission, swap, leverage), platforms, deposits & withdrawals, pros/cons,
# "Best for", the owner's registration link as `register_url` (shown as a big "Register now" button —
# never print the raw link), and the owner's step-by-step PDFs/videos as `guides` (downloadable).
# Use only the facts traders need from the broker's own material — not the whole brochure.
BROKERS = [
dict(
    id="tradertok",
    name="TraderTok",
    url="https://tradertok.com/",
    register_url="https://client.tradertok.com/#/auth/register?utm_campaign=xp1.G3GSAY3NX6&ad_group=LEVERATE",
    color="#D32F2F", ink="#FFFFFF",
    tier=None,                              # no regulation badge (owner, 2026-12-03)
    tagline=("Mauritius-licensed broker with MetaTrader 5, Farsi support and a $100 minimum deposit.",
             "بروکر دارای جواز موریشس با متاتریدر ۵، پشتیبانی فارسی و حداقل واریز ۱۰۰ دلار."),
    chips=[("From $100", "از ۱۰۰ دلار"), ("MT5", "MT5"), ("0 commission", "بدون کمیسیون")],
    clusters=[
        (("Company & regulation", "شرکت و نظارت"), "shield", [
            (("Company", "شرکت"), ("Amber Rock Trader Ltd", "Amber Rock Trader Ltd")),
            (("Regulator", "ناظر"), ("Financial Services Commission (FSC), Mauritius — licence GB24203892",
                                     "کمیسیون خدمات مالی موریشس (<bdi>FSC</bdi>) — جواز <bdi>GB24203892</bdi>")),
            (("Founded", "تأسیس"), ("2025", "۲۰۲۵")),
            (("Markets", "بازارها"), ("Forex, CFDs, indices, commodities and crypto", "فارکس، CFD، شاخص‌ها، کالاها و کریپتو")),
            (("Support", "پشتیبانی"), ("Farsi support on WhatsApp; also English and other languages",
                                      "پشتیبانی فارسی در واتساپ؛ همچنین انگلیسی و زبان‌های دیگر")),
        ]),
        (("Accounts & costs", "حساب‌ها و هزینه‌ها"), "coins", [
            (("Account types", "انواع حساب"), ("Cent and STP", "سنت (Cent) و STP")),
            (("Spread", "اسپرد"), ("From 1.8 pips (both accounts)", "از ۱.۸ پیپ (هر دو حساب)")),
            (("Commission", "کمیسیون"), ("Zero", "صفر")),
            (("Swap (overnight fee)", "سواپ (بهرهٔ شبانه)"), ("Zero on the Cent account", "صفر در حساب سنت")),
            (("Maximum leverage", "حداکثر لیوریج"), ("Up to 1:1000", "تا ۱:۱۰۰۰")),
            (("Which account?", "کدام حساب؟"), ("Cent: new traders, or testing a strategy with small real amounts. STP: beginners and more experienced traders who want normal trade sizes.",
                                               "سنت: برای تازه‌کارها یا آزمایش استراتژی با مبالغ کوچک واقعی. STP: برای تازه‌کارها و معامله‌گران باتجربه‌تر که حجم معاملهٔ عادی می‌خواهند.")),
        ]),
        (("Platforms", "پلتفرم‌ها"), "screen", [
            (("MetaTrader 5", "متاتریدر ۵"), ("Desktop and mobile app", "نسخهٔ دسکتاپ و اپلیکیشن موبایل")),
            (("WebTrader", "وب‌تریدر"), ("Trade in the browser — nothing to install", "معامله در مرورگر — بدون نیاز به نصب")),
            (("Tools", "ابزارها"), ("80+ indicators, 21 timeframes, Expert Advisors (EAs), one-click trading",
                                  "بیش از ۸۰ اندیکاتور، ۲۱ تایم‌فریم، اکسپرت (EA)، معامله با یک کلیک")),
        ]),
        (("Deposits & withdrawals", "واریز و برداشت"), "wallet", [
            (("Minimum deposit", "حداقل واریز"), ("$100", "۱۰۰ دلار")),
            (("Deposit method", "روش واریز"), ("Crypto, e.g. USDT on the TRON network (TRC-20); other networks are listed in the client area",
                                              "ارز دیجیتال، مثلاً تتر در شبکهٔ ترون (<bdi>USDT TRC-20</bdi>)؛ شبکه‌های دیگر در پنل کاربری فهرست شده‌اند")),
            (("How to deposit", "نحوهٔ واریز"), ("Client area → Deposit → choose your account and network → send to the address shown → upload the transfer receipt",
                                                "پنل کاربری ← <bdi>Deposit</bdi> ← انتخاب حساب و شبکه ← ارسال به آدرس نمایش‌داده‌شده ← آپلود رسید انتقال")),
            (("Withdrawals", "برداشت"), ("Requested from the client area (Withdrawals menu)", "از پنل کاربری، از منوی <bdi>Withdrawals</bdi>، درخواست می‌شود")),
        ]),
    ],
    pros=[("Farsi-speaking support on WhatsApp", "پشتیبانی فارسی‌زبان در واتساپ"),
          ("Low $100 minimum deposit and zero commission", "حداقل واریز پایین ۱۰۰ دلار و بدون کمیسیون"),
          ("MetaTrader 5 on desktop, mobile and the web", "متاتریدر ۵ روی دسکتاپ، موبایل و وب"),
          ("Cent account with zero swap — practise with small real amounts", "حساب سنت با سواپ صفر — تمرین با مبالغ کوچک واقعی"),
          ("Step-by-step Dari guides: registration, deposit and connecting to MT5 (below)", "راهنمای قدم‌به‌قدم به دری: ثبت‌نام، واریز و اتصال به متاتریدر ۵ (پایین)")],
    cons=[("Offshore regulation only (FSC Mauritius) — less client protection than top-tier regulators", "فقط نظارت آفشور (<bdi>FSC</bdi> موریشس) — حمایت از مشتری کمتر از ناظران سطح یک"),
          ("A young company (founded 2025) with a short track record", "شرکت جوان (تأسیس ۲۰۲۵) با سابقهٔ کوتاه"),
          ("Spreads from 1.8 pips are wider than raw-spread accounts at bigger brokers", "اسپرد از ۱.۸ پیپ، بیشتر از حساب‌های Raw Spread بروکرهای بزرگ‌تر است"),
          ("Leverage up to 1:1000 is very risky — beginners should use much lower leverage", "لیوریج تا ۱:۱۰۰۰ بسیار پرریسک است — تازه‌کارها باید لیوریج بسیار کمتری استفاده کنند"),
          ("Deposits are mainly in crypto — double-check the network and address before you send", "واریز عمدتاً با ارز دیجیتال است — پیش از ارسال، شبکه و آدرس را دوباره بررسی کنید")],
    best=("Afghan traders who want Farsi support, a low starting deposit and MT5. Start with the Cent account and small trade sizes, and test a withdrawal early.",
          "معامله‌گران افغان که پشتیبانی فارسی، واریز اولیهٔ کم و متاتریدر ۵ می‌خواهند. با حساب سنت و حجم کوچک شروع کنید و زود یک برداشت را آزمایش کنید."),
    guides=[
        dict(title=("1 · Register an account", "۱ · ثبت‌نام"),
             desc=("Create your TraderTok profile step by step: name, email, password and email verification.",
                   "ساخت پروفایل تریدرتاک قدم‌به‌قدم: نام، ایمیل، پسورد و تأیید ایمیل."),
             pdf="/assets/brokers/tradertok/tradertok-registration-guide.pdf",
             video="/assets/brokers/tradertok/tradertok-registration-guide.mp4"),
        dict(title=("2 · Open a real account & deposit", "۲ · ساخت اکانت ریل و واریز"),
             desc=("Create a real account in the Wallet, find your MetaTrader account number and password, and deposit with crypto (USDT).",
                   "ساخت اکانت ریل در Wallet، پیدا کردن نمبر اکانت و پسورد متاتریدر، و واریز با ارز دیجیتال (تتر)."),
             pdf="/assets/brokers/tradertok/tradertok-real-account-and-deposit-guide.pdf",
             video="/assets/brokers/tradertok/tradertok-real-account-and-deposit-guide.mp4"),
        dict(title=("3 · Connect your account to MetaTrader 5", "۳ · اتصال اکانت به متاتریدر ۵"),
             desc=("Install MetaTrader 5 (mobile or desktop), find the server “Amber Rock Trade Ltd” and log in with your account number and password.",
                   "نصب متاتریدر ۵ (موبایل یا دسکتاپ)، پیدا کردن سرور «<bdi>Amber Rock Trade Ltd</bdi>» و ورود با نمبر اکانت و پسورد."),
             pdf="/assets/brokers/tradertok/tradertok-connect-metatrader5-guide.pdf",
             video="/assets/brokers/tradertok/tradertok-connect-metatrader5-guide.mp4"),
    ],
    guides_lang=("in Dari", "به دری"),
),
]
