# UI preview flow

Part of the [hoi4-scripted-gui](../SKILL.md) skill. Read before designing a new or redesigned window, before you show the user any picture of one, and before you call a window ready.

A prototype page shows what is in the window, what each control does and where it leads. A style preview shows how it will look. Only a render of the real files shows the window, so that render is the picture the user confirms.

## The order

1. **Prototype page for structure and navigation.** Build a prototype page of the window (`hoi4-feature-planning/references/playable-prototype.md`): its parts, its controls, its states and where each button leads. Try a real choice and its repeat use for [player enjoyment](../../hoi4-feature-planning/SKILL.md#player-enjoyment) before drawing the target. The user tries it and corrects the structure there.
2. **Style previews with `hoi4-imagegen`.** Generate one to three pictures of the whole window with the parts of that page and its real texts (`hoi4-feature-assets/references/generation-and-review.md`). Add each one with `preview.py add --kind concept`, which labels it "STYLE PREVIEW, NOT THE IMPLEMENTATION". Every time you show one, tell the user that it is the target and not the window yet. When it invents or drops a control, correct the picture before anybody chooses it.
3. **The user picks or corrects, with both in front of them.** Show the prototype page and the style previews together, each labelled, with your recommendation. The chosen picture then has the page's structure, so nothing is left open between the two.
4. **Implementation.** Take the chosen picture apart and build it as [From the reference to the window](../SKILL.md#from-the-reference-to-the-window) says.
5. **The render of the real files decides.** Render the built window with `hoi4.gui_render` (and the map render where the window sits on the map) at true size, check it, and show it beside the chosen style preview. The user confirms this render before you call the window ready. Record the answer with `preview.py feedback <id> --verdict accepted --text "<their words>"`. `preview.py gate --final` holds a window whose last shown picture is a style preview, or whose render the user has not confirmed.

Compare the same interaction in the finished window with the prototype. Pass the action and result to the gameplay reviewer with the available in-game evidence under `hoi4-live-playtest`. A render can show a readable cost. Only play can show whether paying it feels worthwhile.

## Rules

- What the controls do comes from the prototype page and the engine. Places, sizes, materials and ornament come from the chosen picture. Leave it only for an engine limit, and name that limit.
- Never count a generated picture as evidence that something works. A style preview proves nothing about the mod. A ready or done claim about a window needs a render of the real files, and the Stop hook does not accept a style preview or a wireframe as one.
- Where the render cannot show the screen truthfully, say so and name what cannot be seen. Known gaps in `hoi4.gui_render`: a mod's truetype fonts are not used and grids the game fills at run time draw empty (hoi4-agent-tools issue 393). A country flag or portrait slot needs its country in the scenario (`<element>.countryTag` and `<element>.ideology` for a flag), or it renders empty. Write, for example, "the render leaves the leader portrait slot empty, the game fills it". Never fill the gap with a generated picture.
- A wireframe (`preview.py wireframe`) is a layout drawing for when no image route is set up. It is labelled as a wireframe and proves nothing finished either.
- For a small repair of an existing window, skip steps 1 to 3 when the structure and look stay as they are. Step 5 still applies.
