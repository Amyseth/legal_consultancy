from PIL import Image

# Load images
banner = Image.open('banner.png.jpeg').convert('RGB')
tie = Image.open('tie.png.jpeg').convert('RGB')

w, h = banner.size
pixels = banner.load()
mid_x = w // 2

# Find the bottom black border
border_bottom_y = h
for y in range(h // 2, h):
    r, g, b = pixels[mid_x, y]
    if r < 30 and g < 30 and b < 30: # Black border
        border_bottom_y = y
        while y < h:
            r2, g2, b2 = pixels[mid_x, y]
            if not (r2 < 30 and g2 < 30 and b2 < 30):
                border_bottom_y = y
                break
            y += 1
        break

if border_bottom_y == h:
    border_bottom_y = int(h * 0.75)

banner_cropped = banner.crop((0, 0, w, border_bottom_y))
cw, ch = banner_cropped.size
left_w = int(cw * 0.4)

cropped_pixels = banner_cropped.load()

# Find blue columns
is_blue_col = []
for x in range(left_w):
    col_has_blue = False
    for y in range(ch):
        r, g, b = cropped_pixels[x, y]
        if b > r + 20 and b > g + 20 and b > 80:
            col_has_blue = True
            break
    is_blue_col.append(col_has_blue)

groups = []
in_group = False
start = 0
for x in range(left_w):
    if is_blue_col[x] and not in_group:
        in_group = True
        start = x
    elif not is_blue_col[x] and in_group:
        in_group = False
        groups.append((start, x))
if in_group:
    groups.append((start, left_w))

if len(groups) >= 2:
    tx_start, tx_end = groups[-1] 
    ty_min, ty_max = ch, 0
    for x in range(tx_start, tx_end):
        for y in range(ch):
            r, g, b = cropped_pixels[x, y]
            if b > r + 20 and b > g + 20 and b > 80:
                ty_min = min(ty_min, y)
                ty_max = max(ty_max, y)
    tie_bbox = (tx_start, ty_min, tx_end, ty_max)
else:
    print("Could not isolate tie. Using fallback.")
    tie_bbox = (int(left_w*0.5), int(ch*0.2), int(left_w*0.9), int(ch*0.8))

tx1, ty1, tx2, ty2 = tie_bbox
for x in range(max(0, tx1-5), min(cw, tx2+5)):
    for y in range(max(0, ty1-5), min(ch, ty2+5)):
        cropped_pixels[x, y] = (255, 255, 255)

tw = tx2 - tx1
th = ty2 - ty1

tie_orig_w, tie_orig_h = tie.size
scale = (th * 1.1) / tie_orig_h
new_tw = int(tie_orig_w * scale)
new_th = int(tie_orig_h * scale)

tie_resized = tie.resize((new_tw, new_th), Image.Resampling.LANCZOS)

cx = tx1 + tw // 2
cy = ty1 + th // 2
px = cx - new_tw // 2
py = cy - new_th // 2

banner_cropped.paste(tie_resized, (px, py))
banner_cropped.save('final_logo.png')
print("Successfully saved final_logo.png")
