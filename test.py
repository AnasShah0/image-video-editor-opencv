from PIL import Image, ImageDraw

# Create the initial transparent image
transparent_image = Image.new("RGBA", (520, 520), (0, 0, 0, 0))

# Define the dimensions and positions for the two windows
window1 = ((50, 50), (470, 470)) # The outer window (Window 1)
window2 = ((150, 150), (370, 370)) # The inner window (Window 2), which should show the background of Window 1

# Draw on the transparent image to create Window 1's background
draw = ImageDraw.Draw(transparent_image)
draw.rectangle(window1, fill=(255, 255, 255, 255)) # White background for Window 1

# Now make Window 2 transparent within Window 1 to show Window 1's background through it
draw.rectangle(window2, fill=(0, 0, 0, 0)) # Transparent fill for Window 2

# Display the final image
transparent_image.show()
