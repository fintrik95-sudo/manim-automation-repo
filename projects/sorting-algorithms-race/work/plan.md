# Visual Storyboard & Master Production Plan

**Topic:** Sorting 1 Million Numbers: The Counterintuitive Physics of QuickSort vs Merge Sort  
**Total Runtime:** 350.60 seconds (9 Parallel Scenes)  
**Engine:** Manim Community Edition (`manim >= 0.22`)  
**Style Baseline:** `work/style_lock.json` loaded dynamically across all scenes  

---

## Global Style & Identity Map
- **Canvas Background:** `#0A0D14` (Deep obsidian dark slate)
- **Primary Ink:** `#F8FAFC` (Off-white moonlight typography)
- **Secondary Ink:** `#94A3B8` (Structural slate gray rules & muted axes)
- **Semantic Role Lock:**
  - **`#EF4444` (Crimson Coral):** Bubble Sort, Turtles, Inefficiencies, Cache Misses, Stack Overflow
  - **`#10B981` (Emerald Green):** Merge Sort, Sorted Runs, Cache Hits, Stable Resolution
  - **`#38BDF8` (Luminous Sky Blue):** QuickSort, Dynamic Pivot Bounds, Register Operations
  - **`#F59E0B` (Amber Gold):** CPU Core, Partition Threshold Lines, Theoretical Limits, Introsort / Timsort Hybrid Accents

---

## Scene Breakdown

### `scene_01`: The Micro Arena & The Scale Shock
- **Class:** `Scene01(Scene)`
- **Time Window:** `0.00s -> 35.50s` (`target_duration: 35.50s`)
- **Spoken Audio Anchors:**
  - `[0.00-8.52]`: At 32 numbers, every sorting algorithm feels instantaneous...
  - `[9.04-15.84]`: But scale up to 1 million items, a massive rift opens between theory and hardware.
  - `[16.46-25.08]`: To understand why, look at how data moves: Bubble Sort compares immediate neighbors...
  - `[25.66-35.02]`: Rabbits zip right, but turtles crawl left only 1 slot per sweep.
- **Visual Anchor Carried:** Opening title establishes the three horizontal sorting tracks (`Bubble Sort`, `Merge Sort`, `QuickSort`).
- **3 Key States:**
  1. *Opening State (0.0s - 4.5s):* Three horizontal lanes stacked vertically, each holding 32 shuffled rainbow bars (HSV spectrum red -> violet). Live millisecond odometers read `0.000s`.
  2. *Densest State (8.0s - 15.0s):* All three lanes complete sorting in under 1 second. Green checkmarks flash `0.001s`. A massive transition card expands across screen: `ARRAY SIZE: N = 32 -> 1,000,000` with a splitting lightning line separating `Abstract Theory` vs `Physical Silicon`.
  3. *Payoff State (25.0s - 35.5s):* Zoom into the Bubble Sort lane. An adjacent bracket `[A[j], A[j+1]]` sweeps left-to-right. A tall violet rabbit bar shoots instantly to the right wall, while a short red "Turtle" bar at index 31 only creeps left by exactly 1 position. Highlight label: `Turtle: 1 Slot / Pass`.
- **On-Screen Labels (Mobile-Safe):**
  - `N = 32 Elements`
  - `Fast Parallel Sort`
  - `Scale Jump: 1,000,000`
  - `Adjacent Window`
  - `Turtle: 1 Slot / Pass`
- **Beat-by-Beat Timeline:**
  - `0.00 - 4.50s`: Fade in 3 horizontal arena tracks with 32 shuffled rainbow bars. Headers: `Bubble Sort`, `Merge Sort`, `QuickSort`.
  - `5.00 - 8.50s`: Run simultaneous sorting animation (`LaggedStart`). Bars snap into ordered rainbow gradients. Timers stop at `0.001s`.
  - `8.50 - 15.80s`: Dissolve tracks into an animated scale counter exploding from `32` to `1,000,000`. Dual-sided header appears: `Mathematical Theory` vs `Physical Silicon`.
  - `15.80 - 25.00s`: Transition focus to Bubble Sort's local mechanic. Draw glowing amber bracket over index pair `[0, 1]`.
  - `25.00 - 35.50s`: Animate rabbit bar gliding right across the array. Freeze on a short red turtle bar at the rear crawling left by 1 index as the sweep finishes. Annotate: `Turtle Defect`.

---

### `scene_02`: Algorithmic Mechanics: Turtles vs Zippers vs Leaps
- **Class:** `Scene02(Scene)`
- **Time Window:** `35.50s -> 65.00s` (`target_duration: 29.50s`)
- **Spoken Audio Anchors:**
  - `[35.58-44.28]`: If a tiny value starts at index 999,000, it forces almost 1 million full sweeps across the entire dataset.
  - `[45.20-55.20]`: Merge Sort avoids local vision: recursively splits down to size 1, then zippers sorted runs.
  - `[55.90-64.54]`: QuickSort picks a pivot and leaps out-of-order items across vast distances in single bounds.
- **Visual Anchor Carried:** The red turtle bar carries forward, now positioned at the extreme end of an ultra-long data ribbon.
- **3 Key States:**
  1. *Opening State (35.5s - 44.5s):* A compressed ribbon representing $1,000,000$ slots. A red turtle sits at index `999,999`. Counter rolls furiously: `Sweeps Required: 998,747` with red sweep waves crashing across the list.
  2. *Densest State (45.2s - 55.5s):* Left half shows Merge Sort recursive tree: an array splits cleanly into binary halves ($N \to N/2 \to 1$) over `20 Levels`. Below, sorted sub-rainbows zipper upward into combined runs. Label: `Divide & Zipper`.
  3. *Payoff State (55.9s - 65.0s):* Right half reveals QuickSort. A glowing gold horizontal pivot line projects across the bars. Two inward pointers (`L` and `R`) scan from outer edges. Out-of-place bars leap across the entire array along high parabolic arcs (`ArcBetweenPoints`). Label: `Long-Range Leaps`.
- **On-Screen Labels (Mobile-Safe):**
  - `Index: 999,999`
  - `~1,000,000 Sweeps`
  - `Recursive Divide: 20 Levels`
  - `Zipper Merge`
  - `Pivot Threshold`
  - `Long-Range Leaps`
- **Beat-by-Beat Timeline:**
  - `35.50 - 44.50s`: Render the 1M data track. Place the turtle at index `999,999`. Animate recurring sweep lines while incrementing `Pass Count: 998,747`.
  - `45.00 - 55.50s`: Morph screen into a split view. Left side: an array splits into 2, 4, 8, down to 1-element blocks. Thin dashed vertical connectors zipper upward into ordered pairs.
  - `55.50 - 65.00s`: Right side: QuickSort array with gold pivot bar. Dashed horizontal threshold line shoots across. Bars swap across opposite ends via smooth curved arcs (`smooth` easing).

---

### `scene_03`: The Scaling Explosion: $N=100 \to 1,000,000$
- **Class:** `Scene03(Scene)`
- **Time Window:** `65.00s -> 102.50s` (`target_duration: 37.50s`)
- **Spoken Audio Anchors:**
  - `[65.44-81.86]`: Array size increases 10,000x: Merge Sort grows 33,000x, QuickSort 38,000x, but Bubble Sort explodes over 100 million times!
  - `[82.86-94.58]`: At 1M numbers, Bubble Sort does nearly 500 billion comparisons. Early exit saves only 0.2% of work.
  - `[95.28-102.46]`: Pure Python takes over 10 hours. Compiled C still takes 25 minutes.
- **Visual Anchor Carried:** The comparative dichotomy between $O(N \log N)$ and $O(N^2)$ solidifies onto formal coordinate axes.
- **3 Key States:**
  1. *Opening State (65.0s - 76.0s):* Coordinate axes plotting `Operations vs List Size (N)`. Log-scaled x-axis from $100$ to $10^6$. The cyan $N \log_2 N$ curve ascends steadily.
  2. *Densest State (76.0s - 88.0s):* The crimson $N^2$ curve curves sharply and rockets straight off the top edge of the frame. Callout tags appear: `Merge: 33,000x`, `Quick: 38,000x`, `Bubble: 101,000,000x`. Huge hero numeral flashes: `499,999,500,000 Comparisons`.
  3. *Payoff State (88.0s - 102.5s):* Dual runtime benchmark cards appear side-by-side with animated analog clocks:
     - `Python Bubble Sort: 10+ Hours` (spinning hands, red tint)
     - `Compiled C++ Bubble Sort: 25 Minutes` (amber tint)
     - Below: `Merge / Quick: < 0.1 Seconds` (emerald flash)
- **On-Screen Labels (Mobile-Safe):**
  - `Size Jump: 10,000x`
  - `Merge: 33,000x`
  - `Quick: 38,000x`
  - `Bubble: 101,000,000x`
  - `500 Billion Operations`
  - `Python: 10+ Hours`
  - `Compiled C: 25 Min`
- **Beat-by-Beat Timeline:**
  - `65.00 - 74.00s`: Draw coordinate axes (`Axes`). Plot $N \log_2 N$ curve in cyan with indicator `Merge: 33,000x`.
  - `74.00 - 82.00s`: Plot $N^2$ curve in red. Curve accelerates vertically through the top border. Flash label: `Bubble: 101,000,000x`.
  - `82.00 - 90.00s`: Clear curves and construct Hero Number card: `499,999,500,000` comparisons. Formula callout: `N(N-1)/2`.
  - `90.00 - 95.00s`: Show "Early Exit Optimization" gauge: pointer moves only from 100% to `99.87% passes required`.
  - `95.00 - 102.50s`: Bring in wall-clock comparison boxes: Python (`10h`) vs C (`25m`) vs Quick/Merge (`<0.1s`).

---

### `scene_04`: The 140 Monitor Zoom & Information Lower Bound
- **Class:** `Scene04(MovingCameraScene)`
- **Time Window:** `102.50s -> 141.00s` (`target_duration: 38.50s`)
- **Spoken Audio Anchors:**
  - `[102.46-122.34]`: To grasp 500 billion: Merge Sort is 10px, QuickSort is 13px, but Bubble Sort stretches 267,000px—crossing 140 HD monitors.
  - `[122.84-128.40]`: Meanwhile, Merge and QuickSort finish in under a tenth of a second.
  - `[128.88-140.94]`: Plot twist: Information theory proves any comparison sort on 1M items requires at least 18.49M comparisons.
- **Visual Anchor Carried:** The comparison counts transition into physical pixel-length bars on screen.
- **3 Key States:**
  1. *Opening State (102.5s - 110.0s):* A clean 1080p monitor bezel frame is drawn. At bottom left, a 10-pixel green bar (`Merge: 10 px`) and a 13-pixel cyan bar (`Quick: 13 px`) are labeled with crisp callouts.
  2. *Densest State (110.0s - 122.5s):* Bubble Sort's red bar shoots outward to the right. The camera zooms out dramatically (`MovingCameraScene`), revealing an endless row of 140 adjacent monitor outlines receding into the distance. Banner: `267,800 Pixels = 140 Monitors`.
  3. *Payoff State (128.0s - 141.0s):* Camera restores to normal center frame (`Restore(self.camera.frame)`). A decision tree emerges representing all $N!$ permutations. A glowing gold baseline locks at the bottom: `Theoretical Floor: 18,488,885 Comparisons` with formula $\lceil \log_2(10^6!) \rceil$.
- **On-Screen Labels (Mobile-Safe):**
  - `Merge: 10 Pixels`
  - `Quick: 13 Pixels`
  - `Bubble: 267,800 Pixels`
  - `140 HD Monitors`
  - `Wall-Clock: < 0.1s`
  - `Theoretical Floor`
  - `18,488,885 Min`
- **Beat-by-Beat Timeline:**
  - `102.50 - 109.50s`: Save camera state. Create standard monitor bezel. Render 10px green bar and 13.3px cyan bar with dimension lines.
  - `109.50 - 122.50s`: Bubble bar extends horizontally off-screen. Animate camera zooming back and panning right (`set(width=32)`). Duplicate monitor wireframes across the background. Lock label: `140 Monitors Wide`.
  - `122.50 - 128.50s`: Camera smoothly restores (`Restore`). Fast-sort card appears: `Runtime < 0.100s`.
  - `128.50 - 141.00s`: Construct binary decision tree branching downward. Overlay Stirling formula: $\lceil \log_2(N!) \rceil$. Draw horizontal gold line across screen at `18,488,885 Comparisons`.

---

### `scene_05`: The Central Paradox & The Silicon Transition
- **Class:** `Scene05(Scene)`
- **Time Window:** `141.00s -> 184.00s` (`target_duration: 43.00s`)
- **Spoken Audio Anchors:**
  - `[141.48-154.38]`: Merge Sort does 18.7M comparisons (2.5% from limit). QuickSort does 24.8M (32% more work!).
  - `[154.76-163.18]`: Yet in real-world RAM races, QuickSort almost always wins! Why does more math finish first?
  - `[163.76-183.88]`: The answer is physical silicon: L1/L2 caches operate in 1-3 nanoseconds; system RAM takes up to 100 nanoseconds.
- **Visual Anchor Carried:** The theoretical minimum baseline ($18.49\text{M}$) carries over as the foundation for the comparison bar chart.
- **3 Key States:**
  1. *Opening State (141.0s - 150.0s):* Bar chart comparing operations against theoretical limit:
     - Limit: `18.49M` (Gold dashed line)
     - Merge Sort: `18.67M` (+2.5%)
     - QuickSort: `24.79M` (+32%)
  2. *Densest State (150.0s - 163.5s):* Speed race overlay. Actual execution times slide in:
     - Merge Sort: `85 ms`
     - QuickSort: `52 ms` (Winner!)
     - A large glowing amber question mark pulses in the center: `32% More Math — Yet Faster?`
  3. *Payoff State (164.0s - 184.0s):* The chart dissolves into a stylized modern CPU die architecture:
     - CPU Core containing `L1 Cache (32 KB, ~1 ns)` and `L2 Cache (256 KB, ~3 ns)`
     - Shared `L3 Cache (8 MB, ~15 ns)`
     - Distant `Main System RAM (4 MB array, ~100 ns)` with glowing latency markers: `1 ns` vs `100 ns` (`100x Latency Gap`).
- **On-Screen Labels (Mobile-Safe):**
  - `Merge: 18.7M (+2.5%)`
  - `Quick: 24.8M (+32%)`
  - `Merge: 85 ms`
  - `Quick: 52 ms (Fastest)`
  - `Why More Math Wins?`
  - `L1/L2 Cache: 1-3 ns`
  - `Main RAM: 100 ns`
- **Beat-by-Beat Timeline:**
  - `141.00 - 150.00s`: Render horizontal bars for Merge Sort (`18.7M`) and QuickSort (`24.8M`) anchored to the `18.49M` theoretical line.
  - `150.00 - 157.00s`: Reveal execution time tags: QuickSort (`52 ms`) vs Merge Sort (`85 ms`).
  - `157.00 - 163.50s`: Place glowing question mark icon between the bars with callout: `The Hardware Paradox`.
  - `163.50 - 173.00s`: Fade out bars and draw CPU silicon floorplan: Core outline, cache blocks, motherboard bus.
  - `173.00 - 184.00s`: Highlight L1 (`1 ns`) and L2 (`3 ns`) inside core in gold, then animate slow pulse to Main RAM (`100 ns`) in slate blue. Annotate: `100x Memory Latency Gap`.

---

### `scene_06`: Hardware Architecture: Working Footprint & Cache Locality
- **Class:** `Scene06(Scene)`
- **Time Window:** `184.00s -> 228.00s` (`target_duration: 44.00s`)
- **Spoken Audio Anchors:**
  - `[184.46-195.48]`: 1M 32-bit ints = 4MB. Merge Sort needs an auxiliary buffer, doubling working set to 8MB.
  - `[195.98-203.24]`: Extra footprint forces Merge Sort to constantly read/write across slower L3 cache and main RAM.
  - `[203.52-213.80]`: QuickSort runs in place. Sub-problems shrink with every partition.
  - `[214.42-227.94]`: After 5 split levels, subarrays fit in 256KB L2 cache; after 8 levels, they live in 32KB L1 cache at peak clock speed.
- **Visual Anchor Carried:** The CPU memory hierarchy blocks (Core, L1, L2, RAM) remain on screen, acting as physical containers for data buffers.
- **3 Key States:**
  1. *Opening State (184.0s - 194.0s):* Left half shows Merge Sort memory allocation. Primary array block labeled `4 MB` (1M x 32-bit ints). A secondary buffer block appears: `+4 MB Buffer = 8 MB Total Working Set`.
  2. *Densest State (194.0s - 203.5s):* The 8MB Merge block visibly overflows the compact L1/L2 cache boundaries and spills into the slow Main RAM block. Traffic arrows flash continuously between CPU and RAM: `Cache Overflow: Constant RAM Streaming`.
  3. *Payoff State (204.0s - 228.0s):* Right half shows QuickSort. Single `4 MB` in-place block. Partition level 1 splits to 2MB, level 3 to 500KB. At Level 5, the subarray block shrinks below `256 KB` and drops smoothly inside the glowing gold L2 cache container. At Level 8, it drops below `32 KB` and locks into L1 cache! Callout: `100% L1/L2 Cache Resident`.
- **On-Screen Labels (Mobile-Safe):**
  - `1M Ints = 4 MB`
  - `Merge: 4MB + 4MB = 8MB`
  - `Cache Overflow`
  - `QuickSort: In-Place 4MB`
  - `Level 5: < 256 KB (L2)`
  - `Level 8: < 32 KB (L1)`
  - `Peak Clock Speed`
- **Beat-by-Beat Timeline:**
  - `184.00 - 193.50s`: Left side: Display `4 MB` array card. Spawn `4 MB` auxiliary buffer. Sum to `8 MB`.
  - `193.50 - 203.50s`: Merge Sort array arrows shuttle across cache boundary into RAM. Red warning badge: `High Memory Bus Traffic`.
  - `203.50 - 213.80s`: Right side: QuickSort `4 MB` array partitions recursively: $4\text{MB} \to 2\text{MB} \to 1\text{MB}$.
  - `213.80 - 220.50s`: Subarray reaches `256 KB`. Animate container sliding into glowing L2 Cache block.
  - `220.50 - 228.00s`: Subarray reaches `32 KB`. Animate container dropping into golden L1 Core box with green badge: `1 ns Access Time`.

---

### `scene_07`: Data Movement: The True Cost of Physical Bytes
- **Class:** `Scene07(Scene)`
- **Time Window:** `228.00s -> 266.00s` (`target_duration: 38.00s`)
- **Spoken Audio Anchors:**
  - `[228.54-238.90]`: Second hardware reason: data movement. Comparing registers takes 1 cycle; writing back to memory costs far more.
  - `[239.64-248.32]`: Merge Sort writes every element into the buffer across all 20 levels: 20M to 40M memory writes.
  - `[248.94-261.30]`: Hoare QuickSort only swaps out-of-order elements: averages just 4.6M swaps (4x fewer memory writes!).
  - `[261.88-265.66]`: Comparing numbers is cheap; moving physical bytes is expensive.
- **Visual Anchor Carried:** The split-screen comparison structure carries forward into an operations counter scoreboard.
- **3 Key States:**
  1. *Opening State (228.5s - 238.5s):* Hardware cost comparison:
     - Top: `ALU Register Compare = 1 Clock Cycle` (instant cyan flash)
     - Bottom: `Memory Bus Write = 40-100 Clock Cycles` (heavy amber block move)
  2. *Densest State (239.0s - 253.0s):* Side-by-side data flow pipelines:
     - Left (Merge Sort): Streams of items copy downward into auxiliary buffer and back. Write counter ticks rapidly: `20M - 40M Writes`.
     - Right (QuickSort): Hoare pointers scan inward. Correct elements are skipped without writes (green checkmarks). Only invalid pairs swap. Counter: `~4.6M Swaps (~9.2M Writes)`.
  3. *Payoff State (253.0s - 266.0s):* Callout ratio badge locks in center: `4x Fewer Writes to RAM`. Golden architectural takeaway card slides down:
     - `Comparing Numbers is Cheap (Registers)`
     - `Moving Bytes is Expensive (Memory Bus)`
- **On-Screen Labels (Mobile-Safe):**
  - `Register: 1 Cycle`
  - `Memory Write: 40-100 Cycles`
  - `Merge: 20M - 40M Writes`
  - `Hoare: ~4.6M Swaps`
  - `4x Fewer Writes`
  - `Bytes Are Expensive`
- **Beat-by-Beat Timeline:**
  - `228.50 - 238.50s`: Construct CPU register comparison vs memory write visual. Show cycle cost ratio ($1 : 50$).
  - `238.50 - 248.50s`: Left panel: animate Merge Sort's 20 levels streaming elements into buffer. Digital odometer counts to `20M - 40M Writes`.
  - `248.50 - 258.00s`: Right panel: show Hoare partition pointers. Most elements skip writes. Animate swap arcs. Counter stops at `4.6M Swaps`.
  - `258.00 - 266.00s`: Animate comparison multiplier `4x Fewer Writes`. Lock closing motto card in center frame.

---

### `scene_08`: QuickSort's Achilles' Heel & C++ Introsort
- **Class:** `Scene08(Scene)`
- **Time Window:** `266.00s -> 304.00s` (`target_duration: 38.00s`)
- **Spoken Audio Anchors:**
  - `[266.36-275.56]`: Famous weakness: naive pivot on already-sorted data collapses partitioning tree.
  - `[276.32-283.86]`: Recursion depth hits 1,000,000 frames, comparisons hit 500 billion, and program crashes from stack overflow.
  - `[284.42-303.92]`: Real libraries don't use textbook algorithms: C++ uses Introsort (QuickSort + depth limit switch to HeapSort for guaranteed $O(N \log N)$ safety).
- **Visual Anchor Carried:** The QuickSort partition tree visual from previous scenes returns, contrasting a balanced tree against a degenerate line.
- **3 Key States:**
  1. *Opening State (266.0s - 275.0s):* Left side shows balanced tree (Depth = 20, $O(N \log N)$). Right side shows already-sorted input with naive pivot `A[0]`. The partition splits $(N-1)$ vs $0$.
  2. *Densest State (275.0s - 284.0s):* The right tree collapses into a single endless vertical chain plunging straight off bottom screen. Depth counter accelerates wildly: `20 -> 500 -> 10,000 -> 1,000,000 Frames`. Red flashing emergency banner: `STACK OVERFLOW CRASH`.
  3. *Payoff State (284.5s - 304.0s):* The crash box clears to reveal the C++ `std::sort` (Introsort) safety mechanism:
     - Block 1: `QuickSort Engine` (Default for raw speed)
     - Block 2: `Depth Monitor`: `Depth > 2 * log2(N) = 38`
     - Block 3: Dynamic switch to `HeapSort` (Guarantees $O(N \log N)$ safety net)
     - Base case: Subarrays $\le 16 \to$ `Insertion Sort`
     - Shield badge: `Guaranteed O(N log N) Worst-Case`
- **On-Screen Labels (Mobile-Safe):**
  - `Adversarial Input`
  - `Degenerate Spine`
  - `1M Call Frames`
  - `Stack Overflow Crash`
  - `C++ Introsort`
  - `Depth Limit: 38`
  - `HeapSort Safety Net`
  - `Guaranteed O(N log N)`
- **Beat-by-Beat Timeline:**
  - `266.00 - 275.00s`: Render balanced binary tree ($N=20$) vs degenerate linear spine on sorted input array.
  - `275.00 - 284.00s`: Animate call stack frames stacking up vertically. Depth counter hits `1,000,000`. Flash red warning rectangle: `STACK OVERFLOW`.
  - `284.00 - 294.00s`: Clear screen with high-tech C++ blue accent. Introduce `std::sort (Introsort)` flowchart.
  - `294.00 - 304.00s`: Animate recursion depth probe hitting threshold line (`Depth > 38`). Trigger arrow paths to `HeapSort` block. Lock emerald shield badge: `Guaranteed Worst-Case`.

---

### `scene_09`: Python's Timsort & The Final Silicon Synthesis
- **Class:** `Scene09(Scene)`
- **Time Window:** `304.00s -> 350.60s` (`target_duration: 46.60s`)
- **Spoken Audio Anchors:**
  - `[304.10-312.12]`: (Narration bridging telemetry from Introsort's safety net into Python & Java runtime engines).
  - `[313.88-326.38]`: Python and Java use Timsort: adaptive Merge Sort scanning for existing runs, tiny Insertion Sort blocks, and clean merges.
  - `[327.08-333.76]`: On real-world data with existing order, Timsort runs in linear O(N) time with guaranteed stability.
  - `[334.94-350.46]`: Speed is never Big-O alone. The true winner emerges at the intersection of mathematical bounds, algorithm design, and silicon hardware.
- **Visual Anchor Carried:** The library engine flowchart transitions from C++ to Python/Java, expanding into a visual run scanner.
- **3 Key States:**
  1. *Opening State (304.0s - 315.0s):* Visual data ribbon displaying partially sorted real-world data (clusters of ascending values). Header: `Python & Java: Timsort`.
  2. *Densest State (315.0s - 333.5s):* Timsort scanner head sweeps across the array:
     - Identifying contiguous ascending "Natural Runs" in emerald brackets
     - Padding mini-runs with `Insertion Sort` (size $\le 32$)
     - Merging runs upward in a balanced stack
     - Speed meter drops from $20N$ to $O(N)$ (~1,000,000 operations!). Badge: `Stable & O(N) Adaptive`.
  3. *Payoff State (334.0s - 350.6s):* Grand finale diagram. A glowing central triad connects three pillars:
     - Pillar 1 (Top): `Mathematical Bounds` (Information Limit $\lceil \log_2(N!) \rceil$)
     - Pillar 2 (Left): `Algorithm Design` (Adaptive Partitioning & Hybrids)
     - Pillar 3 (Right): `Physical Silicon` (L1/L2 Cache Locality & Memory Writes)
     - Center: Master resolution holding the definitive benchmark matrix for 1,000,000 numbers.
- **On-Screen Labels (Mobile-Safe):**
  - `Python / Java: Timsort`
  - `Natural Runs Detected`
  - `Adaptive O(N) Speed`
  - `Stable Key Order`
  - `Mathematical Bounds`
  - `Algorithm Design`
  - `Silicon Reality`
  - `The Complete Picture`
- **Beat-by-Beat Timeline:**
  - `304.00 - 313.80s`: Bridge telemetry visuals across C++ and Python/Java environments. Render real-world partially sorted array ribbon.
  - `313.80 - 324.00s`: Sweep green scanner over ribbon. Group ascending segments into `Run 1`, `Run 2`, `Run 3`. Annotate: `Natural Runs`.
  - `324.00 - 333.70s`: Show balanced merge stack zipping runs together. Dial highlights $O(N)$ runtime. Lock badge: `Stable Sort`.
  - `333.70 - 344.00s`: Dissolve to triangle diagram connecting `Math Bounds`, `Algorithm Design`, and `Silicon Reality`.
  - `344.00 - 350.60s`: Center triad lights up in gold. Summary benchmark matrix locks in with definitive 1M sorting metrics as final audio concludes.

---

## Verification Against Pipeline Constraints
1. **Contiguous Audio Windows:**
   - `Scene 1`: `0.00` to `35.50` (`35.50s`)
   - `Scene 2`: `35.50` to `65.00` (`29.50s`)
   - `Scene 3`: `65.00` to `102.50` (`37.50s`)
   - `Scene 4`: `102.50` to `141.00` (`38.50s`)
   - `Scene 5`: `141.00` to `184.00` (`43.00s`)
   - `Scene 6`: `184.00` to `228.00` (`44.00s`)
   - `Scene 7`: `228.00` to `266.00` (`38.00s`)
   - `Scene 8`: `266.00` to `304.00` (`38.00s`)
   - `Scene 9`: `304.00` to `350.60` (`46.60s`)
   - **Total Duration:** Exactly `350.60s`. Zero overlaps, zero gaps.
2. **Engine Integrity:** Manim Community Edition standard syntax only (`MovingCameraScene` for Scene 04, standard `Scene` for others). No deprecated ManimGL calls.
3. **Content Compliance:** Strict English/Math labels only. No subtitles or full narration text on screen. Short, high-impact mobile labels (1–4 words).
4. **Visual Progression:** Smooth handoffs with persistent visual anchors across parallel cut boundaries.