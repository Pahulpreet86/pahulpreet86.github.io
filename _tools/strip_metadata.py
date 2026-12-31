"""Strip metadata (EXIF, XMP, IPTC, C2PA/content credentials, comments, software tags)
from images and PDFs under assets/ and research/, without re-encoding pixels.

Usage (from the repo root):
    python3 _tools/strip_metadata.py          # strip in place
    python3 _tools/strip_metadata.py --check  # report files that still carry metadata

JPEG, PNG and GIF are rewritten losslessly at the container level. ICO files are
rebuilt from their own frames with Pillow. PDFs need pikepdf (pip install pikepdf).
"""
import io, os, re, struct, sys, zlib

ROOTS = ["assets", "research", "favicon.ico"]
PNG_KEEP = {b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"gAMA", b"cHRM", b"sRGB", b"iCCP",
            b"sBIT", b"pHYs", b"bKGD", b"acTL", b"fcTL", b"fdAT"}
MARKERS = re.compile(rb"c2pa|jumbf|openai|chatgpt|dall-?e|gemini|midjourney|firefly|copilot|claude|"
                     rb"trainedAlgorithmicMedia|compositeSynthetic|<x:xmpmeta|Exif\x00\x00|Photoshop 3\.0", re.I)


def strip_jpeg(b):
    if b[:2] != b"\xff\xd8":
        return b
    out, i = bytearray(b[:2]), 2
    while i < len(b):
        if b[i] != 0xFF:
            return b  # unexpected layout; leave untouched
        marker = b[i + 1]
        if marker == 0xDA:  # start of scan: copy the rest verbatim
            out += b[i:]
            return bytes(out)
        if marker in (0x01,) or 0xD0 <= marker <= 0xD7:
            out += b[i:i + 2]
            i += 2
            continue
        length = struct.unpack(">H", b[i + 2:i + 4])[0]
        seg = b[i:i + 2 + length]
        payload = seg[4:]
        keep = (marker == 0xE0 or marker == 0xEE or (marker == 0xE2 and payload.startswith(b"ICC_PROFILE"))
                or not (0xE0 <= marker <= 0xEF or marker == 0xFE))
        if keep:
            out += seg
        i += 2 + length
    return bytes(out)


def strip_png(b):
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return b
    out, i = bytearray(b[:8]), 8
    while i < len(b):
        n = struct.unpack(">I", b[i:i + 4])[0]
        typ = b[i + 4:i + 8]
        chunk = b[i:i + 12 + n]
        if typ in PNG_KEEP:
            out += chunk
        i += 12 + n
        if typ == b"IEND":
            break
    return bytes(out)


def _sub_blocks(b, i):
    start = i
    while b[i]:
        i += b[i] + 1
    return b[start:i + 1], i + 1


def strip_gif(b):
    if b[:3] != b"GIF":
        return b
    flags = b[10]
    i = 13 + (3 * 2 ** ((flags & 7) + 1) if flags & 0x80 else 0)
    out = bytearray(b[:i])
    while i < len(b):
        t = b[i]
        if t == 0x3B:
            out += b"\x3b"
            break
        if t == 0x21:
            label = b[i + 1]
            blocks, j = _sub_blocks(b, i + 2)
            app_id = blocks[1:12] if label == 0xFF else b""
            if label not in (0xFE, 0x01) and not (label == 0xFF and app_id not in (b"NETSCAPE2.0", b"ANIMEXTS1.0")):
                out += b[i:j]
            i = j
        elif t == 0x2C:
            lflags = b[i + 9]
            j = i + 10 + (3 * 2 ** ((lflags & 7) + 1) if lflags & 0x80 else 0)
            _, k = _sub_blocks(b, j + 1)
            out += b[i:k]
            i = k
        else:
            return b
    return bytes(out)


def strip_ico(path):
    from PIL import Image
    im = Image.open(path)
    sizes = sorted({s for s in im.info.get("sizes", {im.size})})
    big = max(sizes)
    im.size = big
    im.load()
    buf = io.BytesIO()
    im.convert("RGBA").save(buf, "ICO", sizes=sizes)
    return buf.getvalue()


def strip_pdf(path):
    import pikepdf
    pdf = pikepdf.open(path)
    for key in ("/AF", "/Metadata", "/PieceInfo"):
        if key in pdf.Root:
            del pdf.Root[key]
    if "/Names" in pdf.Root and "/EmbeddedFiles" in pdf.Root.Names:
        del pdf.Root.Names["/EmbeddedFiles"]
        if not pdf.Root.Names.keys():
            del pdf.Root["/Names"]
    for obj in pdf.objects:
        if isinstance(obj, (pikepdf.Dictionary, pikepdf.Stream)):
            for key in ("/Metadata", "/PieceInfo", "/AF"):
                if key in obj:
                    del obj[key]
        if isinstance(obj, pikepdf.Stream) and obj.get("/Filter") == "/DCTDecode":
            raw = obj.read_raw_bytes()
            clean = strip_jpeg(raw)
            if clean != raw:
                obj.write(clean, filter=pikepdf.Name.DCTDecode)
    with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
        for k in list(meta.keys()):
            del meta[k]
    if "/Metadata" in pdf.Root:
        del pdf.Root["/Metadata"]
    pdf.docinfo = pdf.make_indirect(pikepdf.Dictionary())
    del pdf.trailer["/Info"]
    buf = io.BytesIO()
    pdf.save(buf, deterministic_id=True)
    return buf.getvalue()


HANDLERS = {".jpg": strip_jpeg, ".jpeg": strip_jpeg, ".png": strip_png, ".gif": strip_gif}


def files():
    for root in ROOTS:
        if os.path.isfile(root):
            yield root
            continue
        for d, _, names in os.walk(root):
            for n in names:
                if os.path.splitext(n)[1].lower() in (*HANDLERS, ".ico", ".pdf"):
                    yield os.path.join(d, n)


def main():
    check = "--check" in sys.argv
    dirty = []
    for path in sorted(files()):
        ext = os.path.splitext(path)[1].lower()
        b = open(path, "rb").read()
        if check:
            if MARKERS.search(b) or (ext == ".png" and strip_png(b) != b) or (ext in (".jpg", ".jpeg") and strip_jpeg(b) != b):
                dirty.append(path)
            continue
        if ext == ".ico":
            new = strip_ico(path)
        elif ext == ".pdf":
            new = strip_pdf(path)
        else:
            new = HANDLERS[ext](b)
        if new != b:
            open(path, "wb").write(new)
            print(f"stripped {path}: {len(b)} -> {len(new)} bytes")
    if check:
        print("\n".join(dirty) if dirty else "clean")
        sys.exit(1 if dirty else 0)


if __name__ == "__main__":
    main()
