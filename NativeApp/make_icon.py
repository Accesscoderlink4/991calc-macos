from pathlib import Path
from collections import deque
from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "app-icon-base.png"
RESOURCES = ROOT / "991Calc for macOS.app" / "Contents" / "Resources"
SOURCE_OUT = RESOURCES / "AppIconSource.png"
ICONSET = RESOURCES / "AppIcon.iconset"


def rounded_icon(source: Image.Image, size: int = 1024) -> Image.Image:
    source = source.convert("RGB")
    w, h = source.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    icon = source.crop((left, top, left + side, top + side)).resize(
        (size, size), Image.Resampling.LANCZOS
    ).convert("RGBA")

    pixels = icon.load()
    seen = bytearray(size * size)
    q = deque()

    def is_edge_bg(x: int, y: int) -> bool:
        r, g, b, _ = pixels[x, y]
        avg = (r + g + b) / 3
        neutral = max(r, g, b) - min(r, g, b)
        return avg > 145 and neutral < 28

    def push(x: int, y: int) -> None:
        i = y * size + x
        if not seen[i] and is_edge_bg(x, y):
            seen[i] = 1
            q.append((x, y))

    for i in range(size):
        push(i, 0)
        push(i, size - 1)
        push(0, i)
        push(size - 1, i)

    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < size and 0 <= ny < size:
                push(nx, ny)

    draw = ImageDraw.Draw(icon)
    # Remove generated brand-like lettering from the source image before packaging.
    draw.rounded_rectangle((170, 86, 380, 144), radius=8, fill=(31, 34, 36, 255))
    draw.rounded_rectangle((170, 148, 350, 184), radius=6, fill=(31, 34, 36, 255))
    try:
        title_font = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 30)
        small_font = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 17)
    except OSError:
        title_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    draw.text((184, 96), "991Calc", fill=(238, 240, 242, 255), font=title_font)
    draw.text((185, 154), "for macOS", fill=(218, 63, 91, 255), font=small_font)

    alpha = Image.new("L", (size, size), 255)
    alpha_pixels = alpha.load()
    for y in range(size):
        row = y * size
        for x in range(size):
            if seen[row + x]:
                alpha_pixels[x, y] = 0
    alpha = alpha.filter(ImageFilter.GaussianBlur(0.5))

    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((18, 18, size - 18, size - 18), radius=210, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(0.2))
    alpha = Image.composite(alpha, Image.new("L", (size, size), 0), mask)

    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(icon, (0, 0), alpha)
    return out


def save_iconset(master: Image.Image) -> None:
    ICONSET.mkdir(parents=True, exist_ok=True)
    specs = [
        ("icon_16x16.png", 16),
        ("icon_16x16@2x.png", 32),
        ("icon_32x32.png", 32),
        ("icon_32x32@2x.png", 64),
        ("icon_128x128.png", 128),
        ("icon_128x128@2x.png", 256),
        ("icon_256x256.png", 256),
        ("icon_256x256@2x.png", 512),
        ("icon_512x512.png", 512),
        ("icon_512x512@2x.png", 1024),
    ]
    for name, size in specs:
        master.resize((size, size), Image.Resampling.LANCZOS).save(ICONSET / name)


def main() -> None:
    master = rounded_icon(Image.open(SOURCE))
    SOURCE_OUT.parent.mkdir(parents=True, exist_ok=True)
    master.save(SOURCE_OUT)
    save_iconset(master)
    print(SOURCE_OUT)
    print(ICONSET)


if __name__ == "__main__":
    main()
