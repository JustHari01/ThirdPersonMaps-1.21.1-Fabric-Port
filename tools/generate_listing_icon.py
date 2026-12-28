from PIL import Image, ImageDraw
from pathlib import Path
import argparse
import math
import random

parser = argparse.ArgumentParser(description="Render the port's listing icon.")
parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "media")
out = parser.parse_args().output
out.mkdir(parents=True, exist_ok=True)
im = Image.new("RGB", (128, 128))
px = im.load()
for y in range(128):
    for x in range(128):
        glow = max(0, 1 - math.hypot(x - 61, y - 53) / 87)
        px[x, y] = (int(19 + 18 * glow), int(44 + 56 * glow), int(55 + 58 * glow))
d = ImageDraw.Draw(im)
for x in range(8, 128, 12):
    d.line((x, 0, x, 127), fill=(31, 69, 78), width=1)
for y in range(8, 128, 12):
    d.line((0, y, 127, y), fill=(31, 69, 78), width=1)
d.rectangle((2, 2, 125, 125), outline="#42717a", width=1)
d.polygon([(13,86),(40,99),(73,85),(102,96),(119,82),(113,101),(74,113),(42,112),(16,100)], fill="#19333b")

outline = [(12,36),(43,26),(76,34),(111,22),(117,83),(79,99),(46,91),(17,103)]
d.polygon([(x+2,y+4) for x,y in outline], fill="#132a30")
d.polygon(outline, fill="#593e31")
panels = [
    ([(15,38),(43,29),(47,87),(20,98)], "#d7b574"),
    ([(43,29),(75,37),(79,95),(47,87)], "#b99459"),
    ([(75,37),(108,26),(113,80),(79,95)], "#ddbc7d"),
]
mask = Image.new("L", im.size)
md = ImageDraw.Draw(mask)
for poly, color in panels:
    d.polygon(poly, fill=color)
    md.polygon(poly, fill=255)

terrain = Image.new("RGBA", im.size)
t = ImageDraw.Draw(terrain)
t.polygon([(12,67),(24,57),(32,59),(43,47),(54,57),(65,44),(80,50),(92,40),(101,45),(113,35),(117,57),(98,68),(86,65),(73,79),(50,72),(33,84),(15,82)], fill="#81995e")
t.polygon([(16,81),(29,68),(41,70),(50,62),(63,68),(75,57),(92,60),(104,49),(114,51),(116,75),(101,83),(86,83),(73,89),(54,82),(40,92),(18,93)], fill="#547d55")
t.polygon([(87,39),(83,47),(75,50),(72,58),(65,62),(69,69),(60,72),(58,79),(63,88),(57,94),(65,96),(69,89),(65,80),(69,75),(77,70),(74,63),(80,56),(82,51),(90,47),(95,40)], fill="#418b9c")
t.line([(88,40),(85,46),(77,51),(74,58),(68,63),(72,69),(63,75),(61,80),(65,87)], fill="#7eb9b1", width=1)
rng = random.Random(74)
for _ in range(94):
    x, y = rng.randrange(17,112), rng.randrange(44,93)
    if ((x < 43 and y > 68) or (x > 84 and y > 56) or (44 < x < 58 and y > 67)):
        c = rng.choice(["#365f48","#416e4c","#608650"])
        t.rectangle((x,y,x+2,y+2), fill=c)
        t.point((x+1,y-1), fill=c)
im.paste(terrain, (0,0), Image.composite(terrain.getchannel("A"), Image.new("L", im.size), mask))
d = ImageDraw.Draw(im)
d.line([(43,29),(47,87)], fill="#906a40", width=2)
d.line([(75,37),(79,95)], fill="#906a40", width=2)
d.line([(16,39),(20,97)], fill="#f0d497", width=1)
d.line([(76,38),(108,28)], fill="#f0d497", width=1)
d.rectangle((94,63,98,67), fill="#e8d6a1")
d.rectangle((95,64,97,66), fill="#8b4635")

# A small compass badge anchors the composition within safe margins.
d.ellipse((12,94,38,120), fill="#132b34")
d.ellipse((13,93,37,117), fill="#b68b51", outline="#513c31", width=2)
d.ellipse((16,96,34,114), fill="#294953", outline="#e2bc76")
d.polygon([(25,98),(28,106),(25,112),(22,106)], fill="#e8d59a")
d.polygon([(25,98),(28,106),(25,106)], fill="#b04e38")
for size in (400, 512):
    im.resize((size, size), Image.Resampling.NEAREST).save(out / f"listing-icon-{size}.png", optimize=True)
print("Created original map listing icons")
