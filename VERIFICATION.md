# How to verify descriptions and pictures

Run this after adding or changing a phrase, its explanation, its example (`phrases.py`) or its picture (`pictures.py`). A phrase is done when it passes the automatic check **and** an agent review.

Run all commands from the project root, in the same shell.

## What a good entry looks like

**Text**

- The explanation says what the idiom means, with nothing reversed or shifted. For example, "the last straw" is the problem you can **not** accept.
- The example is natural, correct English, uses the phrase and agrees with the explanation.

**Picture** (120x50 pixels, black only)

- It shows the **meaning** (the explanation), not the literal words of the idiom.
- Someone who has not seen the text can guess the idea.
- It uses characters only where the meaning is about people. Otherwise it uses objects, signs or diagrams.
- Allowed characters are rabbits, cats, dogs, bears, foxes and flowers. No birds.
- A short label is fine when the drawing alone is unclear.

## Step 1: automatic check

It finds missing pictures, text cut with `...` and anything drawn over a picture, using the settings in `configuration.cfg`.

```bash
uv run python - <<'EOF'
import sys
import renderer as r
from config import load_config
from phrases import PHRASES
from pictures import _PICTURES, draw_picture

c = load_config()
screen = r.Renderer(c.phrases_per_screen, c.phrase_font_size,
                    c.explanation_font_size, c.example_font_size)
names = {phrase for phrase, *_ in PHRASES}
problems = [f'no picture: {name}' for name in sorted(names - set(_PICTURES))]
problems += [f'picture without a phrase: {name}' for name in sorted(set(_PICTURES) - names)]

draw_line = r._draw_line
def checked_line(draw, y, text, font, max_width=r.SCREEN_WIDTH - 2 * r.MARGIN):
    if draw.textlength(text, font=font) > max_width:
        problems.append(f'text is cut: {text}')
    draw_line(draw, y, text, font, max_width)
r._draw_line = checked_line

box = (r.PICTURE_LEFT, r.PICTURE_TOP, r.SCREEN_WIDTH - r.MARGIN, r.SCREEN_HEIGHT - 1)
for entry in PHRASES:
    black, _ = screen.render([entry])
    picture = draw_picture(entry[0])
    if c.phrases_per_screen == 1 and picture and black.crop(box).tobytes() != picture.tobytes():
        problems.append(f'picture is overlapped: {entry[0]}')

print('\n'.join(problems) or f'OK: {len(PHRASES)} phrases')
sys.exit(1 if problems else 0)
EOF
```

Fix everything it reports before the review. With more than one phrase per screen, only the text is checked.

## Step 2: export the review files

Each phrase gets its own folder with `picture.png` (enlarged 6 times) and `text.txt`. Keep the output outside the project, because deploying copies the whole project folder to the Pi.

```bash
OUT=$(mktemp -d)
cat > "$OUT/export.py" <<'EOF'
import sys
from pathlib import Path

sys.path.insert(0, '.')
from PIL import Image

from phrases import PHRASES
from pictures import draw_picture

root = Path(sys.argv[1])
for number, (phrase, explanation, example) in enumerate(PHRASES, start=1):
    folder = root / f'{number:02d}'
    folder.mkdir(parents=True, exist_ok=True)
    picture = Image.new('RGB', (120, 50), (232, 232, 224))
    picture.paste((0, 0, 0), mask=draw_picture(phrase).point(lambda v: 255 if v == 0 else 0, '1'))
    framed = Image.new('RGB', (740, 320), (120, 120, 120))
    framed.paste(picture.resize((720, 300), Image.NEAREST), (10, 10))
    framed.save(folder / 'picture.png')
    (folder / 'text.txt').write_text(
        f'Phrase: {phrase}\nExplanation: {explanation}\nExample: {example}\n')
print(f'{len(PHRASES)} folders in {root}')
EOF
uv run python "$OUT/export.py" "$OUT/round1"
```

## Step 3: agent review

Ask Claude Code to review with **one separate agent run for each phrase**. A fresh agent has not seen the other phrases or the drawing code, so it judges the picture the way a new reader would.

- Start one agent per folder. Never give one agent several phrases.
- At most 20 agents can run at once (the default limit), so start the rest as earlier ones finish.
- Agents only report. They must not edit files.
- Do not tell the agent the phrase, what the picture is meant to show or what you changed.

Prompt for each agent, with `<folder>` replaced by the full path of the phrase's folder:

```text
Check one picture for an English idiom flashcard, drawn in a 120x50 black-and-white
e-paper area (shown enlarged 6x). Do not edit or create files. Folder: <folder>

Step 1: Read ONLY picture.png. Before opening anything else, write one sentence saying
what idea it conveys.
Step 2: Then read text.txt (phrase, explanation, usage example).
Step 3: Judge
 (a) whether the explanation is accurate and the example is natural, correct English
     that matches it;
 (b) how well the picture conveys the explanation, 1-5, based on your sentence from
     step 1;
 (c) real drawing defects. A real defect makes something unreadable or ambiguous:
     shapes or text that touch or overlap, clipped letters, a speech bubble that does
     not point to its speaker, an object that reads as something else. List cosmetic
     remarks separately; they do not cause a FAIL.
Allowed characters: rabbits, cats, dogs, bears, foxes and flowers. No birds.

Reply in at most 7 lines:
BLIND: your sentence from step 1
TEXT: OK, or the problem
SCORE: 1-5
DEFECTS: real defects, or none
COSMETIC: remarks, or none
VERDICT: PASS (score 4 or higher, text OK, no real defects) or FAIL
FIX: if FAIL, one concrete change that fits the space
```

Score guide:

| Score | The blind sentence |
|---|---|
| 5 | says the same as the explanation |
| 4 | has the right idea, with a detail missing |
| 3 | is related, but could mean something else |
| 1-2 | misses the meaning |

## Step 4: fix and check again

1. Read every FAIL. Decide whether the reviewer is right, and note any suggestion you reject and why.
2. Fix wrong text in `phrases.py` and drawings in `pictures.py`.
3. Run step 1 again.
4. Export to a new folder and list what changed. Compare against the previous round, so that a shared drawing helper cannot silently change a picture that already passed:

   ```bash
   uv run python "$OUT/export.py" "$OUT/round2"
   diff -rq "$OUT/round1" "$OUT/round2"
   ```

5. Review **every changed phrase** again, each in a new agent run. Do not continue an old agent, because it already knows the answer.
6. Repeat with `round3`, `round4` and so on until every changed phrase passes. If a phrase keeps failing, redesign its picture instead of adjusting it again.

## Step 5: check on the real screen

Agents see an enlarged image. Small text and thin lines can look different on e-paper.

1. Deploy and start the app with `./run_remote.sh` (see `README.md` if the autostart service is enabled).
2. Check on the display that labels and details are readable.

## Report

Finish with:

- the number of phrases checked, passed and failed in each round;
- every change to explanations or examples, quoting the old and new text;
- failures or reviewer remarks left unfixed;
- whether the result was checked on the real screen.

## Drawing mistakes found before

| Mistake | Fix |
|---|---|
| A label touches a shape or the ground line | leave at least 1 empty pixel row or column |
| Letters such as "g" are clipped at the bottom edge | move the text up |
| A speech-bubble tail crosses an arm or points at a hand | use a side tail (`_speech`) that ends near the mouth |
| A prop reads as something else (a thermometer as a lollipop) | use its most recognisable outline |
| Two characters greeting do not look like strangers | show them introducing themselves |
