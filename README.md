# Magistics website, all pages for the launch (27 Dec 2026)

Home, Events, Community, Spotlight, Partners, About, Code of conduct, Privacy, and a page for wrong links.

One folder of plain files. No framework, no build step. Everything is in it, also the 3D library (Three.js 0.180, `js/three`, MIT licence), so a visit asks no other company for anything.

Run it: open a terminal in `site` and type `python -m http.server 8000`, then open http://localhost:8000. Opening index.html by double click does not work, because the browser blocks modules from a file. Add #events, #community, #spotlight, #partners, #about, #conduct or #privacy to that address to open a page directly. #report opens the code of conduct where someone can report something, #yours opens the privacy page where someone can ask for their data. Any other word after the # opens the page for wrong links, for example #evnts.

## Home, the story
A red line draws the logo, the door in it opens, you walk in.
1. MAGISTICS: so close to a wet black stone that you only see a steel letter and drops. A finger on the screen is a lamp.
2. EVENTS: the stone is huge, one person with a lamp stands at its foot.
3. COMMUNITY: a stone that hangs in the air, water falls from its tip, he stands under it.
4. PARTNERS: a light runs up the stone and reads the word.
5. ABOUT: a low light throws his shadow on the stone, twice his size.
6. KEEP WALKING.
7. A BRAND EVERYONE CAN BELONG TO: from one spot the four stones are the logo, light breaks through, and the people who stood in the dark all along become visible.

Then: one sentence, the logo taken apart (one page per stone, tap it), THERE'S A SPOT FOR YOU with someone in the open door, footer.

## Events, the story
It opens from the menu and from the EVENTS stone on Home. Scrolling moves the sun.
1. ONE DAY WITH US: the stone before sunrise, someone with a lamp at its foot. Four words are cut right through the stone, each at the angle of its own hour.
2. TECH, DESIGN, CULTURE: when the sun reaches an hour, its light falls through the letters and writes the word on the floor. It is worked out as real light, nothing is painted there. From high above, the shadow of the stone is the EVENTS piece of the logo.
3. EVERY EVENT GETS A STONE: the sun sets, the stone opens at its cuts. HACKINVERSE, then WORKSHOPS.
4. THE THIRD IS STILL FREE: its red light writes YOURS. A tap on the floor leaves a small lamp, it stays there in the same browser. Two ways on: join on WhatsApp, write to us.

## Community, the story
It opens from the menu and from the COMMUNITY stone on Home.
1. ONE LIGHT CAN'T LIFT IT: the stone lies in black water like a mountain. One person with a lamp, one thin line of light, and nothing moves.
2. The number on the page is the real count of lights in the scene. Each one is a person, each lamp sends one line up to the stone, and together they raise it to the angle of the logo.
3. THE OTHER HALF IS PEOPLE: the stone is one half of a square, the light is the other half.
4. EVERY LINE IS SOMEONE: you walk between the people. A finger stops the lines and plays them like strings (sound on).
5. WHERE WE TALK: WhatsApp, Discord, code of conduct.
6. The stone opens at its cut. SPOTLIGHT slides out and all lights meet on it. The button or a tap on the slab opens the page.
7. THE NEXT LIGHT IS YOURS: a tap sends the red light up. It stays on in the same browser.

## Spotlight, the story
Its own page, one stone for each work of the week, ten in a ring around a thousand people. The works come first.
1. Their lights write SPOTLIGHT above the ring. The works of the week already hang on the stones.
2. You fly over the wall and over the crowd, down to the first stone. Its work hangs there, with title, name, domain and link. Then you walk from stone to stone. A tap on the picture opens the work.
3. While fewer than ten works are in, the walk ends at an open place with YOUR WORK on it. Without any works that open place is the only stop, and the words say YOUR WORK HANGS HERE.
4. YOUR WORK CAN BE NEXT: you go back over the crowd, the works go dark, only the empty frames are left. From here on the page shows how a work gets on a stone.
5. MAKE A CHAIR, WRITE A SONG, BUILD A ROBOT, SEW A DRESS, TELL A STORY: the same thousand lights draw each thing in the air. A finger pushes them apart. IF YOU MADE IT, IT COUNTS.
6. SEND IT IN: they become a paper plane.
7. THE COMMUNITY PICKS: seen from above, every light is a vote.
8. NOW SHOW US YOURS: a red frame with a white plus. One button: send your work (a mail with the points already in it).
9. PAST WEEKS: the older works, as a list.

## Partners, the story
It opens from the menu and from the PARTNERS stone on Home.
1. THEY STOOD WITH US: red hot metal is poured on top of the stone and runs down its slope.
2. It fills one partner name after another. Each name glows, cools, and stays as steel.
3. THERE'S ROOM FOR MORE: you walk once around the stone. Front: people with lamps (back an event). Right side: a lesson on the bare stone (run a workshop). Behind: T-shirts with your mark and an empty box (make merch).
4. PARTNER FOR A YEAR: someone walks past twelve lights and switches them on, one for each month.
5. THIS PLACE IS OPEN: the empty frame under the names, YOUR NAME. A finger on the letters fills them with hot metal. One button: write to us.

## About, the story
It opens from the menu and from the ABOUT stone on Home. Scrolling goes back in time and then forward again.
1. HOW IT STARTED: a raw block, as high as a house with eleven floors, not cut yet. 2026 stands on it in steel. A finger moves the light over the rock.
2. A red line runs around the year before, the raw layer lets go and slides into the water along the slope. What is left has the same shape and is about half as big: 2025. The same again for 2024 and 2023. Fewer people each time: everyone, a community, six friends, one.
3. SOMETHING OF HIS OWN: the last piece is as tall as a door. It is the ABOUT piece of the logo, the first stone.
4. MEET ABHIRUP: he sees himself in the polished stone. It is his photo, placed as far behind the stone as he stands in front of it, and the lamp lights it. A finger moves the lamp.
5. ONE PERSON, A TEAM OF SIX, A COMMUNITY, A BRAND EVERYONE CAN BELONG TO: the layers come back out of the water, one after the other, and the people with them.
6. THEY RUN IT TOGETHER: the team steps out of the crowd, each with a lamp. You walk through between them to the first stone, and it shows one face after another, in the same light and size as his. The small lamps under the name jump to a person.
7. SIDE BY SIDE: all twelve on one wall with their names. A tap on a face goes back to that person. The address #team opens this part.
8. THE NEXT LAYER IS STILL OPEN: red lines draw 2027 around the whole block. One button: join on WhatsApp.

He is always the one in the light kurta, like in his photo.

Order of the team: he first, then everyone whose role starts with "Leads" by first name, then the others by first name. Someone new in the team: one more line in index.html (the list with id="crew") and three pictures in img/team: name.webp (640 x 640, on black), name-n.webp (320 x 320, which way each part faces) and name-s.webp (the face for the wall). The scripts in make/team make them from a photo. The film gets longer by itself.

## The end of every page
MAGISTICS as nine giant split stones in still black water, a line of light set into each one, people with lamps at their feet. Letter after letter lights up, red first, then white. A finger on a letter makes it flare, a finger on the water makes rings. The links are there at once. Text pages and phones without 3D show a picture of it (img/foot.webp).

How it is made: the scene is built by a program (make/night/scene.py, needs `pip install bpy svgpathtools shapely OpenEXR oidn`) and worked out once by Blender's film renderer, with the light of every letter and of the lamps in its own layer. make/night/pack.py saves the layers to img/night (p for phones, w for wide screens). js/foot.js puts them together live and adds water, sparks, mist, dust, glow and colour. make/night/render.sh does all of it again, about 12 minutes. The letters come from the logo file: make/wmfit.py finds the outline, make/wm.py writes it for the sparks. The footer draws sharper than the films, because it is a light scene (sharp() in js/main.js).

## The page for wrong links, the story
It opens when an address doesn't exist: a typing mistake, an old link.
1. THIS PAGE ISN'T HERE: a low red sun behind the logo, one stone is missing. One person with a lamp stands where the lines of light between the stones cross on the floor.
2. The missing stone comes up out of the water and closes the logo. The evening goes out.
3. BUT WE ARE: lamps go on all around that person, the nearest first. The light breaks through the logo. Every stone can be tapped, and all pages are listed.

It understands what people type. The list is in `js/near.js`:

| Typed | What happens |
|---|---|
| magistics.in/events | Events opens |
| /sponsors, /team, /join, /workshops, /rules and more like that | the page they mean opens |
| /evnts | "Did you mean Events?" with a button, and the missing stone is the EVENTS stone |
| /contact, /mail | "You can reach us by mail." with a button |
| anything else | "The link may be old, or a letter is missing." with a button to Home |

How it works: the host answers an unknown address with `404.html`. That file sends the visitor on to `/#name`, and the site does the rest. Vercel, Netlify, Cloudflare Pages and GitHub Pages use `404.html` by themselves. On a host with Apache (cPanel, Hostinger and others) put one line into a file named `.htaccess` next to `index.html`: `ErrorDocument 404 /404.html`. Without scripts, `404.html` shows a still picture, the same words and a button to Home.

Everywhere except on magistics.in the last line of the footer has a small link, "Preview: a wrong link". It is only there to look at this page before the launch.

## Tab icon, home screen icons, share picture
| File | For |
|---|---|
| `favicon.ico`, `icons/icon.svg` | the tab. The white logo on black, so it shows on light and dark tabs. The gaps between the pieces are wider here than in the real logo, or they would close at this size |
| `icons/apple-touch-icon.png` | the home screen of an iPhone |
| `icons/icon-192.png`, `icons/icon-512.png`, `icons/icon-mask.png`, `manifest.json` | the home screen of an Android phone. The mask one has more room around it, because Android cuts it round |
| `share.jpg` | the picture under a shared link in WhatsApp, LinkedIn, Discord, X and others. 1200 x 630 pixels, 115 KB. WhatsApp wants less than 600 KB |

The icons are drawn by `make/icons.py` (`pip install cairocffi pillow shapely`, then `python make/icons.py`). The share picture is a shot from the end of the Home film.

The title, the sentence and the address of the share picture stand in the first lines of `index.html` (og:title, og:description, og:image). The address must be a full one, so it says https://magistics.in/share.jpg and works from the day the site is online there. If the site ever gets another address, change it in four places: canonical, og:url, og:image and the last lines of `js/main.js`.

## The two text pages
Code of conduct and Privacy. Only words, no scene. On the first one every rule is a line of light that fills while you scroll, on the second a stone slides off the words. Who opens one of them directly loads 17 small files and no scene. The rest comes when they go on to another page.

**The code of conduct page is the short version** of the [Magistics Community Code of Conduct](https://app.notion.com/p/Magistics-Community-Code-of-Conduct-2ce4d7cdc44f8067b3e5d3d6bddb98d7), version 1.0. The full text counts. Change it there first, then here, and then the version and the date in the last part of the page. The address with #report is good for a pinned message in the groups.

**The privacy page says what is true today.** Change it in the same step when one of these changes:

| This changes | Then |
|---|---|
| A Google Sheet for Spotlight (`SHEET` in `js/week.js`), or pictures from other sites | say that the browser asks Google, or that site, for them |
| A visitor counter, ads, embedded videos or posts, fonts from somewhere else | "No cookies", "No ads", "No tracking" and "comes from this site" may not be true any more |
| A form on the site | say what it asks, why, and where it lands |
| Another mailbox than Gmail | say who stores the mails |
| The place where the site is hosted | name the company. Do this at launch |
| Magistics is registered | put its full name into the last line |
| Anything on the page | change the date in the last line |

It was checked against the site on 26 December 2026: a visit to every page, with a light left on Community and on Events, asks only its own server, sets no cookie, and stores two small things in the browser (`magistics-light`, `magistics-lights`).

## Before the site goes live
1. Put real works in place of the ten dummy works (see The works of a week).
2. Read the code of conduct and the privacy page once more, together with whoever answers the mails. The privacy page promises an answer within 30 days, and that a partner only gets someone's details with a yes from that person.
3. Put the host, the full name and the date into the privacy page.
4. Decide who reads the reports that come to magistics.contact@gmail.com, and who steps in when a report is about that person.
5. When it is online: open magistics.in/events and magistics.in/evnts. The first has to open Events, the second the page for wrong links.
6. Then send the link to yourself on WhatsApp and look at the picture. Apps keep a preview for a while. So if you ever change the picture, give it a new name (share-2.jpg) and put that name into og:image. Facebook can be told to look again: put the link into the [Sharing Debugger](https://developers.facebook.com/tools/debug/) and press Scrape Again.

## Where things are
| To change | File |
|---|---|
| Words, links | `index.html`. Each `.t` block is one moment. `data-w` = fades in from, to, fades out from, to, as part of the scroll |
| Type, colours, layout | `site.css` |
| Code of conduct, Privacy | their words stand in `index.html` (search for "Two pages that are only text"), their look is the last part of `site.css`, the light and the stones that slide off are in `speak()` in `js/main.js` |
| Home film: camera, light, walker, mood | `js/film.js` (tables WAY and MOOD) |
| Home, the logo taken apart, sparks, the open door | `js/mark.js` |
| Events film: the hours and words, sun, camera, floor, rays, slabs, lamps | `js/day.js` (tables HOURS, SUN, TINT, WAY, MOOD, SLABS, NAMES) |
| Community film: the stone, the count, the way through the crowd, light, camera | `js/lift.js` (tables PART, NAME, LANE, WAY, LK, LIT, MOOD) |
| Spotlight film: the ring, the works, the things in the air, votes, camera | `js/spot.js` (tables FIG, THING, WAY, BACK, LK, DK, MOOD). Times are in screens of scroll |
| Spotlight, the words and their times | `make/spotlight.py` writes them into `index.html` |
| The works of the week, past weeks, the sheet they can come from, how long the walk takes | `js/week.js`, `data/spotlight.json` |
| The ten dummy works | `make/dummy.py`, `img/dummy-*.webp` |
| Lines of light, the crowd far away | `js/rays.js` |
| Partners film: names, metal, camera, the four ways, the open place | `js/wall.js` (tables ROWS, FLOW, WAY, MOOD, POST) |
| About film: the block and its layers, the people of each year, light, camera, his photo | `js/first.js` (tables CUTS, WAY, SUN, SWEEP, LAMP, HE, WHO, THERE) |
| About, the words and their times | `index.html`. A narrator tells the story, never "I" or "we". (`make/about.py` made the first version, before the team was in it, and stops by itself now) |
| The page for wrong links: the missing stone, the sun, the people, the lamps, camera | `js/lost.js`. IN = when the stone is back in its place |
| Names people type, and what they open | `js/near.js` |
| The plain page the host shows for a moment | `404.html` |
| The T-shirts | `js/cloth.js` |
| Stone, steel, hot metal, drops, rubble | `js/stone.js` |
| Water, mist, dust, lamps, shadows, projector | `js/world.js` |
| People, splashes, sparks | `js/people.js` |
| Glow, focus, light shafts, colour, grain | `js/glass.js` |
| How fast the scroll moves through a story (slow while words are there) | `js/pace.js` |
| Loader, scroll, taps, menu, page change, sharpness | `js/main.js` |
| Sound (made in code, off until someone taps) | `js/sound.js` |

## Words, buttons and the short version
**Times.** `data-w` in index.html still says when a text comes and goes in the story. `js/pace.js` then bends the scroll around it: every text stays for at least one swipe, and between two texts there is at most about half a screen without words. `test/visit.py` walks a page swipe by swipe and counts the looks without a word.

**The button at the top** is `#act`. What it says on which page: `ACT` in `js/main.js`. No entry = Join on WhatsApp.

**The sound icon** stands in the top bar left of that button (`#snd` in index.html). It is drawn only in the directions of the logo: upright, level and its slope. A line through it = off, moving lines = on. Pages without sound (the short version, the two text pages) do not show it. `test/bar.py out.jpg` checks the bar on every page and size.

**Short version**: the same words with still pictures (`.flat`), for who wants to read and go. Someone who chose it also has `.short`, kept in the browser until the tab is closed. `test/short.py` walks through it.

**Layout of the short version.** `order()` in `js/main.js` puts a picture and its words into one `.row`, words without a picture into a `.list`, and the works of the week into `.works`. The look is at the end of `site.css`. Below 700 px everything is one column (works: two). From 700 px words stand left and pictures right. `test/space.py dir [WxH ...]` measures every page on every size: gaps, line lengths, small text, small tap areas, overlaps, anything cut off.

**Weak network.** Nothing is asked for only once: the script in the head of `index.html` does it for `<img>`, style sheet, typeface and program, `js/again.js` for everything the 3D needs. `test/drop.py full` and `test/drop.py short` let the first request of every file fail. Nothing may stay empty.

**Pictures stay in the browser for a day** (`vercel.json`). A picture that gets replaced needs a new name, or some visitors see the old one until the next day.

**A restless visitor**: `test/roam.py` opens every page by menu, links, back and reload, turns the phone, and takes the graphics away.

**First screens of the short version**: `HERO` in `js/main.js` (button, place of the light, text for screen readers), pictures from `make/heroes.py` as `img/hero-*.webp`.

**Names inside the logo**: on the stones `WORDS` in `js/film.js`, in the menu `.tags` in index.html. Both sit with the same space to every edge next to them. After a change run `make/stills.py home`, `make/stills.py lost`, `make/heroes.py film` and `make/share.py site/share.jpg`.

**The two Google Forms**: put the links into `"send"` and `"vote"` in `site/data/spotlight.json`. Then every Send button opens the form, a Vote button shows up, and the privacy page says that Google stores the answers.

## The works of a week
**Right now ten dummies hang there**, Dummy work 1 to 10, so everyone can see how it works. `"example": true` in the file makes the page say that they are dummies. When real works come in, put them in their place, take out `"example": true` and the dummy past week, and delete `site/img/dummy-*.webp`. With no works at all the page shows one open place, YOUR WORK.

Two ways to put in real works.

**By file.** `site/data/spotlight.json`:

```json
{"week": "1 to 7 March 2027",
 "works": [{"title": "", "name": "", "domain": "", "link": "https://...", "image": "img/name-of-the-picture.webp"}],
 "past": [{"week": "22 to 28 February 2027", "works": []}]}
```

**By Google Sheet, without code.** Make a sheet with the columns week, title, name, domain, link, image, one row for each work, the newest week on top. In Google Sheets: File, Share, Publish to web, that sheet, CSV. Put the address into `SHEET` in the first lines of `js/week.js`, once, and add one line to the privacy page, because from then on the browser asks Google for the works. After that the team only edits the sheet. A picture needs an https address that other sites may load. Tested with a table in this format, not yet with a real published sheet.

- Up to ten works a week, the rest is left out. A row needs a title and a name.
- Show a name only with a yes from that person.
- The page gets one stop for each work by itself: its picture on a stone, title, name, domain and link. Older weeks become a list under the film.
- A text of up to 80 letters fits as a title. Pictures: about 1200 pixels on the longer side, any shape, colours stay true. A work without a picture, or with one that can't be loaded, hangs as its title.
- The pictures are only loaded when someone opens Spotlight.

## A new thing the lights draw
1. `make/spot.py`: write it as lines in space (one function, see chair) and add it to THINGS. Then, in the folder that holds `make` and `site`: `pip install fonttools brotli` and `python make/spot.py`.
2. `js/spot.js`: add it to FIG (from which screen of scroll on) and to THING (how it is turned), and move the others so there is room.
3. `make/spotlight.py`: add its words with the same times and run it: `python make/spotlight.py`.

## A new page in the COMMUNITY stone
1. `make/lift.py`: add its name to STEEL and run it (same tools as above).
2. `js/lift.js`: give it a part in PART (its corners, tip of the stone at 0,0) and a place in NAME. All parts together are the COMMUNITY piece, so a new one means a new cut.
3. `js/lift.js`: a stop for the camera in WAY. `index.html`: its caption and button.

## A new event in the stone
1. `make/day.py`: add its name to STEEL (last lines of the file, same as the other two). Then, in the folder that holds `make` and `site`: `pip install fonttools brotli` and `python make/day.py`.
2. `js/day.js`: give it a slab in SLABS (its corners in the units of the logo) and a place in NAMES. The three slabs together are the EVENTS piece, so a new one means a new cut.
3. `js/day.js`: add its stop for the camera in WAY.
4. `index.html`: add its caption in the same style, with `data-w` at the same part of the scroll.

A new word on the floor works the same way: its letters in `make/day.py` (light), one more line in HOURS. The stone has room for four rows.

## About: a new year, another photo, the team
**A new year.** 2027 is only red lines until it is over. Then: add 2028 to YEARS in `make/first.py` and run it (same tools as above), add 2027 to YEARS and a size to SIZE in `js/first.js`, give it a line in CUTS and a stop for the camera in WAY, and its words in `index.html`.

**Another photo.** Put it at `make/face/src.jpg` and delete `mask.png` and `fore.png` next to it. `lm.json` holds 478 points of the face, from the free MediaPipe face model. Then run `python make/face.py`. It cuts him out and works out which way each part of the face looks, so the lamp can light it.

**The team.** The list with `id="crew"` in `index.html`. The sentence under a face is made from the role: "Leads Tech" becomes "Atrika leads tech.", "Tech" becomes "Rahul works on tech." (`says` in `js/team.js`).

The facts on this page come from his own words and from his article Birth of Magistics on abhirupdatta.in.

## A new partner
1. `make/names.py`: add the name to NAMES. Then, in the folder that holds `make` and `site`: `pip install fonttools brotli` and `python make/names.py`.
2. `js/wall.js`: add a row in ROWS (name, height on the stone in metres). Move the other rows so there is room.
3. `js/wall.js`: add its two lines in FLOW (when the metal reaches the name, when it leaves) and a stop for the camera in WAY.
4. `index.html`: add its caption in the same style, with `data-w` at the same part of the scroll.

## Rules of the brand
Black, stone, steel, white text. Red #E0202A only as light, one red button per screen. One typeface (Anek Latin, open licence), thin wide capitals. Everything that slants does it at 41 degrees, the slope of the logo. Magistics is for everyone and every domain, so no line limits it to a list.

## Good to know
- hackinverse-s1.magistics.in is the site of HackInverse 1.0 only. Every link to it says HackInverse 1.0. Without a number, HackInverse means the whole series and has no link.
- Tap the logo five times to see frames per second and sharpness.
- The page picks its own sharpness when it opens and changes it while it runs.
- The first scene opens alone. The others load quietly in the background after that. With data saver on they load only when their page is opened.
- No 3D on the device, or less motion asked for: still pictures, same words, same links.
- The body shapes are CC0 (MakeHuman), the walk is CC0 (Quaternius). `data/me.json` is one of these figures too, only loaded for About.
- The T-shirts are real cloth: `make/cloth/shirt.c` hangs them on a hanger, `make/shirt.py` packs the result. Only needed if the cut of the shirt changes.
- The people far away are the same bodies with few triangles (`make/far.py`). Close to the camera full figures stand in for them.
