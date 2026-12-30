# Hook 11: original post

Relationship: [link in author self-reply] — author reply https://x.com/liutauras_liu/status/2137550200118116658
Short URL: https://t.co/PH7usk0DzN
URL: https://x.com/joshpuckett/status/2092384622844019089

- Post: https://x.com/joshpuckett/status/2092384622844019089
- Author: joshpuckett (@joshpuckett)
- Published: 2026-08-25 06:52:23 PM EDT
- Metrics at retrieval: bookmark_count: 1096, impression_count: 38371, like_count: 1265, quote_count: 2, reply_count: 27, repost_count: 43
- Saved media: `../post-media/hook11-1-13_2092377716675022848.mp4` — [media attached to original post linked in author self-reply] hook 11
- URL entity: https://t.co/VYv96p2YbI → https://x.com/joshpuckett/status/2092384622844019089/video/1

### Full text

Here's an actual design engineering tip:

Safari sucks at updating multiple WebGL video textures in the same frame, especially during interactions or animations on initial page load.

To keep things buttery you'll wanna pause texture uploads during motion e.g: 

isMoving ? holdLastFrame() : gl.texImage2D(video)
