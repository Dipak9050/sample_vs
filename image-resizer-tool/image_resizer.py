import os
from PIL import Image

# Input and Output folders
input_folder = "input_images"
output_folder = "output_images"

# Create output folder if not exists
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Resize size
new_size = (800, 600)

for filename in os.listdir(input_folder):
    try:
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            img_path = os.path.join(input_folder, filename)
            img = Image.open(img_path)

            # Resize image
            resized_img = img.resize(new_size)

            # Convert to PNG format
            new_filename = os.path.splitext(filename)[0] + ".png"
            save_path = os.path.join(output_folder, new_filename)

            resized_img.save(save_path)
            print(f"Processed: {filename}")

    except Exception as e:
        print(f"Error processing {filename}: {e}")

print("All images processed successfully!")