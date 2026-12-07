
from pathlib import Path

from PIL import Image, ImageOps


def convert_to_jpg(source_path, output_folder):
    """
    Convert one image to JPG and save it in output_folder.
    """

    source_path = Path(source_path)
    output_folder = Path(output_folder)

    output_folder.mkdir(parents=True, exist_ok=True)

    output_path = output_folder / f"{source_path.stem}.jpg"

    # Avoid overwriting an existing file.
    counter = 1

    while output_path.exists():
        output_path = output_folder / f"{source_path.stem}_{counter}.jpg"
        counter += 1

    with Image.open(source_path) as image:
        # Correct the image orientation using EXIF information.
        image = ImageOps.exif_transpose(image)

        # JPG does not support transparency.
        if image.mode in ("RGBA", "LA") or "transparency" in image.info:
            image = image.convert("RGBA")

            background = Image.new(
                "RGB",
                image.size,
                (255, 255, 255)
            )

            background.paste(image, mask=image.getchannel("A"))
            image = background

        else:
            image = image.convert("RGB")

        image.save(
            output_path,
            format="JPEG",
            quality=95,
            optimize=True
        )

    return output_path
