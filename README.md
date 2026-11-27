# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/minhvo7332/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/minhvo7332/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Friday 27 November 2026: 35 stories, 6 continents, one front page and a map v1

A single image summing up the world's news of Friday 27 November 2026,
drawn as a newspaper front page. The masthead carries the date and the
story count; the lead is the Gulf under fire — a drone strike blamed on
Iran kills two Italians in Kuwait, and a Houthi projectile sets Saudi
Arabia's Jazan refinery alight, one Nepali worker dead, Brent at $94.61 —
illustrated with the burning refinery; below it, Trump tells Putin to
pull back in Europe beside NATO chief Rutte at Mar-a-Lago; a plotted
world map sits beside them; three features follow (the Thanksgiving
storm that postponed the 100th Macy's parade, the market rally as tariff
fears fade, Black Friday opening worldwide); then a dense grid of 30
further stories. 35 stories in all, across six continents (North and
South America, Europe, Africa, Asia, Oceania).

## Run it

```sh
python3 main.py
```

## Building it

```sh
python3 draw_image.py   # paints entry.png (1024x1024, deterministic)
python3 main.py         # copies entry.png to $MAKEFUN_OUTPUT_DIR
```

`main.py` only copies the baked-in bytes, so repeated runs are
byte-identical. The drawing is pure Pillow; the delivery program is
standard library only. No network, no randomness, no model calls ($0).

## Stories in the picture

- Lead (1–2): Gulf under fire — Kuwait drone strike (2 Italians dead,
  Iran blamed, denies it), Houthi projectile hits Jazan refinery (1
  Nepali worker dead, Brent $94.61 +3.5%); Trump tells Putin to pull
  back in Europe, with NATO chief Rutte at Mar-a-Lago.
- Features (3–5): Thanksgiving storm postpones the 100th Macy's parade
  (a first), 800,000+ without power, 1,000+ flights hit; stocks climb
  as the tariff salvo proves milder, Nvidia $149.30; Black Friday opens
  worldwide, Cyber Monday on 30 Nov.
- Grid (6–35): Hamas weighs its reply after Israel kills 10 in Gaza;
  Russian missiles hit a Kyiv shopping centre (7 hurt), Ukraine hits 5
  Russian warplanes; Congo Ebola passes 12,021 cases, 5,904 dead;
  Nepal declares 4,000 landslide missing dead; Bangkok oil depot blast
  (9 hurt); Ibiza tanker capsizes (1 dead); UK migration lowest since
  1997; UK train knifeman guilty of trying to murder 14; France's
  mainstream faces a presidential debacle; Depardieu to stand trial;
  bomb threats hit German and Danish schools; Russia accuses Estonia;
  China sentences an official to death for spying; China's drones
  reshape Asia's militaries; Kim says denying N. Korea's nukes means
  war; Gukesh–Sindarov marathon Game 3 draw; India's top court quashes
  the Anand Mohan release; murder-accused politician's 400,000-guest
  wedding; Indonesia gold-mine flood (13 dead); Kenya halts a US-backed
  Ebola facility; Egypt buys 100 S. Korean FA-50 jets; Myanmar defies
  parts of the ICJ ruling; NZ final count — coalition 67 of 131;
  Australia braces for bushfire season; NZ v India Test and the U17
  World Cup; Pope Francis diaries; UN: 47,000 women killed by relatives
  in 2025; Musk promises every US child two SpaceX shares; Belgium
  opens Europe's biggest satellite factory; 300+ Russians killed
  backing Mali's junta.
