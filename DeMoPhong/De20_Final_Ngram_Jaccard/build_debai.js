const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, BorderStyle,
} = require("docx");

const FONT = "Calibri";

function p(text, opts = {}) {
  return new Paragraph({
    children: [new TextRun({ text, bold: !!opts.bold, italics: !!opts.italics })],
    spacing: { after: 160 },
  });
}
function bullet(text) {
  return new Paragraph({ text, bullet: { level: 0 }, spacing: { after: 80 } });
}
function numbered(text) {
  return new Paragraph({
    children: [new TextRun({ text, bold: true, size: 24 })],
    spacing: { before: 200, after: 100 },
    shading: { type: "clear", fill: "E8EEF7" },
  });
}
function sub(letter, text) {
  return new Paragraph({
    children: [new TextRun({ text: `${letter}. `, bold: true }), new TextRun({ text })],
    spacing: { after: 100 },
    indent: { left: 360 },
  });
}
function hr() {
  return new Paragraph({
    border: { bottom: { color: "999999", space: 1, style: BorderStyle.SINGLE, size: 6 } },
    spacing: { after: 240 },
  });
}
function h1(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_1 });
}

const chung = [
  h1("Yêu cầu chung"),
  bullet("Thi lập trình trên máy, không có Internet. Toàn bộ dữ liệu đã cho sẵn offline trong thư mục Data đi kèm."),
  bullet("Sinh viên tạo thư mục <STT>_Final, copy toàn bộ thư mục Data vào bên trong."),
  bullet("Câu 1, Câu 4: viết và chạy trên Jupyter Notebook, đặt tên lần lượt <STT>_Cau1.ipynb và <STT>_Cau4.ipynb. Giữ nguyên output đã chạy (không bắt buộc Restart & Run All, nhưng notebook nộp phải thể hiện kết quả đã chạy)."),
  bullet("Câu 2, Câu 3 (làm thủ công): trình bày từng bước vào 1 file Word duy nhất <STT>.docx."),
  bullet("BẮT BUỘC dùng đường dẫn tương đối trong code (vd \"Data/...\") để giảng viên có thể chạy lại bài làm trên máy khác — đây là lỗi hay gặp và bị trừ điểm nặng nếu dùng đường dẫn tuyệt đối (vd \"D:/...\")."),
  bullet("Khi hết giờ, đóng phần mềm, nén thư mục <STT>_Final thành file <STT>.zip và nộp lên hệ thống."),
  hr(),
];

const body = [
  h1("ĐỀ 20 — Bình luận quán ăn (N-gram + Jaccard, Elbow Method)"),
  p("Dữ liệu: Data/Cau1/Cau1_RawData (50 bình luận quán ăn thật), Data/Cau4/Cau4_CleanData.txt (20 câu ngắn thật đã tiền xử lý sẵn), Data/vietnamese-stopwords.txt, Data/emoji_map.csv.", { italics: true }),

  numbered("Câu 1 (2.5đ). Tên file bài làm: <STT>_Cau1.ipynb"),
  sub("a", "Đọc toàn bộ file trong Data/Cau1/Cau1_RawData. Tiền xử lý từng văn bản: chuyển chữ thường, xóa URL, chuyển emoji/emoticon sang text (dùng Data/emoji_map.csv), xóa chữ số, xóa dấu câu, tách từ bằng thư viện Pyvi, xóa stop word (dùng Data/vietnamese-stopwords.txt). Lưu mỗi văn bản đã làm sạch thành file Clean(i).txt trong Data/Cau1/Cau1_CleanData."),
  sub("b", "Thống kê tần suất xuất hiện của 15 từ phổ biến nhất trên toàn bộ corpus, lưu bảng vào buoc1_tan_suat.csv."),
  sub("c", "Trực quan hóa: vẽ biểu đồ cột thể hiện tần suất 15 từ trên (bieu_do_tan_suat.png) và vẽ WordCloud cho toàn bộ corpus (wordcloud.png)."),

  numbered("Câu 2 (2.5đ, làm thủ công — trình bày vào <STT>.docx)"),
  p("Cho 4 văn bản ngắn d1, d2, d3, d4 (trích thật từ dữ liệu đánh giá quán ăn, đã liệt kê sẵn nội dung trong bài làm mẫu đi kèm, sinh viên tự chọn 4 câu khác tương tự từ Cau1_RawData). Hãy xác định vector đặc trưng cho mỗi văn bản bằng phương pháp N-gram (bigram, n=2): liệt kê toàn bộ các cụm 2 từ liên tiếp (bigram) xuất hiện trong 4 văn bản, lập bảng tần suất bigram theo từng văn bản. Trình bày từng bước rõ ràng."),

  numbered("Câu 3 (2.5đ, làm thủ công, phụ thuộc Câu 2 — trình bày vào <STT>.docx)"),
  p("Từ vector bigram đã xác định ở Câu 2, tính độ tương đồng Jaccard similarity giữa 3 cặp văn bản (d1,d2), (d1,d3), (d2,d3). Công thức: Jaccard(A,B) = |A ∩ B| / |A ∪ B|, trong đó A, B là tập hợp các bigram CÓ xuất hiện (tần suất > 0) trong mỗi văn bản. Trình bày đầy đủ: liệt kê tập giao, tập hợp, và kết quả cuối cùng cho từng cặp."),

  numbered("Câu 4 (2.5đ). Tên file bài làm: <STT>_Cau4.ipynb"),
  sub("a", "Đọc dữ liệu từ Data/Cau4/Cau4_CleanData.txt (mỗi dòng là 1 câu đã tiền xử lý sẵn). Xây dựng vector đặc trưng bằng TF-IDF."),
  sub("b", "Dùng Elbow Method để chọn số cụm K phù hợp: chạy KMeans với K=2..8, tính inertia (WCSS) cho mỗi K, vẽ biểu đồ đường thể hiện inertia theo K, xác định điểm khuỷu tay (elbow point) và giải thích rõ cách chọn K (có thể dùng phương pháp khoảng cách vuông góc tới đường nối điểm đầu-cuối, hoặc nhận xét trực quan trên biểu đồ)."),
  sub("c", "Chạy KMeans với K đã chọn. In ra: số cụm, số câu mỗi cụm, top-5 từ gần tâm mỗi cụm. Trực quan hóa kết quả phân cụm trên không gian 2 chiều (gợi ý: TruncatedSVD + MDS)."),
];

const doc = new Document({
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      {
        id: "Title", name: "Title", basedOn: "Normal", next: "Normal",
        run: { font: FONT, size: 34, bold: true, color: "1F3864" },
        paragraph: { spacing: { after: 300 }, alignment: AlignmentType.CENTER },
      },
      {
        id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal",
        run: { font: FONT, size: 30, bold: true, color: "1F3864" },
        paragraph: { spacing: { before: 360, after: 180 }, keepNext: true,
          border: { bottom: { color: "1F3864", space: 4, style: BorderStyle.SINGLE, size: 6 } } },
      },
    ],
  },
  sections: [
    {
      properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1000, bottom: 1000, left: 1200, right: 1200 } } },
      children: [
        new Paragraph({ text: "ĐỀ 20 — BÌNH LUẬN QUÁN ĂN", heading: HeadingLevel.TITLE }),
        new Paragraph({
          children: [new TextRun({ text: "Môn: Khai phá dữ liệu Web — Đề thi cuối kỳ (mô phỏng) — kèm lời giải chạy được thật trong LoiGiai_De20_Cau1.ipynb / LoiGiai_De20_Cau4.ipynb / LoiGiai_De20_Cau2_Cau3.docx cùng thư mục", italics: true }),
          alignment: AlignmentType.CENTER, spacing: { after: 300 },
        }),
        ...chung,
        ...body,
      ],
    },
  ],
});

Packer.toBuffer(doc).then((buf) => {
  require("fs").writeFileSync("DeBai_De20.docx", buf);
  console.log("done");
});
