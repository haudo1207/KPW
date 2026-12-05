const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, ImageRun, PageBreak,
} = require("docx");
const fs = require("fs");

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
function img(path, width, height) {
  const data = fs.readFileSync(path);
  return new Paragraph({
    children: [new ImageRun({ data, transformation: { width, height }, type: "png" })],
    spacing: { after: 200 },
  });
}

const doc1 = { w: 600, h: Math.round(600 * 1567 / 1646) };
const doc2 = { w: 600, h: Math.round(600 * 1523 / 1136) };

const children = [
  new Paragraph({ text: "ĐỀ 14 — Lời giải Câu 2 & Câu 3 (BOW + Jaccard)", heading: HeadingLevel.TITLE }),
  new Paragraph({
    children: [new TextRun({ text: "Môn: Khai phá dữ liệu Web — làm tay, có đối chiếu bằng KiemTra_TinhTay.ipynb", italics: true })],
    alignment: AlignmentType.CENTER, spacing: { after: 300 },
  }),
  h1("Văn bản gốc (d1..d4)"),
  p("d1: Thời trang quyến rũ của Jennifer Lopez. Diva bốc lửa sẽ trình làng bộ sưu tập thu đông đầu tiên."),
  p("d2: Ngôn ngữ của thời trang. Ngày hội thời trang ở Huế."),
  p("d3: Ngày 26/3, Tuần lễ thời trang Trung Quốc đã khai mạc tại Bắc Kinh."),
  p("d4: Cho phép dự án hạ tầng thuê tư vấn nước ngoài. UBND TP HCM vừa cho phép 12 dự án cơ sở hạ tầng như làm đường, cầu..."),
  h1("Câu 2: Xác định vector đặc trưng bằng BOW"),
  caption("Bước 1: Từ vựng và vector BOW (đếm số lần xuất hiện mỗi từ trong mỗi văn bản)"),
  img("excel_buoc1_p1.png", doc1.w, doc1.h),
  new Paragraph({ children: [new PageBreak()] }),
  h1("Câu 3: Tính Jaccard similarity giữa d1, d2, d3"),
  caption("Bước 2: Jaccard = |giao| / |hợp| (dựa trên tập hợp từ, không lặp)"),
  img("excel_buoc2_p1.png", doc2.w, doc2.h),
  p("Kết luận: Jaccard(d1,d2) = 0.0714, Jaccard(d1,d3) = 0.0625, Jaccard(d2,d3) = 0.1111 — cả ba cặp đều chỉ chung đúng 1 từ (\"thời_trang\"), nên độ tương đồng thấp; d2 và d3 có Jaccard cao nhất vì tổng số từ vựng (tập hợp) của chúng nhỏ hơn."),
];

const docx = new Document({
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", next: "Normal",
        run: { font: FONT, size: 34, bold: true, color: "1F3864" },
        paragraph: { spacing: { after: 300 }, alignment: AlignmentType.CENTER } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal",
        run: { font: FONT, size: 28, bold: true, color: "1F3864" },
        paragraph: { spacing: { before: 300, after: 150 }, keepNext: true } },
    ],
  },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1000, bottom: 1000, left: 1200, right: 1200 } } },
    children,
  }],
});

Packer.toBuffer(docx).then((buf) => {
  fs.writeFileSync("LoiGiai_De14_Cau2_Cau3.docx", buf);
  console.log("done");
});
