# Masters Class — slide generator (DRAFT, not published on the website)

Owner request (2026-12-23): a third, very practical course after Basic (13) and Advanced (21), all slides in Dari.
Status: **draft for the owner's review — do not publish/upload anything until the owner approves.**

- `l00.py` overview deck, `l01_04.py` / `l05_08.py` / `l09_12.py` = the 12 lessons (content as data).
- `engine.py` = python-pptx renderer (RTL Dari, Vazirmatn font, navy + orange/teal/gold per part,
  clickable quiz answers, progress bar). Charts are drawn from close-price paths (`path_to_candles`).
- Build: `cd _masters && python3 -c "from engine import build_lesson; from l01_04 import L01; build_lesson(L01,'out.pptx')"`
- Preview: `render.sh deck.pptx` (LibreOffice → PDF → PNG contact sheet). Needs Vazirmatn installed (`npm pack vazirmatn`).
- The owner may send a sample of their current lesson PPT — then restyle `engine.py` to match.
