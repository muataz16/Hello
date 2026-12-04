# Decision Brief Slide Layout Spec

A single LAYOUT_WIDE slide divided into four visually distinct zones, always in this order (left-to-right, top-to-bottom reading flow).

## Zone Layout (13.3" x 7.5" canvas)

| Zone | Position | Content |
|------|----------|---------|
| Header | x:0.4, y:0.3, w:12.5, h:0.7 | Brief title + one-line situation trigger |
| Situation | x:0.4, y:1.1, w:12.5, h:0.9 | 2-3 sentence paragraph, no bullets |
| Options | x:0.4, y:2.1, w:6.0, h:2.6 | Left column: option cards (label + 1-line description each) |
| Trade-offs | x:6.7, y:2.1, w:6.2, h:2.6 | Right column: upside/cost pairs per option, aligned to the Options column |
| Recommendation | x:0.4, y:4.9, w:12.5, h:1.3 | Bottom banner, visually distinct (accent-colored background block), bold lead-in ("Recommendation:") |
| Footer | x:0.4, y:6.3, w:12.5, h:0.3 | Small italic note: "Prepared for review and approval — not yet actioned." |

## Visual Hierarchy Rules

- The Recommendation banner should have the strongest visual weight after the header — use a filled background block (accent or dark color) with white/light text, not just a text box on white.
- Options and Trade-offs columns should align row-by-row (Option A's trade-off sits directly across from Option A's card) so the eye can scan left-to-right per option without hunting.
- Use one accent color consistently for: option labels, the recommendation banner, and any highlighting of the winning option — this ties the visual story together.
- Keep the Situation section as plain paragraph text, not bullets — bullets there would visually compete with the Options section and blur the "context vs. choices" distinction that makes the brief scannable.

## Example Option Card Text Pattern

```
[Option Label]
One-line description of what this path involves.
```

## Example Trade-off Pairing Pattern

```
+ Faster time to deployment
– Higher upfront cost
```

Keep the +/– symbols or equivalent (up/down arrows, checkmark/x) consistent across every option so the parallel structure reads instantly.
