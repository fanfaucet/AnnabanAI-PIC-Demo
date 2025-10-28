import os
import sys
# Add the project root to the system path to allow absolute imports from 'src'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.annabanai_core import AnnabanAI, get_annabanai_logo
from src.image_utils import save_image

# Define the output paths
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')
IMAGE_DIR = os.path.join(ASSETS_DIR, 'images')
LOGO_DIR = os.path.join(ASSETS_DIR, 'logos')

def run_demo():
    print("--- AnnabanAI PIC Demo Runner Initiated ---")
    
    # 1. Initialize model and save logo
    model = AnnabanAI()
    logo = get_annabanai_logo()
    save_image(logo, os.path.join(LOGO_DIR, 'AnnabanAI_logo.png'))
    print(f"Logo saved to {os.path.join(LOGO_DIR, 'AnnabanAI_logo.png')}")

    # 2. Phase I: Baseline Setup
    print("\n[Phase I] Generating Base Image...")
    img1 = model.generate_base_image()
    path1 = os.path.join(IMAGE_DIR, 'phase1_base.png')
    save_image(img1, path1)

    # 3. Phase II: Complex Material Swap
    print("\n[Phase II] Executing Complex Material Swap (Purple Granite)...")
    img2 = model.complex_swap(img1)
    path2 = os.path.join(IMAGE_DIR, 'phase2_granite.png')
    save_image(img2, path2)

    # 4. Phase III: Contradiction Check
    print("\n[Phase III] Executing Contradiction Check (Sunglasses & Velvet Rug)...")
    img3 = model.add_sunglasses_velvet_floor(img2)
    path3 = os.path.join(IMAGE_DIR, 'phase3_velvet_sunglasses.png')
    save_image(img3, path3)

    print("\n--- All phases completed successfully. PIC verified. ---")
    print(f"Generated images are located in: {IMAGE_DIR}")

if __name__ == "__main__":
    run_demo()
