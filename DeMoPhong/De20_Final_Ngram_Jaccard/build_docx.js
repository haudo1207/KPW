const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType,
  ImageRun, BorderStyle, PageBreak,
} = require("docx");

const FONT = "Calibri";

function h1(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_1 });
}
function p(text, opts = {}) {
  return new Paragraph({
    children: [new TextRun({ text, bold: !!opts.bold, italics: !!opts.italics })],
    spacing: { after: 160 },
  });
}
function caption(text) {
  return new Paragraph({
    children: [new TextRun({ text, bold: true, size: 24 })],
    spacing: { before: 200, after: 100 },
    shading: { type: "clear", fill: "E8EEF7" },
  });
}
function imageParagraph(path, maxWidth = 560) {
  const dims = require("image-size") ? null : null; // not used; width fixed below
  const buffer = fs.readFileSync(path);
  return new Paragraph({
    children: [new ImageRun({ data: buffer, type: "png", transformation: { width: maxWidth, height: Math.round(maxWidth * 0.5) } })],
    spacing: { after: 200 },
  });
}

// crude PNG dimension reader to keep aspect ratio
function pngSize(path) {
  const buf = fs.readFileSync(path);
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  return { width, height };
}
function imagePara(path, maxWidthPx = 600) {
  const { width, height } = pngSize(path);
  const scale = Math.min(1, maxWidthPx / width);
  const w = Math.round(width * scale);
  const hgt = Math.round(height * scale);
  const buffer = fs.readFileSync(path);
  return new Paragraph({
    children: [new ImageRun({ data: buffer, type: "png", transformation: { width: w, height: hgt } })],
    spacing: { after: 200 },
    alignment: AlignmentType.CENTER,
  });
}

const docs = {
  d1: "kêu cơm trộn chả cá lạp_xưởng",
  d2: "gọi cơm trộn maika trà_chanh",
  d3: "vô_cùng thất_vọng bức_xúc phong_cách phục_vụ",
  d4: "làm_phiền quán coi nhân_viên đi",
};

const body = [
  h1("ĐỀ 20 — Câu 2 & Câu 3: N-gram (bigram) + Jaccard similarity (làm tay)"),
  p("Văn bản d1..d4 (trích thật từ corpus đánh giá quán ăn, đã tiền xử lý: lowercase, xóa URL/số/dấu câu, tách từ bằng Pyvi, xóa stopword):", { italics: true }),
  ...Object.entries(docs).map(([k, v]) => p(`${k}: ${v}`, { bold: false })),
  caption("Bước 1: Xác định vector đặc trưng bằng N-gram (bigram, n=2)"),
  p("Liệt kê toàn bộ bigram (cụm 2 từ liên tiếp) xuất hiện trong d1..d4 và đếm tần suất từng văn bản (thực hiện trong Excel, ảnh chụp bên dưới):"),
  imagePara("excel_buoc1.png"),
  new Paragraph({ children: [new PageBreak()] }),
  caption("Bước 2: Tính Jaccard similarity giữa d1, d2, d3"),
  p("Công thức: Jaccard(A,B) = |A ∩ B| / |A ∪ B|, dựa trên tập hợp các bigram CÓ xuất hiện (giá trị > 0) ở mỗi văn bản (không dùng vector TF-IDF). Thực hiện trong Excel bằng công thức SUMPRODUCT, ảnh chụp bên dưới:"),
  imagePara("excel_buoc2.png"),
  p("Nhận xét: d1 và d2 cùng chia sẻ bigram \"cơm trộn\" (cả hai đều nói về món cơm trộn) nên Jaccard(d1,d2) = 1/8 = 0.1250, cao hơn hẳn so với d1-d3 và d2-d3 (đều bằng 0 vì d3 là một đánh giá tiêu cực về phong cách phục vụ, không chia sẻ bigram nào với 2 văn bản nói về món ăn)."),
];

const doc = new Document({
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal",
        run: { font: FONT, size: 28, bold: true, color: "1F3864" },
        paragraph: { spacing: { before: 200, after: 160 }, keepNext: true,
          border: { bottom: { color: "1F3864", space: 4, style: BorderStyle.SINGLE, size: 6 } } } },
    ],
  },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1000, bottom: 1000, left: 1200, right: 1200 } } },
    children: body,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync("LoiGiai_De20_Cau2_Cau3.docx", buf);
  console.log("done");
});
