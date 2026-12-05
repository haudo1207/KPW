import re
import pandas as pd

def parse_file(path, hotel_label, noidung_label, diem_label):
    text = open(path, encoding="utf-8-sig").read()
    # tach theo tung khach san
    blocks = re.split(r"={10,}\n", text)
    rows = []
    current_hotel = None
    for b in blocks:
        m_hotel = re.search(rf"{hotel_label} \d+: (.+)", b)
        if m_hotel:
            current_hotel = m_hotel.group(1).strip()
        for m in re.finditer(
            rf"{noidung_label}:\s*(.+?)\n{diem_label}:\s*([\d,\.]+)", b, re.DOTALL):
            noi_dung = re.sub(r"\s+", " ", m.group(1)).strip()
            diem = float(m.group(2).replace(",", "."))
            rows.append({"san_pham": current_hotel, "noi_dung_danh_gia": noi_dung, "diem_tong_the": diem})
    return rows

rows1 = parse_file("agoda_reviews.txt", "KHACH SAN", "Noi dung", "Diem tong the")
rows2 = parse_file("agoda_hue_reviews.txt", "KHÁCH SẠN", "Nội dung", "Điểm tổng thể")
print("agoda_reviews.txt ->", len(rows1), "rows")
print("agoda_hue_reviews.txt ->", len(rows2), "rows")

df = pd.DataFrame(rows1 + rows2)
print(df.shape)
print(df.head(3))
print(df["san_pham"].nunique(), "khach san")
print(df["diem_tong_the"].describe())
df.to_csv("reviews_combined_check.csv", index=False, encoding="utf-8-sig")
