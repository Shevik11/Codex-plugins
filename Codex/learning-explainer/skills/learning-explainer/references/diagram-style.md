# Whiteboard diagram style

Reference look: mint-green rounded boxes on a light gray grid, connected by smooth curved arrows, flowing left to right.

## Tokens

| Element | Value |
|---|---|
| Canvas | `viewBox="0 0 680 H"`, width 100%. H = bottom of lowest box + 50 |
| Background | `#F3F3F3` with a 50px grid of `#E2E2E2` lines, 1px |
| Box fill | `#ADF0C7` |
| Box border | `#222222`, 1.2px |
| Box corner radius | `rx="14"` |
| Box size | 170-190 wide, 70 tall (single line: 56 tall) |
| Title text | class `th`, fill `#14432A` |
| Subtitle text | class `ts`, fill `#2E6B48`, max ~5 words |
| Connector | `#333333`, 1.3px, `fill="none"` |
| Arrowhead | small solid triangle, same color |

## Layout rules

- Columns flow left to right: column x ≈ 60, 240-250 (if 3 columns, narrow boxes to ~150), 420.
- Vertical gap between boxes in a column: at least 50px.
- Connector starts at the vertical middle of the source box's right edge and ends ~4px before the target box's left edge (the arrowhead fills the gap).
- Curve shape: cubic Bézier with horizontal tangents at both ends:
  `M x1 y1 C (x1+80) y1, (x2-90) y2, x2 y2`. This gives the S-curve from the reference.
- Fan-out: several connectors leave the same point on the source box.
- Connectors must not cross other boxes. If they would, reorder the boxes in the column.
- Text centered in boxes with `text-anchor="middle" dominant-baseline="central"`. Title at box y+26, subtitle at y+46 (70px box).
- Check text width: ~8px per character for titles, ~7px for subtitles, plus 24px padding. Widen the box or shorten the label if it does not fit.
- Colors are fixed hex on purpose (the whiteboard does not invert in dark mode). Do not mix in theme color classes.

## Template (2 sources, 3 targets)

```svg
<svg width="100%" viewBox="0 0 680 400" role="img">
  <title>Short title</title>
  <desc>One sentence describing what the diagram shows.</desc>
  <defs>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M1 1L9 5L1 9Z" fill="#333333"/>
    </marker>
    <pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">
      <path d="M50 0H0V50" fill="none" stroke="#E2E2E2" stroke-width="1"/>
    </pattern>
  </defs>
  <rect x="0" y="0" width="680" height="400" fill="#F3F3F3"/>
  <rect x="0" y="0" width="680" height="400" fill="url(#grid)"/>

  <path d="M230 125C310 125 330 65 416 65"   fill="none" stroke="#333333" stroke-width="1.3" marker-end="url(#ah)"/>
  <path d="M230 125C310 125 330 185 416 185" fill="none" stroke="#333333" stroke-width="1.3" marker-end="url(#ah)"/>
  <path d="M230 255C310 255 330 315 416 315" fill="none" stroke="#333333" stroke-width="1.3" marker-end="url(#ah)"/>

  <g>
    <rect x="60" y="90" width="170" height="70" rx="14" fill="#ADF0C7" stroke="#222222" stroke-width="1.2"/>
    <text class="th" x="145" y="116" text-anchor="middle" dominant-baseline="central" style="fill:#14432A">Source A</text>
    <text class="ts" x="145" y="136" text-anchor="middle" dominant-baseline="central" style="fill:#2E6B48">short subtitle</text>
  </g>
  <!-- repeat the box group for: (60,220) Source B; (420,30), (420,150), (420,280) targets, width 180 -->
</svg>
```

(The comment above is only for this reference; the Visualizer forbids comments, so omit it in real output.)

## Mermaid fallback (only when SVG cannot render)

```
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ADF0C7','primaryBorderColor':'#222222','primaryTextColor':'#14432A','lineColor':'#333333','background':'#F3F3F3'},'flowchart':{'curve':'basis'}}}%%
flowchart LR
  A([Source A]) --> C([Target 1])
  A --> D([Target 2])
  B([Source B]) --> E([Target 3])
```
