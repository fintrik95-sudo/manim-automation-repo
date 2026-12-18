# Storyboard Plan: फ्रेंडशिप पैराडॉक्स (The Friendship Paradox)

**Total Duration:** `264.12s` (`0.00s` – `264.12s`, 4 contiguous parallel-safe scenes)
**Engine:** Manim Community Edition (`from manim import *`, ManimCE 0.22)
**Visual Policy & User Mandatory Rules:**
- **Zero Box Models:** Never draw `Rectangle`, `RoundedRectangle`, `SurroundingRectangle`, pill boxes, card containers, or bounding boxes around text, graphs, or dot clusters.
- **Zero Shadows or Glows:** No blurred glow layers, translucent halo circles, or drop shadows. Crisp flat geometry and clean stroke weights only.
- **60–80% Open Background:** Generous negative space (`#0E141B`) across every beat, including the Densest State.
- **Zero Captions / Subtitles & Zero Heavy Formulas:** No spoken sentences on screen, no English headings/jargon (`Hub`, `Leaf`, `Survey`, `Admin Average`, `Outbreak`), no Devanagari glyphs (preventing font/LaTeX crashes), and no stacked algebraic formulas (`\mu`, `\sigma^2`, `d_i`, `\sum`, `A, B, C, D`). Only the 4 spoken proper names (`Alice`, `Bob`, `Carol`, `Dave`) and plain everyday numbers (`1`, `2`, `3`, `4`, `2.5`, `2.4`, `1.7`, `90`, `10`, `50`, `82`, `5`, `15`, `14`, `28`) paired with clean geometric storytelling.
- **Semantic Color Lock:**
  - `accent_primary` (`#38BDF8`): Focal person / regular individuals / unweighted average / random sample
  - `accent_highlight` (`#FBBF24`): Well-connected person (`Carol`, `Influencer`) / weighted & experienced values (`2.4`, `82`, `15`, nominated friends)
  - `accent_negative` (`#FB7185`): Paradox gap (having fewer friends than your friends) / outbreak wave
  - `accent_positive` (`#10B981`): High-degree exception (`Carol`'s own comparison) / calm equilibrium

---

## Scene 01 — The Hook & The Four Friends (`0.00s` – `112.68s`)
- **Class Name:** `Scene01`
- **Scene Type:** `Scene`
- **Time Window:** `0.00s` – `112.68s` (`target_duration = 112.68s`)
- **Visual Anchor:** Opens from clean `#0E141B` background into a minimalist 4-person social graph (`Alice`, `Bob`, `Carol`, `Dave`) on the left-center, which stays locked in place for `Scene02`.
- **Short On-Screen Labels:** `Alice`, `Bob`, `Carol`, `Dave`, `2`, `3`, `1`, `2.5`, `1.7`, `2.4`

### 3 Key States
1. **Opening State (`0.00s` – `8.96s`):** 5 quiet circular dots connected by 4 thin `#94A3B8` lines gently fade in near the center against >85% empty `#0E141B` background (cleanly bridging the pre-narration opening audio without text).
2. **Densest State (`97.40s` – `112.68s`):** Left half (`x in [-4.2, +0.8]`) holds the 4-friend network (`Alice=2`, `Bob=2`, `Carol=3`, `Dave=1`) with crisp numeric badges inside solid circles and 3 `#FB7185` highlight rings on `Alice`, `Bob`, `Dave`. Right half (`x in [2.0, 5.2]`) holds one clean horizontal scale (`1` to `3.5`) comparing the `#38BDF8` dot at `2` against the `#FBBF24` dot at `2.4`. Zero boxes, >65% clean background.
3. **Payoff State (`102.58s` – `112.68s`):** Crisp visual gap between `2` and `2.4` on the right number scale beside the intact 4-person network on the left, ready to hand off to `Scene02`.

### Beat-by-Beat Visual Timeline (Aligned to `timing.json`)
- **`0.00 – 8.96s` (Ambient Opening):** Clean background `#0E141B`. Five flat dots (`radius=0.14`, `#38BDF8` and `#94A3B8`) drift smoothly into gentle positions and connect with 4 crisp thin lines (`stroke_width=2`).
- **`8.96 – 19.20s` (Social Media Comparison Hook):** Focus shifts to one `#38BDF8` dot at `(-2.0, 0.0)` with only 2 connections, linked to 3 `#FBBF24` neighbor dots at `x in [+0.2, +2.6]`, each sprouting 4–5 outgoing lines. Small crisp dot pulses travel outward along the neighbors' many edges (`rate_func=linear`).
- **`19.94 – 30.76s` (Self-Doubt -> Mathematical Rule):** Outer lines softly fade back as the focal dot brightens cleanly (`#38BDF8`), then all hook dots clear smoothly (`FadeOut`) to reveal clean open space.
- **`31.60 – 46.48s` (4 Friends Pass 1 — Meet Characters & Draw Connections):**
  - `31.60–38.82s`: Spawn 4 solid flat circles (`radius=0.34`): `Alice` at `(-3.2, 1.4)` (`#38BDF8`), `Bob` at `(-3.2, -1.4)` (`#38BDF8`), `Carol` at `(-1.1, 0.0)` (`#FBBF24`), `Dave` at `(+0.9, 0.0)` (`#38BDF8`), with small clean name labels positioned outward away from lines (`Alice` left, `Bob` left, `Carol` below-left, `Dave` right).
  - `39.74–46.48s`: Draw the 4 friendship lines one by one (`Alice–Bob`, `Alice–Carol`, `Bob–Carol`, `Carol–Dave`), briefly thickening the active lines as each friend is named.
- **`47.28 – 61.68s` (4 Friends Pass 2 — Count Friends & Stamp Numbers):**
  - `47.28–54.44s`: Gently shift/settle the 4-node graph cleanly to `x in [-4.0, +0.6]` and trace a crisp outer ring around each node as its name is repeated.
  - `55.12–61.68s`: As each friend's count is spoken, pulse their connecting lines and fade the high-contrast dark numeral (`#0E141B`, `font_size=30`) cleanly inside each circle: `2` in `Alice`, `2` in `Bob`, `3` in `Carol`, `1` in `Dave`.
- **`61.68 – 69.46s` (Overall Average = 2):** On the right open zone (`x in [2.0, 5.2]`), draw a thin horizontal `#94A3B8` number line (`1` to `3.5`) with small ticks. Slide faint copies of `2`, `2`, `3`, `1` toward the scale and settle a crisp `#38BDF8` marker dot + hero numeral `2` at position `2.0`.
- **`70.10 – 76.74s` (Changing the Game — Ask About Friends):** Keep the `2` marker anchored on the right scale; softly dim the 4 friend lines slightly to prepare for directional pointers.
- **`77.24 – 85.06s` (Dave Sees 3):** Highlight `Dave` (`1`). Send a crisp `#FB7185` directional pointer arrow from `Dave` along the line to `Carol` (`3`), popping a clean `#FB7185` numeral `3` beside `Dave` (`1 < 3`).
- **`85.06 – 92.72s` (Alice & Bob See 2.5):** Highlight `Alice` (`2`); fire arrows from `Alice` to `Bob` (`2`) and `Carol` (`3`), showing `#FB7185` numeral `2.5` cleanly above `Alice`. Mirror quickly for `Bob` (`2`) pointing to `Alice` (`2`) and `Carol` (`3`), showing `2.5` cleanly below `Bob`.
- **`92.72 – 97.40s` (Carol Sees Less):** Highlight `Carol` (`3`); send 3 arrows outward to `Alice` (`2`), `Bob` (`2`), `Dave` (`1`), showing a calm `#10B981` numeral `1.7` cleanly above `Carol` (`3 > 1.7`).
- **`97.40 – 102.58s` (3 Out of 4):** Clear the temporary directional arrows cleanly; highlight the 3 paradox-affected nodes (`Alice`, `Bob`, `Dave`) simultaneously with crisp `#FB7185` ring strokes while `Carol` holds calm `#10B981`.
- **`102.58 – 112.68s` (Friends' Average = 2.4 > 2):** Merge the four experienced values (`3`, `2.5`, `2.5`, `1.7`) onto the right number scale to place a bold `#FBBF24` marker dot + hero numeral `2.4` clearly to the right of the `#38BDF8` `2` marker. Hold cleanly until `112.68s`.

---

## Scene 02 — Why Popular People Count More & The Star Network (`112.68s` – `165.88s`)
- **Class Name:** `Scene02`
- **Scene Type:** `Scene`
- **Time Window:** `112.68s` – `165.88s` (`target_duration = 53.20s`)
- **Visual Anchor:** Opens on the exact ending frame of `Scene01`: the 4-person network (`Alice=2`, `Bob=2`, `Carol=3`, `Dave=1`) on the left and the `2` vs `2.4` comparison scale on the right.
- **Short On-Screen Labels:** `Alice`, `Bob`, `Carol`, `Dave`, `1`, `2`, `3`, `4`

### 3 Key States
1. **Opening State (`112.68s`):** Exact handoff from `Scene01`, then smoothly fades out the right-side scale and centers the 4-node network symmetrically.
2. **Densest State (`154.60s` – `165.88s`):** The 5-node Star Graph centered at `(0, 0)`: one larger `#FBBF24` central circle (`radius=0.48`, `4` inside) connected to 4 outer `#38BDF8` circles (`radius=0.30`, `1` inside each), with crisp radial `#FB7185` arrows and clean outward `4` numerals floating beside each outer `1` dot. Over 70% clean empty background.
3. **Payoff State (`161.10s` – `165.88s`):** Clear visual contrast of `1` vs `4` on all 4 outer nodes simultaneously, proving why every outer person sees a friend 4× more connected.

### Beat-by-Beat Visual Timeline (Aligned to `timing.json`)
- **`112.68 – 120.12s` (Why Does This Happen?):** Smoothly fade out the right number scale (`2` vs `2.4`) and `#FB7185` highlights; glide the 4-friend network (`Alice`, `Bob`, `Carol`, `Dave`) cleanly into center frame (`x in [-2.6, +2.6]`).
- **`120.12 – 129.64s` (Spotlight on Carol):** Thicken the `#FBBF24` stroke around `Carol` (`3`) subtly to focus attention on the most connected node.
- **`129.64 – 134.34s` (Repeated Counting Pulses):** As the narrator names each friend, fire a crisp `#FBBF24` tally dot traveling along each line into `Carol`:
  - `Alice -> Carol` lands 1st tally dot stacked neatly above-right of `Carol`.
  - `Bob -> Carol` lands 2nd tally dot beside the 1st.
  - `Dave -> Carol` lands 3rd tally dot beside the 2nd.
- **`134.34 – 140.56s` (3 Tally Dots vs 1 Tally Dot):** Briefly show `Carol`'s 3 stacked tally dots contrasted against `Dave` receiving only `1` tiny `#38BDF8` dot from `Carol` (`Alice` and `Bob` show `2` dots each), visually showing popularity weighting.
- **`140.56 – 154.00s` (The Star / Influencer Example):** Cleanly fade out the 4-node graph and tally dots (`0.6s`), and grow the 5-node Star Graph cleanly at center `(0, 0)`: a larger `#FBBF24` center node (`4`) connected by 4 crisp radial `#94A3B8` lines to 4 `#38BDF8` outer nodes at `(±2.6, 0)` and `(0, ±2.1)`, each containing `1`.
- **`154.60 – 160.40s` (All Four Say 'Four!'):** Animate 4 crisp `#FB7185` arrows racing inward from the 4 outer nodes to the center `4`, then bounce 4 `#FBBF24` `4` numerals radially outward just outside each outer circle.
- **`161.10 – 165.88s` (4× Popularity Contrast):** Highlight the side-by-side pair (`1` inside outer node vs `4` just outside it) across all 4 outer nodes with a clean subtle scale pulse, holding smoothly until `165.88s`.

---

## Scene 03 — Everyday Life: Classrooms & Bus Stops (`165.88s` – `214.84s`)
- **Class Name:** `Scene03`
- **Scene Type:** `Scene`
- **Time Window:** `165.88s` – `214.84s` (`target_duration = 48.96s`)
- **Visual Anchor:** Explicit chapter break (`FadeOut` of Star Graph over `0.5s`) transitioning from friendship networks into everyday real-world clusters and intervals.
- **Short On-Screen Labels:** `90`, `10`, `50`, `82`, `5`, `15`, `10`

### 3 Key States
1. **Opening State (`165.88s` – `173.58s`):** Clean empty `#0E141B` background transitioning smoothly from the closing Star Graph.
2. **Densest State (`185.92s` – `197.04s`):** Left side holds an open `10 x 9` dot cluster (`90` crisp `#FBBF24` dots, NO bounding box!) labeled `90` above; right side holds a compact `5 x 2` dot cluster (`10` `#38BDF8` dots, NO bounding box!) labeled `10` above; bottom holds one thin clean number line (`0` to `100`) contrasting `#38BDF8` dot at `50` vs `#FBBF24` dot at `82`.
3. **Payoff State (`205.68s` – `214.84s`):** Minimalist horizontal bus timeline (`5` and `15` intervals drawn at true `1:3` length scale) with wide `15` segments highlighted in `#FBBF24` and dropped arrival dots landing inside the `15` segments.

### Beat-by-Beat Visual Timeline (Aligned to `timing.json`)
- **`165.88 – 173.58s` (Everyday Rule Transition):** Smoothly fade out the Star Graph (`0.5s`), pause briefly on clean negative space, and set two open spatial zones left and right.
- **`173.58 – 181.74s` (90 Students vs 10 Students):**
  - Left (`x in [-4.8, -0.8]`, `y in [-0.4, +2.0]`): Smoothly populate (`LaggedStart`) 90 clean `#38BDF8` dots (`radius=0.065`) in a crisp `10 x 9` open formation (NO rectangle box!) with hero numeral `90` above (`y = +2.6`).
  - Right (`x in [+1.8, +3.6]`, `y in [+0.4, +1.2]`): Populate 10 `#38BDF8` dots in a neat `5 x 2` open formation (NO box!) with hero numeral `10` above (`y = +2.0`).
- **`181.74 – 185.92s` (College Average = 50):** Draw a clean thin horizontal line along `y = -2.0` (`x in [-4.5, +4.5]`, `0` to `100`). Drop a crisp `#38BDF8` dot + numeral `50` cleanly at the exact midpoint `x = 0.0`.
- **`185.92 – 197.04s` (Student Experience = 82):** Turn the 90 left-cluster dots warm `#FBBF24` (`90/100` visual mass), then smoothly slide a `#FBBF24` copy of the balance dot rightward from `50` up to `82` (`x = +2.88`), displaying hero numeral `82` cleanly beside it.
- **`197.64 – 205.68s` (Bus Timetable: 5 & 15 -> Average 10):** Fade out classroom dots and scale cleanly (`0.6s`). Draw one clean horizontal timeline along `y = -0.3` (`x in [-5.0, +5.0]`) divided strictly to scale into alternating `5`-minute (`1.25` units) and `15`-minute (`3.75` units) segments (`5` – `15` – `5` – `15`). Label intervals cleanly above the segments with `5` and `15`, and briefly show `#38BDF8` reference numeral `10` centered above at `y = +1.7`.
- **`205.68 – 214.84s` (Random Arrival Hits the 15-Minute Gap):** Gently highlight the two wide `15` segments with `#FBBF24` thick line strokes (no boxes). Drop 4 crisp `#FB7185` arrival dots down from `y = +2.6` onto random horizontal positions along the timeline—3 land squarely inside the wide `15` segments and only 1 inside a narrow `5` segment, clearly showing why long waits trap random arrivals.

---

## Scene 04 — Outbreak Early Warning & Social Media Reality (`214.84s` – `264.12s`)
- **Class Name:** `Scene04`
- **Scene Type:** `Scene`
- **Time Window:** `214.84s` – `264.12s` (`target_duration = 49.28s`)
- **Visual Anchor:** Opens with a clean chapter fade from the bus timeline into an 18-node infection network, then closes by visually echoing the focal-dot vs hubs perspective from `Scene01`.
- **Short On-Screen Labels:** `14`, `28` (minimal day markers only)

### 3 Key States
1. **Opening State (`214.84s` – `219.34s`):** Clean 18-node social network (`#94A3B8` dots and thin connecting edges) spread evenly across center canvas with 3 central high-degree hub nodes and 15 outer nodes.
2. **Densest State (`226.40s` – `238.62s`):** Same 18-node network showing 3 `#38BDF8` outer random rings, 3 `#FBBF24` central nominated-friend rings linked from them, `#FB7185` wave spreading cleanly from one edge across links, and a minimal bottom comparison bar (`14` vs `28`). Over 65% clean open space.
3. **Payoff / Resolution State (`259.28s` – `264.12s`):** Serene, balanced symmetrical constellation of soft dots gently contracting into one calm centered circle/ring against clean `#0E141B` background and fading smoothly out at `264.12s`.

### Beat-by-Beat Visual Timeline (Aligned to `timing.json`)
- **`214.84 – 219.34s` (Saving Lives Transition):** Cleanly fade out the bus timeline and spawn a balanced 18-node connected graph (`x in [-4.0, +4.0]`, `y in [-1.8, +2.0]`) with 3 dense central hub dots and sparser outer nodes.
- **`219.34 – 225.80s` (Random Sample Detects Late):** Mark 3 outer nodes with clean `#38BDF8` double rings. Start a `#FB7185` outbreak wave spreading hop-by-hop across edges from a distant edge node; a subtle clean day counter at bottom-right ticks steadily up to `28` by the time the wave reaches the outer `#38BDF8` rings.
- **`226.40 – 238.62s` (Friend Sample Detects 14 Days Early):** Reset node colors to neutral while keeping the 3 `#38BDF8` rings. Trace 3 short arrows from those random nodes to 3 connected central hub friends, marking them with `#FBBF24` rings. Replay the `#FB7185` wave at identical speed (`rate_func=linear`): it reaches the central `#FBBF24` friend rings right as the day counter hits `14`! Place a clean minimal bottom bar highlighting the `14` (`#FBBF24`) vs `28` (`#38BDF8`) early-warning lead.
- **`238.62 – 258.74s` (Social Media Feed Reality Check):** Clear the outbreak colors and day bar cleanly (`0.6s`). Return to `Scene01`'s opening visual motif: one calm `#38BDF8` focal dot on the left (`x = -2.8`) facing 3–4 active `#FBBF24` central hub nodes on the right (`x in [+0.6, +3.4]`). Clean repeated dots pulse softly toward the left focal dot from those busy hubs, showing how active hubs appear again and again in your feed while quiet dots remain unseen.
- **`259.28 – 264.12s` (Reassuring Conclusion):** The pulses cease gently; the focal dot and surrounding dots drift smoothly together into a calm, balanced symmetric ring/cluster in the center (`x = 0, y = 0`), holding peacefully before fading out cleanly to `#0E141B` by `264.12s`.