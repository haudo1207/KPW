"""
Reusable helper: export an Excel range to a tightly-cropped PNG screenshot,
replicating how last year's reference solution pasted Excel calculations into Word.

Usage:
    python export_range_png.py <xlsx_path> <sheet_name> <range_e.g. A1:E7> <out_png_path> [dpi]

Pipeline: Excel COM Range.ExportAsFixedFormat -> PDF -> pymupdf render -> PIL autocrop whitespace.
Requires: pywin32 (via PowerShell, not Python COM) is NOT used here -- this script shells out to
a small PowerShell snippet for the COM part, then finishes the PDF->PNG->crop part in Python.
"""
import sys
import subprocess
import os

def export_range_to_pdf(xlsx_path, sheet_name, cell_range, pdf_path):
    xlsx_path = os.path.abspath(xlsx_path)
    pdf_path = os.path.abspath(pdf_path)
    ps = f'''
$ErrorActionPreference = "Stop"
$excel = New-Object -ComObject Excel.Application
$excel.Visible = $false
$excel.DisplayAlerts = $false
try {{
    $wb = $excel.Workbooks.Open("{xlsx_path}")
    $ws = $wb.Sheets.Item("{sheet_name}")
    $ws.PageSetup.Zoom = $false
    $ws.PageSetup.FitToPagesWide = 1
    $ws.PageSetup.FitToPagesTall = $false
    $ws.PageSetup.Orientation = 2  # xlLandscape, gives more usable width per page
    $ws.PageSetup.LeftMargin = 10
    $ws.PageSetup.RightMargin = 10
    $ws.PageSetup.TopMargin = 10
    $ws.PageSetup.BottomMargin = 10
    $range = $ws.Range("{cell_range}")
    $range.ExportAsFixedFormat(0, "{pdf_path}")
    $wb.Close($false)
}} finally {{
    $excel.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($excel) | Out-Null
}}
'''
    subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], check=True)

def _crop_whitespace(img, pad=24):
    from PIL import ImageOps
    gray = ImageOps.grayscale(img)
    bbox = gray.point(lambda p: 255 if p < 250 else 0).getbbox()
    if bbox:
        l, t, r, b = bbox
        l = max(l - pad, 0)
        t = max(t - pad, 0)
        r = min(r + pad, img.width)
        b = min(b + pad, img.height)
        img = img.crop((l, t, r, b))
    return img

def pdf_to_cropped_pages(pdf_path, dpi=200, pad=24):
    """Return list of cropped PIL images, one per non-blank PDF page."""
    import fitz
    from PIL import Image

    doc = fitz.open(pdf_path)
    cropped_pages = []
    for page in doc:
        pix = page.get_pixmap(dpi=dpi)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        img = _crop_whitespace(img, pad=pad)
        if img.width > 2 and img.height > 2:  # skip genuinely blank pages
            cropped_pages.append(img)
    if not cropped_pages:
        raise RuntimeError(f"No non-blank pages found in {pdf_path}")
    return cropped_pages

def pdf_to_cropped_png(pdf_path, png_path, dpi=200, pad=24):
    # IMPORTANT: a tall/wide range often spans >1 PDF page when exported via
    # Excel COM (page breaks based on default page size) -- reading only
    # page[0] silently truncates the table. Stitch every page's cropped
    # content together (vertically) so nothing is lost. NOTE: for embedding
    # in a Word doc, prefer pdf_to_cropped_pages() + save each page as its
    # own image instead -- a very tall stitched image gets clipped by Word's
    # page height. Use this stitched single-file version only for quick
    # visual review, not for the docx deliverable.
    cropped_pages = pdf_to_cropped_pages(pdf_path, dpi=dpi, pad=pad)
    from PIL import Image
    if len(cropped_pages) == 1:
        final = cropped_pages[0]
    else:
        width = max(p.width for p in cropped_pages)
        total_h = sum(p.height for p in cropped_pages)
        final = Image.new("RGB", (width, total_h), "white")
        y = 0
        for p in cropped_pages:
            final.paste(p, (0, y))
            y += p.height
    final.save(png_path)
    return final.size, len(cropped_pages)

if __name__ == "__main__":
    xlsx_path, sheet_name, cell_range, out_png = sys.argv[1:5]
    dpi = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    tmp_pdf = out_png + ".tmp.pdf"
    export_range_to_pdf(xlsx_path, sheet_name, cell_range, tmp_pdf)
    size, npages = pdf_to_cropped_png(tmp_pdf, out_png, dpi=dpi)
    os.remove(tmp_pdf)
    print(f"OK: {out_png} {size} (stitched from {npages} page(s))")
