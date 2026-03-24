#!/usr/bin/env python3
"""
Certificate Generator - Adds names and roles to certificate templates
"""

import csv
import os
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"
OUTPUT_DIR = PROJECT_ROOT / "output"
FONTS_DIR = ASSETS_DIR / "creato_display"

# Create output directory if it doesn't exist
OUTPUT_DIR.mkdir(exist_ok=True)

# Font files
FONT_BOLD = FONTS_DIR / "CreatoDisplay-Black.otf"
FONT_REGULAR = FONTS_DIR / "CreatoDisplay-Regular.otf"
FONT_ITALIC = FONTS_DIR / "CreatoDisplay-RegularItalic.otf"

# Font size in points (convert to pixels: 39.69pt ≈ 53px at 72dpi)
FONT_ITALIC_SIZE_PT = 70
FONT_SIZE_PT = 160
DPI = 300
FONT_SIZE_PX = int(FONT_SIZE_PT * DPI / 300)
FONT_ITALIC_PX = int(FONT_ITALIC_SIZE_PT * DPI / 300)

# Certificate template
TEMPLATE_PATH = ASSETS_DIR / "temp.png"

# Text positioning (slightly below and left)
# Starting from slightly below center-left area
TEXT_X = 210  # Left position
TEXT_Y = 1420  # Below center

ITALIC_TEXT_X = 210
ITALIC_TEXT_Y = 1600


# Text color
TEXT_COLOR = (255, 255, 255, 255)  # RGBA for White

def load_fonts():
    """Load the required fonts"""
    try:
        font_bold = ImageFont.truetype(str(FONT_BOLD), FONT_SIZE_PX)
        font_regular = ImageFont.truetype(str(FONT_REGULAR), FONT_SIZE_PX)
        font_italics =ImageFont.truetype(str(FONT_ITALIC), FONT_ITALIC_PX)
        return font_bold, font_regular, font_italics
    except Exception as e:
        print(f"Error loading fonts: {e}")
        # Fallback to default font
        return ImageFont.load_default(), ImageFont.load_default()

def read_certificate_data(csv_path):
    """Read names and roles from CSV file"""
    data = []
    try:
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append({
                    'first_name': row['First Name'].strip(),
                    'last_name': row['Last Name'].strip(),
                    'initials': row['Initials'].strip() if row['Initials'] else '',
                    'role': row['Role'].strip() if row['Role'] else ''
                })
    except Exception as e:
        print(f"Error reading CSV: {e}")
    return data

def format_name(first_name, last_name, initials):
    """Format the name as required: Lastname (bold) + Firstname Initials (regular)"""
    return {
        'lastname': last_name.upper(),
        'fullname': f"{first_name} {initials}".strip()
    }

def add_text_to_certificate(template_path, output_path, lastname, fullname, font_bold, font_regular, font_italics,role):
    """Add text to certificate image"""
    try:
        # Open the template image
        img = Image.open(template_path).convert('RGB')
        draw = ImageDraw.Draw(img)



        # Convert TEXT_COLOR from RGBA to RGB
        text_color_rgb = TEXT_COLOR[:3]



        # Draw last name in bold
        draw.text((TEXT_X, TEXT_Y), lastname, font=font_bold, fill=text_color_rgb)
        
        # Draw first name and initials in regular (below the last name)
        line_height = int(FONT_SIZE_PX * 1.0)  # 20% spacing between lines
        draw.text((TEXT_X, TEXT_Y + line_height), fullname, font=font_regular, fill=text_color_rgb)

        # Role
        if role:
            # Draw role in italics (below the name)
            draw.text((ITALIC_TEXT_X, ITALIC_TEXT_Y + line_height), role, font=font_italics, fill=text_color_rgb)



    # Save the image as JPEG or PNG
        img.save(output_path, 'PNG')
        return True
    except Exception as e:
        print(f"Error processing certificate: {e}")
        return False

def generate_certificates(csv_path):
    """Generate certificates for all entries in CSV"""
    print("Loading fonts...")
    font_bold, font_regular, font_italics = load_fonts()
    
    print("Reading certificate data...")
    certificate_data = read_certificate_data(csv_path)
    
    if not certificate_data:
        print("No data found in CSV file")
        return
    
    print(f"Found {len(certificate_data)} entries")
    
    success_count = 0
    for idx, data in enumerate(certificate_data, 1):
        print(f"\nProcessing {idx}/{len(certificate_data)}: {data['first_name']} {data['last_name']}")
        
        # Format the name
        name_parts = format_name(data['first_name'], data['last_name'], data['initials'])

        role =   data['role']
        
        # Generate output filename
        output_filename = f"{data['last_name']}_{data['first_name']}_certificate.png"
        output_path = OUTPUT_DIR / output_filename
        
        # Generate certificate
        if add_text_to_certificate(
            TEMPLATE_PATH,
            output_path,
            name_parts['lastname'],
            name_parts['fullname'],
            font_bold,
            font_regular,
            font_italics,
            role
        ):
            print(f"✓ Certificate saved: {output_path}")
            success_count += 1
        else:
            print(f"✗ Failed to generate certificate")
    
    print(f"\n{'='*50}")
    print(f"Certificates generated: {success_count}/{len(certificate_data)}")
    print(f"Output directory: {OUTPUT_DIR}")

if __name__ == "__main__":
    csv_file = ASSETS_DIR / "db.csv"
    print(f"Certificate Generator")
    print(f"{'='*50}")
    print(f"Template: {TEMPLATE_PATH}")
    print(f"CSV Data: {csv_file}")
    print(f"Fonts Directory: {FONTS_DIR}")
    print(f"Font Size: {FONT_SIZE_PT}pt ({FONT_SIZE_PX}px)")
    print(f"Text Position: ({TEXT_X}, {TEXT_Y})")
    print(f"{'='*50}\n")
    
    generate_certificates(csv_file)

