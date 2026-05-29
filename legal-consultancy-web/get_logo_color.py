from PIL import Image
import numpy as np

img = Image.open('final_logo.png').convert('RGB')
colors = img.getdata()

# Find colors where blue is the dominant channel
blue_colors = []
for r, g, b in colors:
    if b > r + 30 and b > g + 30: # clearly blue
        blue_colors.append((r, g, b))

if blue_colors:
    # Print the average blue color and most common blue colors
    avg_r = int(np.mean([c[0] for c in blue_colors]))
    avg_g = int(np.mean([c[1] for c in blue_colors]))
    avg_b = int(np.mean([c[2] for c in blue_colors]))
    print(f"Average blue: #{avg_r:02x}{avg_g:02x}{avg_b:02x} rgb({avg_r}, {avg_g}, {avg_b})")
    
    # Let's count occurrences
    from collections import Counter
    counter = Counter(blue_colors)
    most_common = counter.most_common(10)
    print("Most common blue colors:")
    for color, count in most_common:
        print(f"  #{color[0]:02x}{color[1]:02x}{color[2]:02x}: {count} occurrences")
else:
    print("No blue colors found!")
