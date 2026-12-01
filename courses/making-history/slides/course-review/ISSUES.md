# course-review: open issues

Built 2026-11-28 for 16.1, the course wrap-up. It is the first image-review
deck: see "An image-review deck" in `courses/SLIDE-STYLE.md`, and the `.review`
and `.cards.four` rules in `assets/css/reveal-lecture-theme.css`.

## For the author to check

- **Which images the class actually saw.** The schedule links for
  `public-space` (11.1), `ai-future-of-history` (11.2), `history-of-medicine`
  (13.2) and `environmental-history` (14.1) are commented out. The deck assumes
  they were shown in class. If one wasn't, its images (Hodgin Hall, the
  Zimmerman photograph, Gast, Rothstein) are new to the room rather than
  recalled, and the "Weeks 9 and 11" and "Weeks 4 and 14" eyebrows say less.
  The portrait grid includes Loewen and Hayden from `public-space` on the same
  assumption.
- **The portrait grid** has the 42 authors on `schedule.md` with a photo.
  Troup and Siskind, with no photo found, are left off (see `images/README.md`). Most
  of the recent authors' photos are fair-use thumbnails, at your direction.
- **The timeline** counts the 42 works itemized on `schedule.md` by the
  year written or first published, not the edition assigned. The 10.2
  "Readings on AI and History" are not itemized there and are left out. Green
  and Troup is dated 1999 (first edition), the Smithsonian menu piece 2011, and
  "Why Study History?" 2026.
- **Bullets that go a step past the old slides.** The glosses this entry
  used to list (the Pledge "said in classrooms across the country," Hodgin
  Hall "a new building for a new university, and it looks it," David's oath)
  are gone after the plain-language pass of 2026-12-01.

## Decisions

- **The Jell-O ad replaces the Thanksgiving postcard (author's request,
  2026-12-01).** General Foods' "Cool, Colorful Jell-O Jewels!",
  *Ladies' Home Journal*, August 1949, chosen for the values it carries in
  its moment. Its explainer quotes the ad's own words ("thrifty bit of
  canned fruit," "lavish," "locked-in") and reuses Belasco p. 8 and the
  Shapiro line as checked for `food-history`. "Postwar" and the reading of
  color as display are the slide's own gloss. Siskind is no longer cited in
  the deck. Commons lists the ad as public domain; a 1949 periodical ad
  usually is for want of renewal, but that was not checked.

- **One explainer per picture; no pair slides (author's request,
  2026-11-30).** The side-by-side slides and the two-picture (and four-up)
  image-review slides are gone. Each bleed is followed by its own
  `.image-notes` slide with at most three bullets on what the picture should
  recall from the course; the pair is not compared on a slide. Each pair's
  old discussion question is in its second explainer's speaker notes, and
  the uses-of-history question is in the postcard's. Siskind's subtitle moved
  to the postcard, which retires the old "Fight 4 compares within one week"
  note. Tall pictures (Meissonier, *Bharat Mata*, Dunmore, Dunlap, the
  postcard) use `.image-notes.portrait`, a new rule in
  `reveal-image-slide.css` that caps them at 600px. The deck is now 53
  slides. The "Pairs" and "Side-by-side slide" decisions below are
  superseded.

- **Timeline slide full width (author's request, 2026-11-30).** The readings
  timeline spans the slide with only the takehome under it, using a one-off
  `section.chart` rule in `reveal-lecture-theme.css`. The question and the
  Carr compare moved into the speaker notes.

- **Explainer slides without captions; concepts, not weeks (author's
  requests, 2026-11-28).** The nine image-review slides have no figcaption;
  each old caption is in that slide's speaker notes. Eyebrows and arc cards
  name a concept instead of "Fight N · Weeks …", and compare labels name the
  writer. The "Which images the class actually saw" note below still uses
  weeks, for the author's checking only.

- **Opening and closing (author's request, 2026-11-28).** The title slide
  asks "What did this course make look normal?" and no longer lists the
  fights. The deck now ends (before the credits) on a `section.water` slide:
  Wallace's two fish, from Week 1, and "Sixteen weeks later, can you see it?"
  The fish lines were checked against two transcripts of the 2005 Kenyon
  speech (fs.blog; *More Intelligent Life*, 2008), not against the condensed
  video assigned. `section.water` is a one-off slide type, described in
  `reveal-lecture-theme.css`; it is not in `SLIDE-STYLE.md`.
  *Fish and speech bubbles (author's request, 2026-12-01):* the two lines
  are now speech bubbles over three drawn fish (`images/fish-*.svg`). On the
  first click the older fish's line goes and the fish swims up, over the
  young fish and off the left edge (it swims "the other way"); about two
  seconds later, once it has passed, the orange young fish answers. The
  second click shows "Sixteen weeks later".
  The lines are still real text, so a screen reader and a PDF export keep
  them. deck-check WARNs that two fish SVGs are under 1.5x; they are vector
  drawings, so the warning doesn't apply.

- **Captions and credits (author's rule, 2026-11-28).** Bleed `.caption`s
  span the slide and name maker, title and date only; no figcaption names a
  source or license; two closing `ul.credits` slides (pictures, portraits)
  carry attribution and links. The Zimmerman `p.cite` on the closing slide
  lost its archive reference for the same reason. The caption plate covers the
  1791 print's engraved title, which the caption translates.
- **Pairs (author's rule, 2026-11-28).** Two landscapes stack
  (`.two-up.stack`: Fights 1, 3, 5, 6, 8; Rothstein, nearly square, counts as
  landscape). Two portraits sit side by side (Fight 7), and so do the mixed
  pairs (Fight 2 Meissonier and Vernet, Fight 4 the Pledge and *Bharat Mata*).

- **No `.quote` blocks.** The fights quote only short phrases already used
  and cited in the earlier decks, inside the question, compare and take-home
  lines, so `deck-check` has no portrait introductions to look for.
- **Fight 6 uses the purpose-and-progress pair with a new question.** That
  deck asked which half of the slide the other would come to look like; this
  one asks what the scan is for, from Rosenberg's own example (chronic fatigue
  syndrome, p. xiv) and the Commons description of the 2014 study.

## Fresh-context review, 2026-11-28

All six quotations were checked word for word against the cited pages
(Trouillot p. 27, Chatterjee p. 220, Rosenberg p. xiv twice, Thompson p. 12)
and against the earlier decks (Meissonier's retitling, Serwer). "Domestic
insurrections amongst us" could not be checked against a cached Declaration
text. Fixed after the review:

- **Fight 7 (1619) was removed (author's request, 2026-12-01).** The entry below
  is history. The Dunmore and Declaration pair showed the
  Revolution-motive claim, which was the one part of the 1619 dispute about
  evidence: Serwer found the critics "on firm ground," and the Times revised
  the sentence in March 2020 (`1619-project-debate`). The fight now says so,
  as the deck's counterexample, rather than using it for "not about the facts."
- **The timeline had missed Kuhn (1962) and Chakrabarty (2009),** both marked
  📙, an icon the schedule's guide doesn't define. They are plotted as primary
  sources, which makes 29 of 42. The chart has one dot per *work*: Popkin, Maza
  and Green and Troup are assigned several times and appear once each, and the
  caption now says "work."
- **Fight 6's eyebrow** now reads "Weeks 8 and 13," because the pair was first
  shown in `purpose-and-progress` (8.1).
- **Bharat Mata** is now credited with its first title, *Banga Mata*, "Mother
  Bengal" (from the Commons record, citing Britannica). Worth confirming
  against a museum record if one turns up.
- **Boquet's first name** is dropped from the credit. Carnavalet says
  Pierre-Jean, but the print's margin reads "J. L." or "P. J."
- **Smaller fixes:** Meissonier "saw what he painted," not "this street." Fight
  5's take-home no longer pulls against card 05. The Week 4 compare line no
  longer follows a claim with its own negation. The portrait caption now says
  "I chose."
- **The timeline slide is about coverage now (2026-11-30).** Headline "How much
  history did we cover?" The takehome counts from `READINGS` in
  `syllabus_images.py`: 10 of 42 before 1800, 3 from 1800 to 1949, 29 after
  1950, 20 since 1990, and none between Marx (1848) and Braudel (1958). Carr's
  "Study the historian before you begin to study the facts" was checked against
  the page image, Penguin p. 23.
- **Side-by-side slide before each explainer (2026-11-30).** Both pictures at
  full size with no text (`section.image-slide.side-by-side`, a captionless
  `figure.pair`), then the explainer fades in with them reduced. The deck is
  now 41 slides. The images are capped at 650px tall in pixels, because a
  percentage height let tall portraits run off the slide.
- **The 1848 pair is now about historical representation (2026-11-30).**
  Headline "Which June to remember," compare Loewen, p. 14 ("Memorials, in
  particular, declare what is worth dying for, which turns out to be mostly the
  state, in war"), checked against the page image. The facts in the takehome
  and notes come from `marx-structural-history` (Meissonier held the picture
  back and retitled it; Vernet sided with Cavaignac and left out the artillery).
  Ranke and eyewitnessing no longer appear in the deck.
- **Uses of history (2026-11-30).** Four single pictures after the arc and
  before the take home (lesson, rallying cry, demolition, greeting card), then
  one review slide with a 2x2 `.four-up` grid. Compare is Loewen p. 13, checked
  against the page image. Facts in the notes: David's oath scene is his own
  invention (Wikipedia, citing its sources). **Leutze and 1848 is unconfirmed:**
  only Wikipedia's lead says he meant it to encourage Europe's liberals, and the
  Met's page would not load (429), so the notes say "reportedly." The deck is now
  50 slides; nothing was cut.
- **Historical fact is now three text slides (2026-12-01); the Fenton pair is
  gone.** Fred: the point is how much less solid facts are than they looked
  before the course, that a fact is made by who recorded it, who kept it and who
  gave it the floor, and that even then the interpretation is what matters. All
  three slides quote Carr, ch. 1, each line checked against the page image:
  pp. 12 and 9 (the commonsense view), 22, 13 and 11 (recorded, kept, given the
  floor), 23 and 12–13 (the fish in the ocean, "History means interpretation,"
  the Stalybridge gingerbread seller). Trouillot's four moments (p. 26, checked)
  are in the notes. The fact slides reuse "fishmonger's slab" twice on purpose:
  the commonsense view on the first, Carr's correction on the third.
- **The syllabus by the numbers (2026-12-01),** a `.cards.three.stats` slide
  before the timeline: breadth first, then the timeline's lopsidedness. Every
  figure is counted from `schedule.md` and the method is in the slide's comment.
  Two are floors, and the slide says "at least": **800 pages** (801 as the
  schedule states them, its own "~" estimates included; five readings have no
  page count) and **20 more** historians and thinkers (people the semester's
  decks introduce with a "Name · dates" caption who are not on the reading
  list; captions in other formats are missed). If Fred has a firmer number for
  "historians discussed," it replaces the 20. "Nine languages" counts Old
  English separately from English.

- **Explainers name their concept (author's request, 2026-12-01).** Every
  fight explainer now has a bullet whose bold lead is the course concept, in
  the arc's words where possible (History from below, Historical
  representation, Silences in the archive, Imagined communities,
  Environmental history, Framing disease, Invented tradition), with the
  reading's author. New quotations are ones already cited in earlier decks:
  Trouillot p. 26 ("the making of sources", "the making of narratives",
  `ai-future-of-history`), Anderson p. 6 (`inventing-nations`), Loewen pp. 13
  and 20 (`public-space`), Livy's preface in Foster's translation
  (`big-picture-review`). "Hobsbawm's phrase" rests on Siskind's citation of
  him (`food-history`); Hobsbawm was not assigned.
- **The June pair is reversed (author's request, 2026-12-01):** Vernet's
  heroic charge first, then Meissonier's dead, which looks like the real June
  and isn't: the second explainer says there is no real version. The question
  moved to Meissonier's notes.
- **The 1619 fight is gone (author's request, 2026-12-01).** The arc was eight
  cards in `.cards.four` (now ten; see below).
- **Uses of history now reuses class pictures (author's request,
  2026-12-01).** Botticelli's *Lucretia* (the Greeks lecture) replaces David's
  *Horatii* for Livy, and Firdos Square (`purpose-and-progress`) follows the
  Vendôme Column. Firdos facts and quotations are from Peter Maass, "The
  Toppling" (ProPublica, 3 January 2011, co-published with *The New Yorker*),
  checked against the ProPublica text: closeups "created an illusion of
  wall-to-wall enthusiasm"; long shots show "the square was mostly empty"; the
  crowd "does not seem to have exceeded several hundred at its largest";
  "perhaps a quarter to a half" were journalists or marines; "at least 200"
  reporters at the Palestine; Fox every 4.4 minutes and CNN every 7.5 (the
  2005 GWU study he cites); Rumsfeld's Berlin Wall line "a few minutes after
  the toppling." Maass rejects the claim that a psyops team staged it; the
  notes say so. **Open:** Fred asked to show how the crowd was made to look
  bigger. The only public-domain photographs are three DoD files on Commons,
  none a wide shot, and a crop of the class photo shows scattered onlookers,
  not a crowd. The well-known wide-versus-tight comparison is agency
  photography (Reuters, AP): using it would be fair use, Fred's call.
- **The close is Zimmerman Library (author's request, 2026-12-01).** "What is
  Zimmerman Library?" (the AI deck's closing question), the 2010 entrance, the
  west entrance ("This was the main entrance to the building but is no longer
  in use," CSWR 3038), and an explainer on the June 1964 aerial with the
  question "How much are we shaped by things around us that we never think
  about?" It replaces "Next · finals week," so the deck no longer mentions the
  Campus History essay or the final reflection. The 2010 photo's door is
  assumed to be today's main entrance; check it.
- **The take home is now last (author's request, 2026-12-01).** "Few of these
  fights were about the facts" is gone; after the water slide, "Final take
  home: Never stop asking questions. Never stop learning."
- **Structural history and the *longue durée* are fights (author's request,
  2026-12-01).** Each reuses its lecture's cold-open pair: Church's *West
  Rock* and Wyld's Manchester (5.1, "Who decided Manchester would look like
  this?"), and Lepanto and Van Gogh's *Olive Trees* (5.2, "Which of these two
  pictures is the sixteenth century?"), each question in the second
  explainer's notes. Quotations checked against the cached texts: Green and
  Troup p. 36 (the *Brumaire* sentence), Braudel, *On History*, p. 3 ("a
  surface disturbance") and p. 31 ("get in the way of history"); the
  *Manifesto* line is cited by part, as in 5.1. Base and superstructure (Green
  and Troup p. 35) is paraphrased. "Read with Marx, the hayfield is the base
  and the spire stands on it" is a gloss of this deck's, not the lecture's.
  "Structuralism" was read as Week 5's structural history, not the Saussure
  and Lévi-Strauss of the linguistic turn.
- **The fights run in course order, by theme (author's request,
  2026-12-01).** Each sits where the course taught its concept: structural
  history, the *longue durée*, imagined communities, silences, historical
  representation and invented tradition (public space and memory), then
  science, medicine and environmental history. The science pair moved near the
  end because the course reached it late (13.1), though its lens is history
  from below (6.1). The June 1848 pair goes by its concept (Loewen, 11.1), not
  by where its pictures were first shown (the Marx lecture). Uses of history
  stays after the arc as the closing run. The fight comments no longer carry
  numbers.
- **The arc is ten cards in `.cards.ten`** (five abreast, two rows), a new
  sibling of `.cards.four` and `.cards.nine` in the theme CSS, with tighter
  label letter-spacing so "Historical representation" does not break
  mid-word. The picture credits are `.credits.three` to fit 26 items, in deck
  order.
- **Plain-language pass (author's request, 2026-12-01).** Every explainer
  was rewritten in the syllabus's own words, with less "AI speak": the first
  bullet says plainly what the picture is, and the bold label is the core
  idea as `schedule.md` names it (structural history, the *longue durée*,
  inventing nations, power and the archive, history and memory, invented
  traditions, history of science, framing disease, Enlightenment progress,
  environmental history). Where a syllabus discussion question fits, it
  replaced the old one in the speaker notes. No "fights" anywhere: the arc is
  "The core ideas of the course," and the deck's comments name each section
  by its idea. The title is now 16.1's own "So, what have we done exactly?"
  with "This class has been a story about history. What other stories might it
  have told?" Dropped: "Hobsbawm's phrase" on Hodgin Hall (it rested on
  Siskind, not a Hobsbawm reading). The science pair is labeled history of
  science, with history from below as its second idea. Quotations are
  unchanged from the checked versions.
- **"What is history for?" frames the uses-of-history run (author's request,
  2026-12-01).** It opens with the syllabus's Week 8 question and list (Livy,
  Voltaire, Ranke, Marx, Thompson) and closes on the author's answer, "History
  is for perspective": what happened matters less than how it helps us now,
  not as a guide but as awareness of what's around us. Zimmerman and the water
  follow as the same idea. "Demolition" is gone as an answer: the run now
  turns on what a society chooses to remember and commemorate, and how that
  changes. The Vendôme column was re-erected in 1874 with Courbet ordered to
  pay (Wikipedia, Place Vendôme); the Firdos statue went up in April 2002 for
  Saddam Hussein's 65th birthday (Wikipedia); Siskind p. 181 (the Pilgrims
  join the Thanksgiving story toward the end of the nineteenth century) is
  paraphrased from the OCR text, not checked against the page image.
  Rumsfeld's Berlin Wall line moved to the Firdos speaker notes.
