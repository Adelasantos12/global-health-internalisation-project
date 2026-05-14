# VISUAL ASSET PLAN (Updated for Interactive Complexity)

## 1. Aesthetic Framework: "Geneva/Oxford Academic"
- **Tone:** Analytical, minimal, epistemically cautious, complexity-oriented.
- **Background:** Clean white (#FFFFFF) or very light grey (#F8F9FA).
- **Lines:** Thin (0.5pt - 1pt), neutral grey (#6C757D), force-directed behavior.
- **Web Aesthetic:** The institutional graph is rendered as a complex, interconnected web (spiderweb-style) to visualize systemic risk and propagation reach.

## 2. Color Palette (Muted Academic)
- **Primary Text:** Dark Slate Grey (#2F4F4F)
- **Secondary Text / Annotations:** Medium Grey (#6C757D)
- **Node Categories (Clustering):**
  - Institutional (N02-N10): Muted Steel Blue (#4682B4)
  - Outcome/Aggregate (N11-N13): Deep Charcoal (#343A40)
  - Political/Contextual (N14-N21): Muted Amber (#D4AF37)
- **Alert / Gap / Risk:** Deep Crimson (#8B0000) - used for high-reach bottlenecks.

## 3. Typography Hierarchy
- **Headlines:** Sans-serif (Inter, Roboto, or Helvetica). Medium weight.
- **Body Text:** Serif (Merriweather or Georgia) for narrative; Sans-serif for data.
- **Annotations:** Monospace (Roboto Mono) for node IDs (e.g., N02).

## 4. Interactive Network Specifications (D3.js)
- **Layout:** Force-directed layout with alpha decay for stability.
- **Node Scaling:** Circle radius mapped to **Impact Reach (IR)** scores.
- **Link Scaling:** Line width mapped to **Edge Intensity** (intensity_numeric).
- **Behaviors:**
  - Dragging to explore clusters.
  - Hover highlights downstream propagation pathways.
  - Click to isolate "conversion chain" (N01 -> N02 -> N05 -> N11 -> N12).

## 5. Visual Specifications for Key Assets

### Visual 1: Research Architecture
- Static SVG showing the three-lane diagnostic flow (Empirical/Legal/Systems).

### Visual 3: Institutional Web (Interactive)
- Replaces static "Signal Loss" map.
- Visualizes the 21 nodes and 31 edges as a "spiderweb".
- Emphasis on **N02 (Legal Anchoring)** as the highest-reach structural node.

### Visual 2: Pudding Layer Metaphor
- Static cross-section showing structural conditionality and layer "setting".

## 6. Implementation & Export
- **Library:** D3.js (v7) integrated into RevealJS.
- **Export:** Exportable SVG snapshot of the optimized force layout.
