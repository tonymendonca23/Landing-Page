from PIL import Image
import os

def process_image(filename, target_width=None, force_format='WEBP'):
    filepath = os.path.join('assets', filename)
    if not os.path.exists(filepath):
        print(f"Skipping {filename}, not found.")
        return

    name, ext = os.path.splitext(filename)
    new_filename = name + '.webp'
    new_filepath = os.path.join('assets', new_filename)

    with Image.open(filepath) as img:
        # Check if we need to resize
        w, h = img.size

        if target_width and w > target_width:
            # Calculate new height to maintain aspect ratio
            new_h = int(h * (target_width / w))
            img = img.resize((target_width, new_h), Image.Resampling.LANCZOS)
            print(f"Resized {filename} from {w}x{h} to {target_width}x{new_h}")
        else:
            print(f"Keeping dimensions for {filename}: {w}x{h}")

        img.save(new_filepath, 'WEBP', quality=80)

        original_size = os.path.getsize(filepath)
        new_size = os.path.getsize(new_filepath)
        print(f"Converted {filename} ({original_size/1024:.2f} KB) -> {new_filename} ({new_size/1024:.2f} KB)")

        # Return new dimensions for HTML update
        return img.size

# Process Hero Image
print("--- Processing Hero ---")
hero_dims = process_image('home_img.png')
# process_image returns (w, h) of the NEW image

# Process Recipes
print("\n--- Processing Recipes ---")
recipe_dims = {}
recipes = [
    'Cassava-eggball.webp',
    'Fried-Rice.jpg',
    'Guyanese-Cook-up-500x500.webp',
    'roti_curry.jpg'
]

for r in recipes:
    dims = process_image(r, target_width=300)
    recipe_dims[r] = dims

print("\n--- Final Dimensions ---")
print(f"home_img.webp: {hero_dims}")
for r, dims in recipe_dims.items():
    name = os.path.splitext(r)[0] + '.webp'
    print(f"{name}: {dims}")
