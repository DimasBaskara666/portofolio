import os
from PIL import Image, ImageDraw, ImageFont


def generate_og():
    width, height = 1200, 630
    # Refinement theme: Hallway (#EEF0EC), Ink (#17343A), Faded Ink (#566C71),
    # Terminal (#0E2A30), Phosphor (#A8D8D6), Rule (#BFC8C1)
    img = Image.new('RGB', (width, height), color='#EEF0EC')
    draw = ImageDraw.Draw(img)

    # Top fluorescent hairline
    draw.line([(72, 96), (width - 72, 96)], fill='#17343A', width=2)

    font_mono_sm = ImageFont.truetype('C:/Windows/Fonts/consola.ttf', 18)
    font_mono_xs = ImageFont.truetype('C:/Windows/Fonts/consola.ttf', 16)
    font_title = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 62)
    font_sub = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 26)
    font_body = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 22)

    # Header bar
    draw.text((72, 54), "Dimas Bratakusumah", font=font_body, fill="#17343A")
    draw.text((width - 270, 56), "Bandung, UTC+7", font=font_mono_sm, fill="#566C71")

    # Left hero copy
    draw.text((72, 165), "Dimas Bratakusumah", font=font_title, fill="#17343A")
    draw.text((72, 245), "Junior data engineer in Bandung, Indonesia", font=font_sub, fill="#566C71")
    draw.text((72, 315), "SQL warehouses and Python pipelines that hold", font=font_body, fill="#17343A")
    draw.text((72, 348), "bad data back instead of dropping it.", font=font_body, fill="#17343A")

    # Right mini MDR terminal frame
    px0, py0, px1, py1 = 760, 155, 1128, 435
    draw.rounded_rectangle([(px0 - 8, py0 - 8), (px1 + 8, py1 + 8)], radius=8, fill='#E1E6DF')
    draw.rounded_rectangle([(px0, py0), (px1, py1)], radius=5, fill='#0E2A30')

    draw.text((px0 + 22, py0 + 18), "nusantara_retail / silver", font=font_mono_xs, fill="#6F9A9F")
    draw.text((px1 - 132, py0 + 18), "30,905 rows", font=font_mono_xs, fill="#6F9A9F")

    sample_grid = [
        ['1', '2', '9', '1', '8', '3', '0', '?', '6'],
        ['9', '9', '−', '3', '3', '4', '2', '4', '9'],
        ['3', '3', '7', '8', '#', '2', '0', '2', '9'],
        ['0', '?', '4', '2', '8', '7', '0', '9', '7'],
    ]
    held_coords = {(0, 7), (1, 2), (2, 4), (3, 1)}
    for r, row in enumerate(sample_grid):
        for c, ch in enumerate(row):
            cx = px0 + 28 + c * 36
            cy = py0 + 62 + r * 38
            if (r, c) in held_coords:
                draw.rounded_rectangle([(cx - 5, cy - 3), (cx + 19, cy + 23)], radius=2, fill='#A8D8D6')
                draw.text((cx + 2, cy - 1), ch, font=font_mono_sm, fill="#0E2A30")
            else:
                draw.text((cx + 2, cy - 1), ch, font=font_mono_sm, fill="#A8D8D6")

    draw.line([(px0 + 22, py1 - 52), (px1 - 22, py1 - 52)], fill='#25464D', width=1)
    draw.text((px0 + 22, py1 - 36), "806 held for review", font=font_mono_xs, fill="#A8D8D6")
    draw.text((px1 - 118, py1 - 36), "97.4% clean", font=font_mono_xs, fill="#6F9A9F")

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
            draw.line([(cx - 18, 504), (cx - 18, 570)], fill='#BFC8C1', width=1)
        draw.text((cx, 512), head, font=font_mono_xs, fill="#17343A")
        draw.text((cx, 540), sub, font=font_mono_xs, fill="#566C71")

    output_path = os.path.join(os.path.dirname(__file__), '..', 'public', 'og-image.png')
    img.save(output_path, format='PNG')
    print(f"Generated {output_path} ({os.path.getsize(output_path)} bytes)")


if __name__ == '__main__':
    generate_og()
