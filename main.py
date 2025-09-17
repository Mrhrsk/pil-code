import PIL as p 

from PIL import Image, ImageDraw

# Create white canvas
width, height = 600, 300
image = Image.new("RGB", (width, height), "white")
draw = ImageDraw.Draw(image)

# Coordinates for horizontal lines
line_y1 = 80
line_y2 = 220
draw.line([(50, line_y1), (550, line_y1)], fill="blue", width=3)
draw.line([(50, line_y2), (550, line_y2)], fill="blue", width=3)

# Blue rectangle
draw.rectangle([70, line_y1 + 20, 170, line_y2 - 20], fill="blue", outline="black")

# Red ellipse
draw.ellipse([215, line_y1 + 20, 365, line_y2 - 20], fill="red", outline="black")

# Yellow hexagon (static points)
hex_points = [
    (390, 150), (410, 190),
    (500, 190), (520, 150),
    (500, 110), (410, 110)
]
draw.polygon(hex_points, fill="yellow", outline="black")

# Save and show
image.save("shapes.png")
image.show()