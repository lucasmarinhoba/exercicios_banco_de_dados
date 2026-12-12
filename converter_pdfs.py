from pathlib import Path
import fitz
from PIL import Image, ImageChops


def recortar_margem(img: Image.Image, margem: int = 24) -> Image.Image:
    fundo = Image.new("RGB", img.size, (255, 255, 255))
    diff = ImageChops.difference(img, fundo)
    bbox = diff.getbbox()
    if not bbox:
        return img
    return img.crop((
        max(0, bbox[0] - margem),
        max(0, bbox[1] - margem),
        min(img.width, bbox[2] + margem),
        min(img.height, bbox[3] + margem),
    ))


for pdf_path in Path(".").rglob("*.pdf"):
    if ".git" in pdf_path.parts:
        continue
    with fitz.open(pdf_path) as doc:
        for i, page in enumerate(doc):
            pix = page.get_pixmap(dpi=300, alpha=False)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            img = recortar_margem(img)
            sufixo = "" if len(doc) == 1 else f"_pag{i + 1}"
            saida = pdf_path.with_name(f"{pdf_path.stem}{sufixo}.png")
            img.save(saida, "PNG")
            print(f"Gerado: {saida}")