# Team Drawing

Paths: see [Paths.md](./Paths.md).

1. Audit existing source photos, identity notes, normalized references, and final drawings. Reuse validated outputs and resume at the first incomplete stage.
2. Find the target team's photos in `Context/`; determine names from filenames and visible name cards.
3. Inspect actual formats with `file`. Normalize unsupported or misidentified files to reference copies; preserve originals.
4. Inspect every reference and record an explicit identity map: name, source image, position, and distinguishing features. Include team members only.
5. Resolve uncertain identities with the user before generation.
6. Generate a portrait sheet using all confirmed members:
   - realistic black-and-white pen-and-ink line art with light cross-hatching and faithful likeness
   - white background for easy printing
   - consistent head-and-shoulders framing, portrait only
   - each person exactly once
   - exact name centered below each portrait
7. Choose a balanced, near-square grid for the member count; keep portraits large and evenly spaced. Use multiple sheets if one would make faces or names too small.
8. State portrait order and identity mapping explicitly in the prompt to prevent swapped labels.
9. Inspect the generated sheets and verify every confirmed member appears once with the correct likeness, spelling, and label.
10. Save final PNG(s) as `Drawings/team-<number>-line-portraits[-<page>].png`; preserve generated originals.
11. Show the inspected result to the user for validation before treating it as complete.
