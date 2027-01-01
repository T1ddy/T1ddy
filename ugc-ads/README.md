# AI product video ads, sold as a five-opening test

One product, one ad, five openings. Only the opening changes, so the client can see which one works.

- `samples/` five finished ads for a made-up candle brand
- `samples/vi-da-ca-phe.mp4` a Vietnamese sample for a made-up iced coffee brand (`studio/vi.html`, `node render-vi.js`)
- `studio/` the renderer
- `site/` the page to send to brands
- `board/` the private work board (its data is stored with the page, not here)

## Make a pack for a client

1. Collect a product link, photos and claims the client can prove.
2. Write five openings (pain, curiosity, result, comparison, myth) and one shared middle. Get them approved.
3. Generate the voice as one recording: the five openings, then the middle, with a pause between each. Save it as `studio/voice.mp3`.
4. Put the word times in `studio/pack.json` and set the start and end of each opening and of the middle.
5. Draw the product scenes in `studio/ad.html` (the `S` object). The current ones are candles.
6. `cd studio && python3 bed.py && node render.js still sheet.jpg`, look at the sheet, then `node render.js`.
7. Watch every ad with sound before sending it.

## Rules

- No fake reviews, and no AI person posing as a customer.
- Only claims the client can prove.
- Label AI content where the platform asks for it. Turn the label on in the ad account too.
- Payment before production.

## Prices

Test pack $199. Monthly plan $600 for two packs. Five monthly clients and seven packs come to $4,393 a month, before costs.
