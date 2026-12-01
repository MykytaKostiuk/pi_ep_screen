# How to verify descriptions and pictures

Run this after adding or changing a phrase, its explanation, its examples (`resources/phrases.yml`) or its picture (`scenes/`). A phrase is done when it passes the automatic check **and** an agent review.

Run all commands from the `phrases_computing` folder, in the same shell. Afterwards run `uv run main.py` there to rebuild `../ep_screen/screens.db`.

## What a good entry looks like

**Text**

- The explanation says what the idiom means, with nothing reversed or shifted. For example, "the last straw" is the problem you can **not** accept.
- Each of the three examples is natural, correct English, uses the phrase and agrees with the explanation. They show different situations (not the same sentence reworded), and each fits the screen, also next to a picture.
- The type (idiom, proverb, phrasal verb and so on) is the right one for the phrase.

**Picture** (150x53 pixels; black and white, with some red)

- It shows the **meaning** (the explanation), not the literal words of the idiom.
- Someone who has not seen the text can guess the idea.
- It uses a character (animal, plant or the paperclip) only where what the character does or feels fits the explanation or the example, such as two animals introducing themselves or an eagle watching a bag. Otherwise it uses objects, signs or diagrams, taken from the example where possible.
- It never draws people (figures, faces or icons of them). Where a picture needs someone, it uses a character, adding a pose to it if needed.
- Across all pictures the characters are used about equally often, and a picture with two characters pairs different ones where the text allows. A good fit with the text comes before balance.
- Allowed characters are the ones in `characters/`: hare, cat, cow, tiger, chimpanzee, giraffe, koala, otter, hippo, daisy, eagle, dachshund, deer, paperclip, cherry (a pair) and beetroot. They are used as they are, never scaled or edited.
- A short label is fine when the drawing alone is unclear.
- Outside the red characters, red marks at most one detail, the one that carries the meaning (a warning sign, a flame, the key that was looked for), and most pictures need none. Draw it as a solid area or a line at least 2 px wide; keep ticks and small text black.

## Step 1: automatic check

It finds missing pictures, text cut with `...`, anything drawn over a picture, and inside a picture, parts outside it and texts over characters or other texts, using the settings in `configuration.cfg`. It cannot see a shape touching a label or two characters colliding. Every phrase needs a picture, so each one still without it is reported until it is drawn.

```bash
uv run python - <<'EOF'
import sys
import renderer as r
from config import load_config
from phrases import load_phrases, screens
from pictures import draw_picture
from scenes.canvas import SCENES, draw_scene

c = load_config()
PHRASES = load_phrases()
screen = r.Renderer(c)
names = {phrase for phrase, *_ in PHRASES}
problems = [f'no picture: {name}' for name in sorted(names - set(SCENES))]
problems += [f'picture without a phrase: {name}' for name in sorted(set(SCENES) - names)]

draw_line = r._draw_line
def checked_line(draw, y, text, font, x, max_width):
    if draw.textlength(text, font=font) > max_width:
        problems.append(f'text is cut: {text}')
    draw_line(draw, y, text, font, x, max_width)
r._draw_line = checked_line

box = (screen.picture_left, screen.picture_top, r.SCREEN_WIDTH, r.SCREEN_HEIGHT)
checked = set()
for entry in screens(PHRASES):  # every example of every phrase
    layers = screen.render(entry)
    picture = draw_picture(entry[0])
    if picture is None:
        continue
    if entry[0] not in checked:
        checked.add(entry[0])
        problems += [f'{entry[0]}: {problem}' for problem in draw_scene(entry[0]).problems()]
    if any(layer.crop(box).tobytes() != part.tobytes() for layer, part in zip(layers, picture)):
        problems.append(f'picture is overlapped: {entry[0]}')

print('\n'.join(problems) or f'OK: {len(PHRASES)} phrases')
sys.exit(1 if problems else 0)
EOF
```

Fix everything it reports before the review.

## Step 2: export the review files

Each phrase gets its own folder, named by its position in the list, with `picture.png` (enlarged 6 times) and `text.txt`. A phrase still waiting for its picture is skipped: it is not done until it has one and has passed the review. Keep the output outside the project, because deploying copies the whole project folder to the Pi.

```bash
OUT=$(mktemp -d)
cat > "$OUT/export.py" <<'EOF'
import sys
from pathlib import Path

sys.path.insert(0, '.')
from PIL import Image

from phrases import load_phrases
from pictures import draw_picture

PHRASES = load_phrases()
root = Path(sys.argv[1])
exported = 0
for number, (phrase, explanation, examples) in enumerate(PHRASES, start=1):
    if draw_picture(phrase) is None:
        continue
    exported += 1
    folder = root / f'{number:02d}'
    folder.mkdir(parents=True, exist_ok=True)
    picture = Image.new('RGB', (150, 53), (232, 232, 224))
    for layer, colour in zip(draw_picture(phrase), ((0, 0, 0), (178, 36, 32))):
        picture.paste(colour, mask=layer.point(lambda v: 255 if v == 0 else 0, '1'))
    framed = Image.new('RGB', (920, 338), (120, 120, 120))
    framed.paste(picture.resize((900, 318), Image.NEAREST), (10, 10))
    framed.save(folder / 'picture.png')
    (folder / 'text.txt').write_text(
        f'Phrase: {phrase}\nExplanation: {explanation}\n'
        + ''.join(f'Example {i}: {example}\n' for i, example in enumerate(examples, start=1)))
print(f'{exported} folders in {root}')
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
Check one picture for an English idiom flashcard, drawn in a 150x53 black, white and
red e-paper area (shown enlarged 6x). Do not edit or create files. Folder: <folder>

Step 1: Read ONLY picture.png. Before opening anything else, write one sentence saying
what idea it conveys.
Step 2: Then read text.txt (phrase, explanation, three usage examples).
Step 3: Judge
 (a) whether the explanation is accurate and each of the three examples is natural,
     correct English that matches it;
 (b) how well the picture conveys the explanation, 1-5, based on your sentence from
     step 1;
 (c) real drawing defects. A real defect makes something unreadable or ambiguous:
     shapes or text that touch or overlap, clipped letters, a speech bubble that does
     not point to its speaker, an object that reads as something else. List cosmetic
     remarks separately; they do not cause a FAIL.
The characters are fixed artwork, do not judge their style: hare, cat, cow, tiger,
chimpanzee, giraffe, koala, otter, hippo, daisy flower, eagle, dachshund, deer, a
paperclip with eyes, a pair of cherries and a beetroot.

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
2. Fix wrong text in `resources/phrases.yml` and drawings in `scenes/`.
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
| A speech-bubble tail crosses an arm or points at a hand | use a side tail (`speech`) that ends near the mouth |
| A prop reads as something else (a thermometer as a lollipop) | use its most recognisable outline |
| Two characters greeting do not look like strangers | show them introducing themselves |
| At 11 px the font runs letters together ("ra", "wa", "ca") | draw the word with `split_center` |
| A speech-bubble tail merges with an ear | end the tail a few pixels short |
| A drop, dot, cross or heart touches a frame or a character | leave at least 1 empty pixel row or column |
| A thought-bubble's circles merge with the bubble | start the bubble at least 12 px from where they lead |
| A heart drawn small reads as a diamond | keep the size at 4 or more, with its top notch cut |
