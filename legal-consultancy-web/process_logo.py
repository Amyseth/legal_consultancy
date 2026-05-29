import cv2
import numpy as np

# Load the images
banner = cv2.imread('banner.png.jpeg')
tie = cv2.imread('tie.png.jpeg')

if banner is None or tie is None:
    print("Error: Could not load images.")
    exit(1)

# Step 1: Crop the banner to remove the bottom address part.
gray = cv2.cvtColor(banner, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# Find the largest contour which should be the black border of the main logo
largest_contour = max(contours, key=cv2.contourArea)
x, y, w, h = cv2.boundingRect(largest_contour)

# Check if the bounding box looks right (should be a wide rectangle)
if w > h * 2:
    banner_cropped = banner[y:y+h, x:x+w]
else:
    print("Fallback crop")
    # Fallback if bounding box isn't right: Just take the top 70%
    h_b, w_b = banner.shape[:2]
    banner_cropped = banner[0:int(h_b*0.75), 0:w_b]

# Step 2: Find the blue tie and replace it
hsv = cv2.cvtColor(banner_cropped, cv2.COLOR_BGR2HSV)
# The blue in the image is a medium-dark blue.
lower_blue = np.array([100, 50, 50])
upper_blue = np.array([140, 255, 255])
mask = cv2.inRange(hsv, lower_blue, upper_blue)

# The white box is on the left side. Let's mask out the right side (blue box)
h_c, w_c = banner_cropped.shape[:2]
mask[:, int(w_c*0.4):] = 0

blue_contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

if not blue_contours:
    print("Could not find blue objects in the white area.")
    # Just save cropped banner
    cv2.imwrite('final_logo.png', banner_cropped)
    exit(0)

bounding_boxes = [cv2.boundingRect(c) for c in blue_contours if cv2.contourArea(c) > 50]
bounding_boxes = sorted(bounding_boxes, key=lambda b: b[0])

# The right-most bounding box in the white area is the tie.
# Sometimes 'V' consists of multiple parts if not continuous, but tie is definitely the rightmost.
tie_box = bounding_boxes[-1]
tx, ty, tw, th = tie_box

# Resize the tie image
tie_h, tie_w = tie.shape[:2]
# We'll make the new tie slightly taller than the old tie box to look proportionate
scale = (th * 1.1) / tie_h 
new_tie_w = int(tie_w * scale)
new_tie_h = int(tie_h * scale)
tie_resized = cv2.resize(tie, (new_tie_w, new_tie_h))

# Erase the original blue tie
cv2.rectangle(banner_cropped, (tx-5, ty-5), (tx+tw+5, ty+th+5), (255, 255, 255), -1)

# Calculate paste coordinates
cx = tx + tw // 2
cy = ty + th // 2
start_x = cx - new_tie_w // 2
start_y = cy - new_tie_h // 2

# Ensure we don't go out of bounds
if start_x < 0: start_x = 0
if start_y < 0: start_y = 0
if start_y + new_tie_h > h_c: new_tie_h = h_c - start_y; tie_resized = tie_resized[:new_tie_h, :]
if start_x + new_tie_w > w_c: new_tie_w = w_c - start_x; tie_resized = tie_resized[:, :new_tie_w]

# Paste
banner_cropped[start_y:start_y+new_tie_h, start_x:start_x+new_tie_w] = tie_resized

cv2.imwrite('final_logo.png', banner_cropped)
print("Saved final_logo.png successfully.")
