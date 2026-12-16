# Recipe: Algorithms, Graphs & AI/ML Visuals (100% Optional Playbook)

> **OPTIONAL PLAYBOOK:** Use these ManimCE 0.22 patterns for Sorting, Pathfinding (Dijkstra/A*), Backtracking, Trees, Logic Gates, Blockchain/Hashing, Neural Networks, Self-Attention, CNNs, and Clustering. Adapt or replace freely.

---

## 1. Persistent-Identity Rule (Sorting, Queues, Caches)
When animating Sorting (Bubble, Merge, QuickSort), LRU Cache, or Data Pipelines:
- **Move the actual item (bar + numeral together), never just morph numbers in place!** Moving physical objects along shallow arc paths (`ArcBetweenPoints` or curved swap lanes) makes comparisons and swaps instantly clear.
- Track each item by a **stable logical ID** (not its current array index). After swapping two bars visually, swap their references in your Python list to stay in sync.
- **Reserve a Motion Lane:** Leave clear vertical space above and below bars/cards so swapping items never collide with headers or each other.

```python
# Clean swap of two persistent (bar + label) VGroups
def swap_items(scene, items, i, j, run_time=0.6):
    a, b = items[i], items[j]
    pos_a, pos_b = a.get_center(), b.get_center()
    scene.play(
        MoveAlongPath(a, ArcBetweenPoints(pos_a, pos_b, angle=-PI / 3)),
        MoveAlongPath(b, ArcBetweenPoints(pos_b, pos_a, angle=-PI / 3)),
        run_time=run_time,
        rate_func=smooth,
    )
    items[i], items[j] = items[j], items[i]
```

---

## 2. Grids, Mazes & Pathfinding (Dijkstra vs. A*, Backtracking, CNN)
- Build grids using `VGroup(*cells).arrange_in_grid(rows=R, cols=C, buff=0.05)` and scale to fit inside the safe zone before animating.
- **Side-by-Side Race:** For *Dijkstra vs. A** or *BFS vs. DFS*, place two identical compact grids left and right, use a consistent 4-color state legend (`Unvisited`, `Frontier`, `Visited`, `Shortest Path`), and step both using the same rhythm so the speed/area difference jumps off the screen.
- **CNN 3×3 Filter:** Slide a glowing `SurroundingRectangle` (`color=YELLOW`) across the input pixel grid while updating the corresponding output feature-map cell via `TransformFromCopy` or a live connector line.

---

## 3. Trees, Networks & Graphs (Huffman, BFS/DFS, Braess's Paradox, Social Graphs)
- **Arrange nodes BEFORE creating edges/arrows**, so connectors attach cleanly to node boundaries (`buff=0.1` or `node.get_right()` → `next_node.get_left()`).
- If you scale the full graph to fit the frame, include **nodes, edges, and labels in the same `VGroup`** before scaling so arrows stay locked to nodes.
- For **Logic Gates & Blockchain/SHA-256**, animate input bits (`0`/`1`) traveling along wires into the gate/hash block, flash the block briefly on arrival, then emit the transformed output.

---

## 4. AI/ML Visual Blueprints
- **Neural Networks (Perceptron → Deep Learning):**
  - Keep layer counts clean (e.g., `3 → 5 → 4 → 2` nodes) so edges remain visually readable on 360px phone screens.
  - Encode **weight magnitude** via line `stroke_width` and **sign** via color (`BLUE` positive, `RED` negative). Pulse signals layer-by-layer (`LaggedStart`), never all layers at once.
- **Transformers & Self-Attention:**
  - Place token pills in a clean horizontal row (`["The", "bank", "of", "the", "river"]`).
  - Draw `CurvedArrow` or `ArcBetweenPoints` from the focal query token to target tokens, where **line opacity & thickness = attention weight**.
- **K-Means & Overfitting:**
  - Keep synthetic data points fixed while centroids move (`centroid.animate.move_to(...)`) and recolor clusters cleanly.
  - For Overfitting vs. Underfitting, compare 3 curves (Linear, Smooth Fit, High-Degree Wiggle) on the **exact same fixed scatter points**.
