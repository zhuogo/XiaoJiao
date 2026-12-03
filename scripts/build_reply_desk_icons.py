"""Derive desktop icon formats from the approved Reply Desk PNG."""
from io import BytesIO
from pathlib import Path
from struct import pack
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from PIL import Image

OUTPUT = Path(__file__).resolve().parents[1] / 'frontend/public/vi/reply-desk'
PNG = 'reply-desk.png'
ICO = 'reply-desk.ico'
ICNS = 'reply-desk.icns'
WINDOWS_SIZES = (16, 24, 32, 48, 64, 128, 256)
MACOS_ENTRIES = {
    b'icp4': 16, b'icp5': 32, b'ic07': 128, b'ic08': 256, b'ic09': 512,
    b'ic11': 32, b'ic12': 64, b'ic13': 256, b'ic14': 512, b'ic10': 1024,
}


def main():
    with Image.open(OUTPUT / PNG) as source:
        icon = source.convert('RGBA')
    sizes = set(WINDOWS_SIZES) | set(MACOS_ENTRIES.values()) | {192}
    images = {size: icon.resize((size, size), Image.Resampling.LANCZOS) for size in sizes}
    for size in (192, 512):
        images[size].save(OUTPUT / f'icon-{size}.png', optimize=True)
    images[256].save(OUTPUT / ICO, sizes=[(size, size) for size in WINDOWS_SIZES],
                     append_images=[images[size] for size in WINDOWS_SIZES if size != 256])

    pngs = {1024: (OUTPUT / PNG).read_bytes()}
    for size in set(MACOS_ENTRIES.values()) - pngs.keys():
        buffer = BytesIO()
        images[size].save(buffer, format='PNG', optimize=True)
        pngs[size] = buffer.getvalue()
    entries = b''.join(kind + pack('>I', len(pngs[size]) + 8) + pngs[size]
                       for kind, size in MACOS_ENTRIES.items())
    (OUTPUT / ICNS).write_bytes(b'icns' + pack('>I', len(entries) + 8) + entries)

    with ZipFile(OUTPUT / 'reply-desk-icons.zip', 'w') as archive:
        for name in (PNG, ICO, ICNS):
            archive.writestr(ZipInfo(name), (OUTPUT / name).read_bytes(), compress_type=ZIP_DEFLATED)


if __name__ == '__main__':
    main()
