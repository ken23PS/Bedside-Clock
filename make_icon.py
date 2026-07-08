from PIL import Image, ImageDraw

BG = (0, 0, 0, 255)
FG = (255, 43, 43, 255)  # matches the app's default "LED Red" theme

SEGMENTS = {
    '0': set('abcdef'),
    '1': set('bc'),
    '2': set('abged'),
    '3': set('abgcd'),
    '4': set('fgbc'),
    '5': set('afgcd'),
    '6': set('afgecd'),
    '7': set('abc'),
    '8': set('abcdefg'),
    '9': set('abcdfg'),
}

def draw_digit(draw, x, y, w, h, ch, color, r):
    t = w * 0.24
    segs = SEGMENTS[ch]
    def rrect(box):
        draw.rounded_rectangle(box, radius=r, fill=color)
    if 'a' in segs:
        rrect([x + t*0.55, y, x + w - t*0.55, y + t])
    if 'g' in segs:
        rrect([x + t*0.55, y + h/2 - t/2, x + w - t*0.55, y + h/2 + t/2])
    if 'd' in segs:
        rrect([x + t*0.55, y + h - t, x + w - t*0.55, y + h])
    if 'f' in segs:
        rrect([x, y, x + t, y + h/2 + t*0.55])
    if 'b' in segs:
        rrect([x + w - t, y, x + w, y + h/2 + t*0.55])
    if 'e' in segs:
        rrect([x, y + h/2 - t*0.55, x + t, y + h])
    if 'c' in segs:
        rrect([x + w - t, y + h/2 - t*0.55, x + w, y + h])

def make_master(size=1024):
    img = Image.new('RGBA', (size, size), BG)
    d = ImageDraw.Draw(img)

    text = "1024"
    digit_w = size * 0.155
    digit_h = size * 0.38
    gap = size * 0.045
    colon_w = size * 0.06
    seg_r = w_r = digit_w * 0.10

    total_w = digit_w * 4 + gap * 3 + colon_w + gap * 2
    start_x = (size - total_w) / 2
    y = (size - digit_h) / 2

    x = start_x
    positions = []
    for i, ch in enumerate(text):
        positions.append((x, ch))
        x += digit_w + gap
        if i == 1:
            x += colon_w + gap * 2 - gap

    for x, ch in positions:
        draw_digit(d, x, y, digit_w, digit_h, ch, FG, seg_r)

    colon_x = start_x + digit_w * 2 + gap * 2
    dot = size * 0.028
    cx = colon_x + colon_w/2 - dot/2
    d.rounded_rectangle([cx, y + digit_h*0.28, cx+dot, y + digit_h*0.28+dot], radius=dot/3, fill=FG)
    d.rounded_rectangle([cx, y + digit_h*0.62, cx+dot, y + digit_h*0.62+dot], radius=dot/3, fill=FG)

    return img.convert('RGB')

master = make_master(1024)
master.save('icon-1024.png')

for sz, name in [(180,'icon-180.png'), (192,'icon-192.png'), (512,'icon-512.png'), (32,'favicon-32.png')]:
    master.resize((sz, sz), Image.LANCZOS).save(name)

print("done")
