# Recipe: Storytelling, Show > Tell & Pacing (100% Optional Playbook)

> **OPTIONAL PLAYBOOK:** Use these storytelling and choreography principles when designing `plan.md` and Manim scene sequences. Adapt freely to fit any topic (STEM, Finance, Business, or General Explainers).

---

## 1. Four Proven Narrative Arcs (Pick What Fits the Topic)

1. **Mystery → Investigation → Resolution** *(Best for Paradoxes, Finance Traps, Counterintuitive Facts)*
   - Open with the surprising claim or contradiction → explore it visually step-by-step → reveal the hidden mechanism → show the clean takeaway.
2. **Build Up → Payoff** *(Best for Compounding, Fourier Epicycles, Neural Networks, Blockchain)*
   - Start with one dead-simple building block → combine blocks progressively → zoom out to reveal the powerful emergent result.
3. **Two Perspectives → Unity** *(Best for Math Proofs, Economics Trade-offs, Algorithms)*
   - Show Perspective A (e.g., formula/numbers) → show Perspective B (e.g., geometry/visual intuition) → merge them into one unified insight.
4. **Wrong → Less Wrong → Right** *(Best for Overfitting, Investing Mistakes, Survivorship Bias)*
   - Show the naive intuition → visibly break it with a counterexample → refine it until the real principle clicks.

---

## 2. Core Visual Storytelling Rules

- **Show > Tell (Top Priority):** Never waste screen space repeating what the narrator is saying word-for-word. Let the geometry, curve, or motion *demonstrate* the claim while voiceover supplies the *why*.
- **Progressive Disclosure:** Never drop a dense 10-element diagram or full equation on frame 1. Build it piece by piece in sync with the narration beats.
- **Transform, Don't Replace:** When a concept evolves (e.g., a circle unrolling into a triangle, or a simple formula expanding), morph it (`TransformMatchingShapes` / `TransformMatchingTex`) instead of `FadeOut` + `FadeIn`.
- **Carry a Visual Anchor Across Scenes:** When Scene `N` hands off to Scene `N+1`, reuse the same focal object, color identity, or axis position so the viewer doesn't have to re-learn the diagram every 30 seconds. Reserve full-screen clears strictly for real chapter breaks.

---

## 3. Beat-by-Beat Pacing Defaults (10-Min Explainer Rhythm)

| Beat Type | Typical Duration | Motion Character |
| :--- | :--- | :--- |
| Short label entrance / swap | `0.25 – 0.5 s` | Clean `FadeIn` / short `shift`; stable baseline |
| First meaningful transformation | `0.8 – 1.4 s` | `smooth` easing; clear, trackable path |
| Repeated familiar step | `0.4 – 0.8 s` | Faster rhythm once viewer knows the pattern |
| Physical / live data simulation | `2.0 – 5.0 s` | `linear` time; steady readable progression |
| Key "Aha!" payoff hold | `1.2 – 2.0 s` | Hold the visual proof; subtle `Indicate` or `Circumscribe` |

- **Avoid Static Dead Air:** Never leave a frame 100% frozen for more than ~2 seconds while the narrator keeps speaking—add subtle visual focus (highlighting the term being discussed, stepping a pointer, or gently evolving a tracker).
- **One Focus Per Beat:** Don't animate 4 unrelated things simultaneously—establish state, perform one clear action, let the consequence register.
