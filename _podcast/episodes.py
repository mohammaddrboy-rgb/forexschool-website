# -*- coding: utf-8 -*-
"""Podcast episodes for podcast.html (built by build-podcast.py). Newest episode first.

To add an episode: put the mastered MP3 and its cover (1400x1400 JPG) in assets/podcast/, copy the dict
below, fill it in (text pairs are (English, Dari)), then run:
    python build-podcast.py && python build-fa.py && python build-geo.py
`seconds` and `bytes` come from the MP3 (ffprobe / file size).
"""

SHOW = {
    "title": ("Forex School Podcast", "پادکست مکتب فارکس"),
    "host": ("Mohammad Akhondzadeh", "محمد آخوندزاده"),
    "cover": "/assets/podcast/show-cover.jpg",
}

EPISODES = [
dict(
    num=6, date="2026-11-30", seconds=400, bytes=5041648,
    audio="/assets/podcast/forex-school-podcast-e06.mp3",
    cover="/assets/podcast/e06-cover.jpg",
    title=("The Swiss franc: the safe-haven currency", "فرانک سوئیس و لقب پناهگاه امن"),
    sub=("Why investors turn to the franc in times of crisis", "چرا سرمایه‌گذاران در زمان بحران به فرانک پناه می‌برند"),
    desc=("When markets panic, money often flows into the Swiss franc. In this episode of the Forex School Podcast, Mohammad Akhondzadeh explains why the franc is called a “safe haven” and what that means for forex traders.",
          "وقتی بازارها دچار ترس می‌شوند، پول اغلب به سوی فرانک سوئیس می‌رود. در این قسمت از پادکست مکتب فارکس، محمد آخوندزاده توضیح می‌دهد که چرا به فرانک «پناهگاه امن» می‌گویند و این موضوع برای معامله‌گران فارکس چه معنایی دارد."),
),
dict(
    num=5, date="2026-11-30", seconds=296, bytes=3775805,
    audio="/assets/podcast/forex-school-podcast-e05.mp3",
    cover="/assets/podcast/e05-cover.jpg",
    title=("The US dollar and its nickname “Greenback”", "دالر آمریکا و لقب گرین بک"),
    sub=("Where the dollar's nickname comes from and its role in forex", "ریشهٔ لقب دالر و جایگاه آن در بازار فارکس"),
    desc=("Traders often call the US dollar the “Greenback”. In this episode of the Forex School Podcast, Mohammad Akhondzadeh tells the story behind the nickname and explains why the dollar sits at the centre of the forex market.",
          "معامله‌گران اغلب دالر آمریکا را «گرین بک» صدا می‌زنند. در این قسمت از پادکست مکتب فارکس، محمد آخوندزاده داستان این لقب را بیان می‌کند و توضیح می‌دهد که چرا دالر در مرکز بازار فارکس قرار دارد."),
),
dict(
    num=4, date="2026-11-30", seconds=330, bytes=4178735,
    audio="/assets/podcast/forex-school-podcast-e04.mp3",
    cover="/assets/podcast/e04-cover.jpg",
    title=("Why is GBP/USD called “Cable”?", "چرا به جفت ارز پوند-دالر کیبل می‌گویند؟"),
    sub=("The story behind the nickname of the pound–dollar pair", "داستان لقب جفت ارز پوند و دالر آمریکا"),
    desc=("GBP/USD is one of the most traded pairs in the world — and traders simply call it “Cable”. In this episode of the Forex School Podcast, Mohammad Akhondzadeh explains where this nickname comes from.",
          "پوند-دالر یکی از پرمعامله‌ترین جفت ارزهای جهان است — و معامله‌گران آن را به سادگی «کیبل» می‌نامند. در این قسمت از پادکست مکتب فارکس، محمد آخوندزاده توضیح می‌دهد که این لقب از کجا آمده است."),
),
dict(
    num=3, date="2026-11-30", seconds=450, bytes=5609040,
    audio="/assets/podcast/forex-school-podcast-e03.mp3",
    cover="/assets/podcast/e03-cover.jpg",
    title=("Gambler vs. trader", "قمارباز در برابر تریدر"),
    sub=("The difference between gambling and professional trading in forex", "تفاوت قمار و معامله‌گری حرفه‌ای در بازار فارکس"),
    desc=("From the outside, a gambler and a trader can look the same — both put money at risk. In this episode of the Forex School Podcast, Mohammad Akhondzadeh explains what really separates them, and how to make sure you trade like a professional, not a gambler.",
          "از بیرون، قمارباز و تریدر شاید شبیه هم به نظر برسند — هر دو پول خود را در معرض ریسک قرار می‌دهند. در این قسمت از پادکست مکتب فارکس، محمد آخوندزاده توضیح می‌دهد که چه چیزی واقعاً این دو را از هم جدا می‌کند و چطور مانند یک حرفه‌ای معامله کنید، نه یک قمارباز."),
),
dict(
    num=2, date="2026-11-13", seconds=417, bytes=5127858,
    audio="/assets/podcast/forex-school-podcast-e02.mp3",
    cover="/assets/podcast/e02-cover.jpg",
    title=("The 1–2% risk rule", "قانون ریسک ۱ تا ۲ درصد"),
    sub=("Why this rule can save your trading account", "چرا این قانون نجات‌دهنده هست"),
    desc=("At the start, your goal isn't growth — it's survival. If you survive, there will always be a chance to grow. In this episode of the Forex School Podcast, Mohammad Akhondzadeh explains the 1–2% risk rule and why it can save your trading account.",
          "هدف شما در ابتدا، رشد نیست — بقا است. اگر زنده بمانید، فرصت رشد همیشه هست. در این قسمت از پادکست مکتب فارکس، محمد آخوندزاده قانون ریسک ۱ تا ۲ درصد را توضیح می‌دهد و اینکه چرا این قانون می‌تواند حساب معاملاتی شما را نجات دهد."),
),
dict(
    num=1, date="2026-11-01", seconds=1125, bytes=13634775,
    audio="/assets/podcast/forex-school-podcast-e01.mp3",
    cover="/assets/podcast/e01-cover.jpg",
    title=("Why do most beginner traders lose money?", "چرا اکثر معامله‌گران تازه‌کار ضرر می‌کنند؟"),
    sub=("The three main reasons new traders lose in the forex market", "سه علت اصلی ضرر‌ده بودن تریدرهای تازه‌کار در بازار فارکس"),
    desc=("Most people who start trading forex lose money in their first months. In this first episode of the Forex School Podcast, Mohammad Akhondzadeh explains the three main reasons beginner traders lose — so you can recognise them early and avoid them.",
          "بیشتر کسانی که معامله در فارکس را شروع می‌کنند، در ماه‌های اول ضرر می‌کنند. در نخستین قسمت پادکست مکتب فارکس، محمد آخوندزاده سه علت اصلی ضرر‌ده بودن تریدرهای تازه‌کار را توضیح می‌دهد — تا بتوانید آن‌ها را زود بشناسید و از آن‌ها دوری کنید."),
),
]
