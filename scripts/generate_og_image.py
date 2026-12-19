import os
from PIL import Image, ImageDraw, ImageFont


def generate_og():
    width, height = 1200, 630
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    fonts_dir = os.path.join(root_dir, 'public', 'fonts')

    sans_path = os.path.join(fonts_dir, 'schibsted-grotesk-var.woff2')
    mono_400_path = os.path.join(fonts_dir, 'ibm-plex-mono-400.woff2')
    mono_500_path = os.path.join(fonts_dir, 'ibm-plex-mono-500.woff2')

    # Refinement theme: Hallway (#EEF0EC), Wall (#E1E6DF), Ink (#17343A),
    # Muted Ink (#4D6368), Terminal (#0E2A30), Phosphor (#A8D8D6), Rule (#BFC8C1)
    img = Image.new('RGB', (width, height), color='#EEF0EC')
    draw = ImageDraw.Draw(img)

    # Top fluorescent hairline
    draw.line([(72, 92), (width - 72, 92)], fill='#17343A', width=2)

    font_mono_sm = ImageFont.truetype(mono_400_path, 16)
    font_mono_xs = ImageFont.truetype(mono_400_path, 14)
    font_mono_med = ImageFont.truetype(mono_500_path, 15)
    font_mono_cell = ImageFont.truetype(mono_400_path, 19)
    font_title = ImageFont.truetype(sans_path, 58)
    font_sub = ImageFont.truetype(sans_path, 24)
    font_body = ImageFont.truetype(sans_path, 22)
    font_brand = ImageFont.truetype(sans_path, 21)

    # Header bar
    draw.text((72, 50), "Dimas Bratakusumah", font=font_brand, fill="#17343A")
    loc_text = "Bandung, UTC+7"
    loc_w = draw.textlength(loc_text, font=font_mono_sm)
    draw.text((width - 72 - loc_w, 53), loc_text, font=font_mono_sm, fill="#4D6368")

    # Left hero copy
    draw.text((72, 162), "Dimas Bratakusumah", font=font_title, fill="#17343A")
    draw.text((72, 240), "Junior Data Engineer · Bandung, Indonesia", font=font_sub, fill="#4D6368")
    draw.text((72, 308), "SQL Server warehouses and Python ETL pipelines", font=font_body, fill="#17343A")
    draw.text((72, 342), "that quarantine defective rows with error codes.", font=font_body, fill="#17343A")

    # Right mini MDR terminal frame (wider so header labels have clean breathing room)
    px0, py0, px1, py1 = 724, 150, 1128, 434
    draw.rounded_rectangle([(px0 - 8, py0 - 8), (px1 + 8, py1 + 8)], radius=8, fill='#E1E6DF')
    draw.rounded_rectangle([(px0, py0), (px1, py1)], radius=5, fill='#0E2A30')

    left_head = "nusantara_retail / silver"
    right_head = "30,905 rows"
    draw.text((px0 + 22, py0 + 18), left_head, font=font_mono_xs, fill="#79A4A9")
    rh_w = draw.textlength(right_head, font=font_mono_xs)
    draw.text((px1 - 22 - rh_w, py0 + 18), right_head, font=font_mono_xs, fill="#79A4A9")

    sample_grid = [
        ['1', '2', '9', '1', '8', '3', '0', '?', '6'],
        ['9', '9', '-', '3', '3', '4', '2', '4', '9'],
        ['3', '3', '7', '8', '#', '2', '0', '2', '9'],
        ['0', '?', '4', '2', '8', '7', '0', '9', '7'],
    ]
    held_coords = {(0, 7), (1, 2), (2, 4), (3, 1)}
    col_step = 40
    grid_left = px0 + 26
    for r, row in enumerate(sample_grid):
        for c, ch in enumerate(row):
            cx = grid_left + c * col_step
            cy = py0 + 62 + r * 38
            if (r, c) in held_coords:
                draw.rounded_rectangle([(cx - 5, cy - 2), (cx + 21, cy + 25)], radius=2, fill='#A8D8D6')
                draw.text((cx + 2, cy), ch, font=font_mono_cell, fill="#0E2A30")
            else:
                draw.text((cx + 2, cy), ch, font=font_mono_cell, fill="#A8D8D6")

    draw.line([(px0 + 22, py1 - 52), (px1 - 22, py1 - 52)], fill='#25464D', width=1)
    draw.text((px0 + 22, py1 - 36), "806 held for review", font=font_mono_med, fill="#A8D8D6")
    clean_text = "97.4% clean"
    clean_w = draw.textlength(clean_text, font=font_mono_xs)
    draw.text((px1 - 22 - clean_w, py1 - 35), clean_text, font=font_mono_xs, fill="#79A4A9")

    # Bottom credentials strip
    draw.line([(72, 490), (width - 72, 490)], fill='#BFC8C1', width=1)
    creds = [
        ("Best Paper Award", "IEEE IC3INA 2026"),
        ("Scopus Q1 Paper", "Library Hi Tech"),
        ("Software Copyright", "HKI EC002025156074"),
        ("S.Kom, Cum Laude", "ITENAS · GPA 3.66"),
    ]
    col_w = (width - 144) // 4
    for idx, (head, sub) in enumerate(creds):
        cx = 72 + idx * col_w
        if idx > 0:
            draw.line([(cx - 18, 504), (cx - 18, 568)], fill='#BFC8C1', width=1)
        draw.text((cx, 510), head, font=font_mono_med, fill="#17343A")
        draw.text((cx, 539), sub, font=font_mono_xs, fill="#4D6368")

    output_path = os.path.join(root_dir, 'public', 'og-image.png')
    img.save(output_path, format='PNG', optimize=True)
    print(f"Generated {output_path} ({os.path.getsize(output_path)} bytes)")


if __name__ == '__main__':
    generate_og()
