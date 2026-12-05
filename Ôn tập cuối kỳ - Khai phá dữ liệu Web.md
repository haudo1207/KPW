# Ôn tập cuối kỳ - Khai phá dữ liệu Web

Dec 4, 2026 · @Vũ Võ

Tài liệu tổng hợp Chương 1–7, dùng để ôn thi cuối kỳ (thi thực hành lập trình trên máy, 60% điểm). Giữa kỳ đã kiểm tra Chương 1–3 nên phần đó ôn nhanh; trọng tâm ôn sâu là Chương 4–7.

## 0. Lịch ôn tập trước giờ thi (còn khoảng 42 tiếng)

Thi cuối kỳ **15h00 ngày 6/12** (100% thực hành lập trình, không có internet — đúng như đề giữa kỳ bạn đã làm). Lịch dưới đây ưu tiên **luyện code thật** hơn học thuộc lý thuyết, vì đề thi chấm theo file kết quả chạy được.

**Tối 4/12 (20h45–23h00) — Hệ thống lại lý thuyết Chương 4–7**

- [ ] Đọc nhanh Phần I (Lý thuyết) bên dưới 1 lượt, chỉ cần hiểu ý tưởng mỗi chương, chưa cần nhớ chi tiết công thức.
- [ ] Ghi riêng ra giấy 3 công thức hay hỏi nhất: TF-IDF, Cosine similarity, Precision/Recall/F1.

**Sáng 5/12 (7h30–11h30) — Luyện Chương 4 + ôn lại format đề thi (Chương 2-3)**

- [ ] Mở lại `GiuaKi/De1.pdf` và `GiuaKi/de2gk.pdf`, làm lại có bấm giờ 60–90 phút không xem lời giải, rồi so với `GiuaKi/LoiGiai/` — quen lại áp lực thời gian và format nộp bài (`<STT>_HoTen`, chạy lại từ đầu bằng relative path).
- [ ] Thực hành One-Hot / BOW / TF-IDF bằng code có sẵn trong `Baitap/chuong4/` (`bow.py`, `onehot_encoding.py`) và `4/` (`4_Cau1.ipynb`, `4_Cau2.ipynb`).

**Chiều 5/12 (13h30–17h30) — Luyện Chương 5 (Phân cụm) + Chương 6 (Phân lớp)**

- [ ] Dùng bộ tin tức đã gán nhãn chủ đề có sẵn tại `Baitap/Chuong5/Data` (AN, BDS, DL, GDu, TT…) để luyện pipeline: tiền xử lý → TF-IDF → KMeans → in top-từ mỗi cụm.
- [ ] Dùng `Web_Mining_Class/Chapter6/Data/Review.zip` (review gán nhãn neg/pos có sẵn) để luyện phân loại cảm xúc: TF-IDF/BOW → train/test split → Naive Bayes/Logistic Regression → in Confusion Matrix, Accuracy, Precision, Recall, F1.

**Tối 5/12 (dự kiến 19h00–22h00) — Ôn sâu lại Chương 4–6 + làm thử 1 đề tổng hợp (bỏ Chương 7, đề thi không yêu cầu)**

- [ ] Xem lại phần dễ nhầm nhất trong Chương 4, 5, 6 (công thức TF-IDF, cách chọn K, 4 chỉ số Accuracy/Precision/Recall/F1) và luyện lại bằng dữ liệu khác.
- [ ] Ghép thử 1 đề mô phỏng gồm 1 câu Chương 4 + 1 câu Chương 5/6, làm trọn trong \~90 phút để tập quản lý thời gian.

**Sáng 6/12 (trước giờ thi) — Ôn nhẹ, không học kiến thức mới**

- [ ] Đọc lại cheat sheet 1 trang (cuối tài liệu).
- [ ] Kiểm tra môi trường: VS Code + Jupyter chạy được, các thư viện `beautifulsoup4, html5lib, underthesea, scikit-learn, nltk, wordcloud, matplotlib` đã cài sẵn (phòng thi không có mạng).
- [ ] Ngủ đủ, đến phòng thi sớm.

Nguyên tắc chung rút từ đề giữa kỳ: đọc kỹ yêu cầu tên cột/tên file trước khi code, lưu đúng từng bước trung gian (buoc1, buoc2, buoc3,…) vì mỗi bước thường được chấm điểm riêng, và luôn Restart & Run All trước khi nộp để chắc bài chạy lại được.

## Phần I – Lý thuyết (1/2): Chương 1–4

### Chương 1 — Tổng quan Khai phá dữ liệu Web

4 bước KDD: (1) Làm sạch & tích hợp → (2) Trích chọn & chuyển đổi → (3) Khai phá dữ liệu → (4) Đo lường & biểu diễn tri thức.

3 loại dữ liệu: Có cấu trúc (bảng/CSDL) · Phi cấu trúc (văn bản, ảnh, video) · Bán cấu trúc (email, ảnh có metadata).

Web Mining = Data Mining + NLP + WWW, 3 nhánh:

| Loại | Khai thác gì | Ví dụ |
| --- | --- | --- |
| Web Content Mining | Nội dung trang (text/ảnh/video) | Tìm kiếm, phân loại chủ đề, social listening |
| Web Structure Mining | Cấu trúc siêu liên kết | Đánh giá độ quan trọng trang |
| Web Usage Mining | Log truy cập người dùng | Phân tích hành vi, UX |

### Chương 2 — Thu thập & trích xuất dữ liệu Web

Scraping (lấy đúng phần cần, lưu phân tích sau) khác Crawling (duyệt + lấy toàn bộ, phục vụ lập chỉ mục search engine).

Thư viện: BeautifulSoup (bóc tách HTML/XML) · Scrapy (framework đầy đủ) · Selenium (xử lý trang có JavaScript).

`robots.txt`: `User-agent` (bot áp dụng) · `Disallow`/`Allow` (chặn/cho phép đường dẫn) · `Crawl-delay` · `Sitemap`.

`html5lib` tự sửa lỗi HTML (thiếu thẻ đóng), `html.parser` thì không — ưu tiên `html5lib` khi không chắc HTML nguồn chuẩn.

### Chương 3 — Tiền xử lý & khám phá dữ liệu văn bản

Thứ tự chuẩn (đúng theo đề thi giữa kỳ): chữ thường → xóa thẻ HTML → xóa URL → xóa chữ số → chuẩn hóa khoảng trắng → thay emoji/emoticon + chuẩn hóa viết tắt (theo từ điển) → xóa dấu câu → tách từ (`underthesea.word_tokenize`, giữ dấu `_` cho từ ghép) → xóa stop words → thống kê tần suất → trực quan hóa (biểu đồ cột + wordcloud).

Stemming (cắt hậu tố, có thể sai nghĩa) khác Lemmatization (dùng ngữ pháp, về đúng từ gốc).

### Chương 4 — Trích xuất đặc trưng văn bản

5 phương pháp: One-Hot (vector 0/1, mất tần suất) → BOW/Count Vectorizer (giữ tần suất, mất thứ tự từ) → N-grams (nhóm n từ liên tiếp, giữ 1 phần thứ tự) → TF-IDF (trọng số từ theo mức độ đặc trưng) → Word2Vec (embedding theo ngữ cảnh; Skip-gram dự đoán ngữ cảnh từ từ đích, CBOW ngược lại).

```latex
TF(w_k, d_i) = \frac{\text{số lần } w_k \text{ xuất hiện trong } d_i}{\text{tổng số từ trong } d_i}
```

```latex
IDF(w_k, D) = \log\frac{\text{tổng số văn bản}}{\text{số văn bản chứa } w_k}
```

```latex
TF\text{-}IDF(w_k, d_i, D) = TF(w_k, d_i) \times IDF(w_k, D)
```

Ví dụ tính tay (d1 = "the quick brown fox jumps over the lazy dog and", 10 từ): TF("the",d1) = 2/10 = 0.2; "the" xuất hiện ở cả 2 câu trong D nên IDF("the",D) = log(2/2) = 0 ⇒ TF-IDF("the") = 0 — từ phổ biến ở mọi văn bản không có giá trị phân biệt.

## Phần I – Lý thuyết (2/2): Chương 5–7

### Chương 5 — Phân cụm văn bản (học không giám sát)

Độ đo tương đồng:

```latex
cosine(u,v) = \frac{u \cdot v}{\|u\|\,\|v\|}
```

```latex
Jaccard(A,B) = \frac{|A \cap B|}{|A \cup B|}
```

Euclidean distance: càng nhỏ càng tương đồng (ngược chiều Cosine/Jaccard).

Quy trình K-Means: tiền xử lý → vector đặc trưng (TF-IDF/BOW) → chọn K → khởi tạo K tâm ngẫu nhiên → gán điểm vào tâm gần nhất → cập nhật tâm = trung bình cụm → lặp đến khi tâm không đổi.

Chọn K: Elbow Method (vẽ WCSS theo K, chọn điểm gấp khúc) hoặc Silhouette Score (chọn K có điểm cao nhất).

### Chương 6 — Phân lớp văn bản (học có giám sát)

Quy trình: chuẩn bị dữ liệu → tiền xử lý → vector đặc trưng → huấn luyện mô hình → đánh giá hiệu suất.

Confusion Matrix (ví dụ 100 ca, 60 bệnh thật/40 không bệnh, TP=45, FN=15, FP=10, TN=30):

```latex
Accuracy = \frac{TP+TN}{TP+FP+TN+FN} = 0.75
```

```latex
Precision = \frac{TP}{TP+FP} = 0.82
```

```latex
Recall = \frac{TP}{TP+FN} = 0.75
```

```latex
F1 = 2\times\frac{Precision \times Recall}{Precision+Recall} = 0.78
```

Ghi nhớ: Precision = trong số dự đoán "có", bao nhiêu % đúng thật; Recall = trong số thật sự "có", mô hình bắt đúng bao nhiêu %. ROC-AUC: AUC càng gần 1 mô hình càng tốt.

### Chương 7 — Hệ gợi ý (Recommendation Systems)

2 thực thể: User & Item. Utility Matrix = ma trận User × Item (rating/lượt xem…), ô "?" cần dự đoán.

**Content-based**: xây Item's Profile (ma trận thể loại) → nhân với rating user → chuẩn hóa ra User's Profile:

```latex
u_i = \frac{\sum_{j=1}^{n} y_{ij}}{\sum_{k=1}^{m}\sum_{j=1}^{n} y_{kj}}
```

→ nhân User's Profile với Item's Profile toàn bộ item → Ma trận khuyến nghị.

**Collaborative Filtering** (User-based hoặc Item-based): chuẩn hóa UM (trừ rating trung bình) → tính Cosine similarity giữa các user (hoặc item) → dự đoán rating còn thiếu bằng trung bình có trọng số của k láng giềng gần nhất:

```latex
Rating(u,i) = \frac{\sum_{v \in N(u,i)} sim(u,v)\times r_{v,i}}{\sum_{v \in N(u,i)} |sim(u,v)|}
```

→ cộng lại rating trung bình để về thang điểm gốc. Hạn chế CF: cold-start với user/item mới.

## Phần II – Thực hành (1/3): Format đề thi thực tế & cách làm bài ăn điểm

Dựa trên 2 đề thi giữa kỳ thật (`GiuaKi/De1.pdf`, `GiuaKi/de2gk.pdf`) đã có trên máy bạn — cuối kỳ nhiều khả năng giữ cùng format, chỉ đổi chủ đề sang Chương 4–7.

**Khung đề thi giữa kỳ (để hình dung đề cuối kỳ)**:

| Câu | Nội dung | Điểm | Đặc điểm cách chấm |
| --- | --- | --- | --- |
| 1 | Thu thập/bóc tách dữ liệu (HTML → CSV thô → CSV sạch có cột tính toán) | 3.0 | Yêu cầu đúng tên cột, đúng số dòng, đúng công thức làm tròn |
| 2 | Pipeline xử lý nhiều bước (buoc1 → buoc2 → …) | 7.0 | Mỗi bước lưu riêng 1 file, chấm điểm từng bước độc lập |

**Quy định làm bài luôn xuất hiện (đọc kỹ ngay khi mở đề)**:

- Làm trên VS Code / Jupyter (.ipynb), không có Internet — chỉ dùng dữ liệu offline trong Data.zip.
- Không sửa file dữ liệu gốc; kết quả lưu đúng thư mục/tên file đề yêu cầu (vd `Cau1/`, `Cau2/`).
- Nộp thư mục `<STT>_HoTen` nén thành `.zip`, mã hóa UTF-8, chạy lại được bằng đường dẫn tương đối, phải chạy hết mọi cell trước khi nộp.
- Đề thường yêu cầu viết file `nhan_xet.txt` nêu nhận xét dựa trên số liệu thực tế (không suy diễn quá đà) — đừng bỏ qua phần này, có điểm riêng.

**Chiến thuật làm bài khi thi**:

1. Đọc hết đề 1 lượt, gạch chân tên file/tên cột/thứ tự bước được yêu cầu — sai tên cột/tên file bị trừ điểm dù logic đúng.
2. Làm theo đúng thứ tự "bước" (buoc1, buoc2,…) ngay cả khi có cách gộp nhanh hơn — đề chấm từng bước trung gian.
3. Luôn `print()`/kiểm tra nhanh số dòng, số cột sau mỗi bước để tự phát hiện sai sớm.
4. Để dành 5–10 phút cuối giờ: Restart kernel → Run All để chắc bài chạy lại được từ đầu, đúng yêu cầu nộp bài.

## Phần II – Thực hành (2/3): Code mẫu sẵn dùng cho Chương 4–7

### Chương 4 — Vector hóa văn bản

```python
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

docs = ["good but not distinctive", "distinctive but not good"]

# Bag-of-Words
bow = CountVectorizer()
X_bow = bow.fit_transform(docs)
df_bow = pd.DataFrame(X_bow.toarray(), columns=bow.get_feature_names_out())

# TF-IDF
tfidf = TfidfVectorizer()
X_tfidf = tfidf.fit_transform(docs)
df_tfidf = pd.DataFrame(X_tfidf.toarray(), columns=tfidf.get_feature_names_out())

# N-grams (1,2)
ngram = CountVectorizer(ngram_range=(1, 2))
X_ngram = ngram.fit_transform(docs)
```

### Chương 5 — Phân cụm (TF-IDF + KMeans + chọn K)

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

X = TfidfVectorizer(max_features=5000).fit_transform(corpus)  # corpus: list[str] đã tiền xử lý

wcss = []
for k in range(2, 10):
    km = KMeans(n_clusters=k, random_state=42, n_init=10).fit(X)
    wcss.append(km.inertia_)  # dùng vẽ Elbow Method

best_k = 5  # chọn theo biểu đồ Elbow / điểm Silhouette cao nhất
model = KMeans(n_clusters=best_k, random_state=42, n_init=10).fit(X)
labels = model.labels_
```

### Chương 6 — Phân lớp (TF-IDF/BOW + mô hình + đánh giá)

```python
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)
model = MultinomialNB().fit(X_train, y_train)
y_pred = model.predict(X_test)

print(confusion_matrix(y_test, y_pred))
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred, average="weighted"))
print("Recall:", recall_score(y_test, y_pred, average="weighted"))
print("F1:", f1_score(y_test, y_pred, average="weighted"))
```

### Chương 7 — Hệ gợi ý (tự code bằng pandas/numpy)

```python
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Utility Matrix: dòng = user, cột = item, NaN = chưa đánh giá
UM = pd.DataFrame({...})

mean_u = UM.mean(axis=1)
UM_norm = UM.sub(mean_u, axis=0).fillna(0)
sim = pd.DataFrame(cosine_similarity(UM_norm), index=UM.index, columns=UM.index)

def predict(u, i, k=2):
    rated_users = UM.index[UM[i].notna() & (UM.index != u)]
    top_k = sim.loc[u, rated_users].abs().nlargest(k).index
    num = sum(sim.loc[u, v] * UM_norm.loc[v, i] for v in top_k)
    den = sum(abs(sim.loc[u, v]) for v in top_k)
    return mean_u[u] + (num / den if den != 0 else 0)
```

Lưu ý khi code trong phòng thi (không mạng): chuẩn bị sẵn các khối code mẫu này trong máy trước khi thi (vì không tải được từ GitHub), nhớ luôn đổi `corpus`/`X`/`y`/`UM` theo đúng dữ liệu đề cho.

## Phần II – Thực hành (3/3): Dữ liệu luyện tập có sẵn trên máy bạn (`D:\Nam4\KPW_4`)

| Chương | Vị trí dữ liệu đã có | Gợi ý luyện tập |
| --- | --- | --- |
| 2–3 (ôn format đề thi) | `GiuaKi/De1.pdf`, `de2gk.pdf` + `GiuaKi/LoiGiai/` | Làm lại đề có bấm giờ, so với lời giải |
| 4 | `Baitap/chuong4/` (`bow.py`, `onehot_encoding.py`), `4/` (`4_Cau1.ipynb`, `4_Cau2.ipynb`, `bow.csv`, `tan_suat_tu.csv`) | Chạy lại, sửa sang dữ liệu khác để chắc hiểu, không chỉ đọc |
| 5 | `Baitap/Chuong5/Data` — tin tức đã gán nhãn chủ đề (AN=an ninh, BDS=bất động sản, DL=du lịch, GDu=giáo dục, TT=thể thao…) | Tiền xử lý → TF-IDF → KMeans với K=5 (đúng số chủ đề thật) → so khớp cụm với nhãn để tự kiểm tra |
| 6 | `Web_Mining_Class/Chapter6/Data/Review.zip` (review gán nhãn neg/pos) | Luyện phân loại cảm xúc, in đủ Confusion Matrix + 4 chỉ số |
| 7 | Chưa có sẵn — tự tạo 1 Utility Matrix nhỏ (5–6 user × 5 item) theo mẫu slide | Luyện tính tay rồi code lại bằng mẫu ở Phần II (2/3) |

Mẹo: các thư mục `Baitap/chuong3/ket_qua*`, `4/` đã có sẵn kết quả mẫu (csv/png) — chạy code của bạn xong thì so sánh ngay với các file này để tự chấm, không cần chờ ai sửa bài.

## Phần III – Câu hỏi luyện tập

**A. Lý thuyết nhanh (tự hỏi – tự trả lời trong 10 phút)**

1. Vì sao cần `html5lib` thay vì `html.parser`? → Tự sửa lỗi thẻ HTML thiếu đóng.
2. BOW khác One-Hot ở điểm nào? → BOW giữ tần suất, One-Hot chỉ đánh dấu 0/1.
3. Vì sao từ xuất hiện ở MỌI văn bản có TF-IDF = 0? → Vì IDF = log(N/N) = 0, từ đó không giúp phân biệt văn bản.
4. Precision cao – Recall thấp nghĩa là gì? → Mô hình chắc chắn khi dự đoán "có" nhưng bỏ sót nhiều ca thật sự "có".
5. K trong K-Means và K trong K-Nearest Neighbor (dùng ở Collaborative Filtering) có giống nhau không? → Không: K-Means = số cụm; KNN/CF = số láng giềng gần nhất dùng để dự đoán rating.
6. Hạn chế chính của Content-based và của Collaborative Filtering? → Content-based: chỉ gợi ý quanh thể loại cũ. CF: cold-start với user/item mới.

**B. Bài tập tính tay (có đáp án)**

*Bài 1 — TF-IDF.* d1="good but not distinctive", d2="neither good nor distinctive". Tính TF-IDF("good", d1). → TF=1/4=0.25; "good" có ở cả 2 câu ⇒ IDF=log(2/2)=0 ⇒ TF-IDF=0.

*Bài 2 — Cosine similarity.* u=\[1,0,1,1\], v=\[0,1,1,1\]. → u·v=2; ‖u‖=‖v‖=√3 ⇒ cosine=2/3≈0.667.

*Bài 3 — Confusion Matrix.* TP=90, FP=5, TN=95, FN=10. → Accuracy=185/200=0.925; Precision=90/95≈0.947; Recall=90/100=0.9; F1≈0.923.

*Bài 4 — Jaccard.* A={data,is,the,oil,of,digital,economy} (7 từ, từ câu "Data is the oil of the digital economy"), B={data,is,a,new,oil} (5 từ). → Giao={data,is,oil}=3; hợp=7+5−3=9 ⇒ Jaccard=3/9=0.333. *(Lưu ý: slide gốc Chương 5 vô tình thêm từ "new" vào tập của câu A dù "new" không xuất hiện ở câu A — nếu tính theo đúng tập slide đưa ra thì được 4/9=0.444; nên hiểu bản chất công thức hơn là học thuộc số 0.444.)*

*Bài 5 — Collaborative Filtering.* User A=\[5,3,4\], B=\[4,3,5\] trên 3 item chung. → A·B=49; ‖A‖=‖B‖=√50 ⇒ cosine≈0.98 → A và B rất giống sở thích, có thể dùng rating của B để gợi ý cho A.

**C. Checklist code nên luyện tay trước khi thi**

- [ ] Đọc HTML offline bằng BeautifulSoup + html5lib, trích đúng field theo class CSS.
- [ ] Pipeline tiền xử lý đủ bước, lưu từng bước ra CSV riêng như đề giữa kỳ.
- [ ] Build TF-IDF bằng tay (không sklearn) cho 1 corpus nhỏ, so khớp với `TfidfVectorizer`.
- [ ] K-Means + Elbow Method trên 1 tập văn bản, in top-từ mỗi cụm.
- [ ] Naive Bayes/Logistic Regression + in đủ Accuracy/Precision/Recall/F1.
- [ ] Dự đoán 1 ô rating còn thiếu bằng User-Based CF, trình bày đủ các bước trung gian.

## Góc nhìn nhanh trước khi vào phòng thi (Cheat Sheet 1 trang)

| Công thức | Ý nghĩa |
| --- | --- |
| TF = số lần từ / tổng số từ trong văn bản | Tần suất cục bộ |
| IDF = log(tổng số văn bản / số văn bản chứa từ) | Độ hiếm trên toàn corpus |
| TF-IDF = TF × IDF | Trọng số đặc trưng của từ |
| cosine = (u·v) / (‖u‖‖v‖) | Tương đồng theo góc vector — càng gần 1 càng giống |
| Jaccard = \|A∩B\| / \|A∪B\| | Tương đồng theo tập hợp từ |
| Accuracy = (TP+TN)/(TP+FP+TN+FN) | % dự đoán đúng tổng thể |
| Precision = TP/(TP+FP) | Trong số dự đoán "có", bao nhiêu đúng |
| Recall = TP/(TP+FN) | Trong số thật "có", bắt đúng bao nhiêu |
| F1 = 2×P×R/(P+R) | Trung bình điều hoà Precision & Recall |

Thư viện hay dùng: `requests`, `BeautifulSoup` (parser `html5lib`), `re`, `underthesea` (tiếng Việt), `nltk`, `sklearn.feature_extraction.text` (`CountVectorizer`, `TfidfVectorizer`), `sklearn.cluster.KMeans`, `sklearn.naive_bayes`, `sklearn.metrics`.

3 lỗi hay gặp nhất khi chữa bài trước đây: thiếu dấu khi so khớp stopwords tiếng Việt (so từ không dấu với từ có dấu), quên chạy lại notebook từ đầu trước khi nộp (dễ lỗi thứ tự biến khi chạy ngắt quãng), và sai tên cột/tên file so với đề yêu cầu dù logic đúng. Kiểm tra 3 điều này trước khi nộp bài.

Chúc bạn ôn tập hiệu quả và thi tốt.

## Ngân hàng đầy đủ các dạng bài code (Chương 2–6)

Dựa trên toàn bộ thư mục `Web_Mining_Class` có sẵn trên máy bạn (mỗi dạng có 1 file code chạy được, không cần mạng) — dùng bảng này để chắc chắn không bỏ sót dạng bài nào trước giờ thi.

### Chương 2 — Thu thập dữ liệu Web

| # | Dạng bài | Mô tả | File tham khảo |
| --- | --- | --- | --- |
| 1 | Lấy HTML thô | `requests.get(url).text` lấy toàn bộ mã nguồn trang | Exam21 |
| 2 | Trích xuất bằng Regex | `re.findall` lấy số/nội dung giữa thẻ HTML | Exam22a, Exam22b |
| 3 | Crawl 1 trang danh sách bằng Regex | Lấy nhiều trường (tiêu đề, giá, diện tích...) rồi ghi ra file txt | Exam23 |
| 4 | So sánh parser | `html.parser` giữ nguyên lỗi, `html5lib` tự sửa thẻ thiếu đóng | Exam24a/b |
| 5 | BeautifulSoup + CSS selector | `find_all(tag, class_=...)` bóc tách theo class | Exam25a |
| 6 | Thu thập danh sách link | Lấy link kế tiếp bằng Regex, đệ quy hoặc theo quy tắc URL (`?page=n`) | Exam25b |
| 7 | Crawl qua RSS (Regex) | Lấy `<link>` trong file RSS, tải từng trang về | Exam26 |
| 8 | Crawl qua RSS (BeautifulSoup) | Lấy link từ RSS, bóc tách tiêu đề/mô tả/nội dung chi tiết | Exam27 |
| 9 | Crawl đệ quy toàn site | BFS theo `<a href>`, lọc theo domain, tránh lặp link đã thăm | Exam28 |

### Chương 3 — Tiền xử lý văn bản

| # | Dạng bài | Mô tả | File tham khảo |
| --- | --- | --- | --- |
| 1 | Chữ thường | `.lower()` | Exam31 |
| 2 | Pipeline đầy đủ 1 file | Đọc file → làm sạch → tokenize → tần suất → wordcloud | Exam310 |
| 3 | Xóa dấu câu | Bằng `re.sub` hoặc `string.punctuation` | Exam32a/b |
| 4 | Xóa chữ số | `re.sub(r"\d+", ...)` | Exam32c |
| 5 | Xóa thẻ HTML | BeautifulSoup `.decompose()` thẻ `style`/`script` | Exam32d |
| 6 | Emoji/emoticon → chữ | Thư viện `emot` | Exam33 |
| 7 | Xóa stop words | Từ điển `nltk` (Anh) hoặc file `.txt` (Việt) | Exam34a/b |
| 8 | Tách câu | `.split(".")` hoặc `nltk.sent_tokenize` | Exam35a/b |
| 9 | Chuẩn hóa viết tắt | Từ điển `lookup_dict` tra cứu từng từ | Exam36 |
| 10 | Sửa lỗi chính tả | `TextBlob().correct()` hoặc `autocorrect.spell()` | Exam37a/b |
| 11 | Tách từ | `nltk.word_tokenize` (Anh) / `underthesea.word_tokenize` (Việt) | Exam38a/b |
| 12 | Lemmatization | `WordNetLemmatizer` sau khi tách câu + tách từ | Exam39 |

### Chương 4 — Trích xuất đặc trưng văn bản

| # | Dạng bài | Mô tả | File tham khảo |
| --- | --- | --- | --- |
| 1 | One-Hot Encoding | `pandas.get_dummies` trên danh sách từ | Exam41 |
| 2 | BOW tự code tay | Tự đếm từ theo từ điển, không dùng sklearn | Exam42a |
| 3 | BOW bằng sklearn | `CountVectorizer` | Exam42b |
| 4 | N-gram tự code tay | `zip(*[words[i:] ...])` | Exam43a |
| 5 | N-gram bằng nltk | `nltk.util.ngrams` | Exam43b |
| 6 | N-gram bằng sklearn | `CountVectorizer(ngram_range=...)` | Exam43c |
| 7 | So khớp câu bằng N-gram + Euclidean | Tìm cặp câu giống nhau nhất | Exam43d |
| 8 | TF-IDF tự code tay | Tự tính TF, IDF, TF-IDF từng bước | Exam44a |
| 9 | TF-IDF bằng sklearn | `TfidfVectorizer` | Exam44b |
| 10 | Word2Vec | `gensim.Word2Vec` (CBOW/Skip-gram) | Exam45 |

### Chương 5 — Độ tương đồng & Phân cụm văn bản

| # | Dạng bài | Mô tả | File tham khảo |
| --- | --- | --- | --- |
| 1 | Cosine similarity (BOW) | `CountVectorizer` + `cosine_similarity` | Exam51a |
| 2 | Cosine similarity (Word2Vec) | So khớp vector embedding | Exam51b |
| 3 | Jaccard similarity | Tự code bằng tập hợp từ | Exam52 |
| 4 | Euclidean distance | `scipy.spatial.distance.cdist` | Exam53 |
| 5 | Similarity nhiều văn bản tiếng Anh | Đọc file, tiền xử lý (lemmatize), tính ma trận Cosine | Exam54a |
| 6 | Similarity nhiều văn bản tiếng Việt | Tương tự nhưng dùng `underthesea` | Exam54b |
| 7 | Chọn K bằng Elbow | Vẽ WCSS theo K | Exam55a |
| 8 | Chọn K bằng Silhouette | Vẽ điểm Silhouette theo K | Exam55b |
| 9 | Pipeline phân cụm dữ liệu lớn | Tiền xử lý → TF-IDF → giảm chiều (TruncatedSVD) → Elbow/Silhouette → KMeans → top từ mỗi cụm → trực quan hóa MDS | Exam56 |
| 10 | Phân cụm câu tiếng Việt + visualize | TF-IDF → Silhouette → KMeans → scatter plot | Exam57 |

### Chương 6 — Phân lớp văn bản

| # | Dạng bài | Mô tả | File tham khảo |
| --- | --- | --- | --- |
| 1 | Pipeline phân loại đầy đủ | Đọc CSV → làm sạch cột → thống kê nhãn → tiền xử lý (regex+lemmatize+stopwords) → BOW → train/test 66/33 → Logistic Regression → Confusion Matrix + Accuracy + classification\_report | Exam61 |

Tất cả các file này nằm sẵn trong `Web_Mining_Class/ChapterX/` trên máy bạn — mở từng file, chạy thử, rồi tự che code và viết lại để luyện phản xạ.

## Đề thi mô phỏng tổng hợp (giống format cuối kỳ)

Cuối kỳ là 1 đề dài, gồm nhiều câu nối tiếp nhau trên cùng 1 bộ dữ liệu (không tách rời từng chương như đề giữa kỳ). Dưới đây là 3 đề mô phỏng để luyện đúng format — làm mỗi đề trong khoảng 90–120 phút không xem tài liệu.

### Đề mô phỏng 1 — Đánh giá sản phẩm thương mại điện tử (Chương 2→6)

**Dữ liệu cho sẵn (offline):** `Data/pages/trang1.html`, `trang2.html` (HTML tĩnh, mỗi sản phẩm nằm trong `div.product-card` chứa `.product-name`, `.list-price`, `.sale-price`); `Data/reviews_raw.csv` (`san_pham`, `noi_dung_danh_gia`, `so_sao`); `Data/vietnamese-stopwords.txt`.

**Câu 1 (2 điểm) — Chương 2: Thu thập dữ liệu** a) Dùng BeautifulSoup (parser `html5lib`) đọc cả 2 file HTML, trích xuất ra DataFrame gồm `ten_sp`, `gia_goc`, `gia_ban` (kiểu số nguyên). b) Lưu kết quả ra `san_pham_tho.csv`.

**Câu 2 (2 điểm) — Chương 3: Tiền xử lý văn bản** a) Đọc `reviews_raw.csv`, kiểm tra dòng rỗng/trùng. b) Tiền xử lý `noi_dung_danh_gia`: chữ thường → xóa URL/số → tách từ tiếng Việt (giữ dấu `_`) → xóa stop words, lưu `buoc1_tien_xu_ly.csv`. c) Thống kê 15 từ phổ biến nhất, lưu `buoc2_tan_suat.csv` và biểu đồ `bieu_do_tan_suat.png`.

**Câu 3 (3 điểm) — Chương 4–5: Đặc trưng & Phân cụm** a) Xây dựng vector TF-IDF cho cột đã làm sạch. b) Dùng Elbow Method hoặc Silhouette Score chọn K (thử K=2–8), lưu `bieu_do_elbow.png`. c) Chạy K-Means với K đã chọn, lưu nhãn cụm vào `buoc3_phan_cum.csv` và viết `nhan_xet.txt` nêu đặc điểm mỗi cụm.

**Câu 4 (3 điểm) — Chương 6: Phân lớp cảm xúc** a) Gán nhãn: `so_sao >= 4` là "tich\_cuc", ngược lại "tieu\_cuc". b) Chia train/test 70/30, huấn luyện Logistic Regression trên vector TF-IDF. c) In Confusion Matrix, Accuracy, Precision, Recall, F1, lưu `ket_qua_danh_gia.txt`.

### Đề mô phỏng 2 — Tin tức theo chủ đề (Chương 2→6)

**Dữ liệu cho sẵn:** `Data/rss_sample.xml` (file RSS tĩnh, 6 thẻ `<item>` gồm `<title>`, `<link>`, `<description>`); `Data/News/` (\~300 file `.txt`, tên file có tiền tố chủ đề `AN_`, `BDS_`, `DL_`, `GDu_`, `TT_`).

**Câu 1 (2 điểm) — Chương 2: Thu thập dữ liệu** a) Dùng Regex hoặc BeautifulSoup đọc `rss_sample.xml`, trích ra `title` và `link` của từng tin, lưu `ds_tin.csv`.

**Câu 2 (2 điểm) — Chương 3: Tiền xử lý** a) Đọc toàn bộ file trong `Data/News/`, tạo DataFrame `ten_file`, `chu_de` (suy từ tiền tố tên file), `noi_dung`. b) Tiền xử lý toàn bộ cột `noi_dung`, lưu `thong_ke_chu_de.csv` (số lượng văn bản theo chủ đề).

**Câu 3 (3 điểm) — Chương 4–5: Đặc trưng & Phân cụm** a) Xây dựng TF-IDF (`max_features=3000`). b) Phân cụm K-Means với K=5, lưu `ket_qua_phan_cum.csv`. c) So sánh nhãn cụm với `chu_de` gốc bằng `pd.crosstab`, lưu `bang_doi_chieu.csv` và nhận xét trong `nhan_xet.txt`.

**Câu 4 (3 điểm) — Chương 6: Phân lớp chủ đề** a) Dùng nhãn `chu_de` thật, chia train/test, huấn luyện Naive Bayes hoặc Logistic Regression trên vector TF-IDF. b) In Accuracy, Precision, Recall, F1 (trung bình các lớp), lưu `bao_cao_phan_lop.txt`.

### Đề mô phỏng 3 — Bình luận mạng xã hội (Chương 2→6)

**Dữ liệu cho sẵn:** `Data/comments_page.html` (HTML tĩnh, mỗi bình luận nằm trong `div.comment-item` chứa `.comment-text`, `.comment-like`); `Data/tu_dien_chuan_hoa.csv`; `Data/emoji_map.csv`.

**Câu 1 (2 điểm) — Chương 2: Thu thập dữ liệu** a) Trích xuất tất cả bình luận từ `comments_page.html` bằng BeautifulSoup, lưu `comments_raw.csv` (cột `noi_dung`, `so_like`).

**Câu 2 (2 điểm) — Chương 3: Tiền xử lý đầy đủ** a) Áp dụng đầy đủ pipeline: chuẩn hóa emoji (`emoji_map.csv`) → chuẩn hóa viết tắt (`tu_dien_chuan_hoa.csv`) → xóa dấu câu → tách từ → xóa stop words, lưu `buoc1_sach.csv`.

**Câu 3 (3 điểm) — Chương 4: Đặc trưng N-gram** a) Xây dựng vector N-gram (1,2) cho cột đã làm sạch. b) Liệt kê 10 bigram phổ biến nhất, lưu `top10_bigram.csv`.

**Câu 4 (3 điểm) — Chương 5 hoặc 6 (tùy đề thực tế chỉ định 1 trong 2)** a) Nếu phân cụm: TF-IDF → Elbow/Silhouette chọn K → K-Means → lưu nhãn cụm + nhận xét. b) Nếu phân lớp: gán nhãn theo từ khóa cho sẵn trong đề → huấn luyện mô hình → in đủ 4 chỉ số đánh giá.

*(Cả 3 đề đều không có câu về Hệ gợi ý/Chương 7 vì đề thi đã xác nhận không yêu cầu.)*

Gợi ý luyện: chọn 1 đề, bấm giờ 90–120 phút, làm không xem lời giải — xong rồi đối chiếu với các file `Exam*` tương ứng ở bảng dạng bài phía trên để tự chấm.

## Lời giải chi tiết 3 đề mô phỏng

### Lời giải Đề 1 — Đánh giá sản phẩm TMĐT

```python
from pathlib import Path
import re
from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
from underthesea import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

DATA = Path("Data")

# Cau 1
rows = []
for fname in ["trang1.html", "trang2.html"]:
    html = (DATA / "pages" / fname).read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html5lib")
    for card in soup.select(".product-card"):
        ten_sp = card.select_one(".product-name").get_text(strip=True)
        gia_goc = int(re.sub(r"\D", "", card.select_one(".list-price").get_text()))
        gia_ban = int(re.sub(r"\D", "", card.select_one(".sale-price").get_text()))
        rows.append({"ten_sp": ten_sp, "gia_goc": gia_goc, "gia_ban": gia_ban})
pd.DataFrame(rows).to_csv("san_pham_tho.csv", index=False, encoding="utf-8")

# Cau 2
df = pd.read_csv(DATA / "reviews_raw.csv")
print(df.shape, df.isna().sum())
stopwords = set((DATA / "vietnamese-stopwords.txt").read_text(encoding="utf-8").split("\n"))

def tien_xu_ly(text):
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"\d+", " ", text)
    text = word_tokenize(text, format="text")
    text = re.sub(r"[^\w\s_]", "", text)
    return " ".join(w for w in text.split() if w not in stopwords)

df["noi_dung_sach"] = df["noi_dung_danh_gia"].apply(tien_xu_ly)
df.to_csv("buoc1_tien_xu_ly.csv", index=False, encoding="utf-8")

top15 = Counter(" ".join(df["noi_dung_sach"]).split()).most_common(15)
pd.DataFrame(top15, columns=["tu", "tan_suat"]).to_csv("buoc2_tan_suat.csv", index=False)
words, freqs = zip(*top15)
plt.figure(figsize=(10, 5)); plt.bar(words, freqs); plt.xticks(rotation=45, ha="right")
plt.tight_layout(); plt.savefig("bieu_do_tan_suat.png")

# Cau 3
vect = TfidfVectorizer()
X = vect.fit_transform(df["noi_dung_sach"])
scores = []
for k in range(2, 9):
    km = KMeans(n_clusters=k, random_state=42, n_init=10).fit(X)
    scores.append(silhouette_score(X, km.labels_))
plt.figure(); plt.plot(range(2, 9), scores, marker="o")
plt.xlabel("K"); plt.ylabel("Silhouette"); plt.savefig("bieu_do_elbow.png")

best_k = list(range(2, 9))[scores.index(max(scores))]
km = KMeans(n_clusters=best_k, random_state=42, n_init=10).fit(X)
df["cum"] = km.labels_
df.to_csv("buoc3_phan_cum.csv", index=False, encoding="utf-8")

with open("nhan_xet.txt", "w", encoding="utf-8") as f:
    for c in sorted(df["cum"].unique()):
        tu_cum = Counter(" ".join(df[df["cum"] == c]["noi_dung_sach"]).split()).most_common(5)
        f.write(f"Cum {c}: tap trung vao {', '.join(w for w, _ in tu_cum)}\n")

# Cau 4
df["nhan"] = df["so_sao"].apply(lambda x: "tich_cuc" if x >= 4 else "tieu_cuc")
X_train, X_test, y_train, y_test = train_test_split(X, df["nhan"], test_size=0.3, random_state=42, stratify=df["nhan"])
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
y_pred = model.predict(X_test)
with open("ket_qua_danh_gia.txt", "w", encoding="utf-8") as f:
    f.write(str(confusion_matrix(y_test, y_pred)) + "\n")
    f.write(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}\n")
    f.write(f"Precision: {precision_score(y_test, y_pred, average='weighted'):.3f}\n")
    f.write(f"Recall: {recall_score(y_test, y_pred, average='weighted'):.3f}\n")
    f.write(f"F1: {f1_score(y_test, y_pred, average='weighted'):.3f}\n")
```

### Lời giải Đề 2 — Tin tức theo chủ đề

```python
# Cau 1
xml = (DATA / "rss_sample.xml").read_text(encoding="utf-8")
titles = re.findall(r"<title>(.*?)</title>", xml)[1:]
links = re.findall(r"<link>(.*?)</link>", xml)[1:]
pd.DataFrame({"title": titles, "link": links}).to_csv("ds_tin.csv", index=False, encoding="utf-8")

# Cau 2
rows = []
for fp in (DATA / "News").glob("*.txt"):
    rows.append({"ten_file": fp.name, "chu_de": fp.name.split("_")[0],
                 "noi_dung": fp.read_text(encoding="utf-8", errors="ignore")})
df = pd.DataFrame(rows)
df["noi_dung_sach"] = df["noi_dung"].apply(tien_xu_ly)
df["chu_de"].value_counts().to_csv("thong_ke_chu_de.csv")

# Cau 3
vect = TfidfVectorizer(max_features=3000)
X = vect.fit_transform(df["noi_dung_sach"])
km = KMeans(n_clusters=5, random_state=42, n_init=10).fit(X)
df["cum"] = km.labels_
df.to_csv("ket_qua_phan_cum.csv", index=False, encoding="utf-8")
bang = pd.crosstab(df["chu_de"], df["cum"])
bang.to_csv("bang_doi_chieu.csv")
with open("nhan_xet.txt", "w", encoding="utf-8") as f:
    f.write(str(bang))

# Cau 4
X_train, X_test, y_train, y_test = train_test_split(X, df["chu_de"], test_size=0.3, random_state=42, stratify=df["chu_de"])
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
y_pred = model.predict(X_test)
with open("bao_cao_phan_lop.txt", "w", encoding="utf-8") as f:
    f.write(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}\n")
    f.write(f"Precision: {precision_score(y_test, y_pred, average='macro'):.3f}\n")
    f.write(f"Recall: {recall_score(y_test, y_pred, average='macro'):.3f}\n")
    f.write(f"F1: {f1_score(y_test, y_pred, average='macro'):.3f}\n")
```

### Lời giải Đề 3 — Bình luận mạng xã hội

```python
from sklearn.feature_extraction.text import CountVectorizer

# Cau 1
html = (DATA / "comments_page.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html5lib")
rows = []
for item in soup.select(".comment-item"):
    noi_dung = item.select_one(".comment-text").get_text(strip=True)
    so_like = int(re.sub(r"\D", "", item.select_one(".comment-like").get_text()) or 0)
    rows.append({"noi_dung": noi_dung, "so_like": so_like})
df = pd.DataFrame(rows)
df.to_csv("comments_raw.csv", index=False, encoding="utf-8")

# Cau 2
emoji_map = dict(pd.read_csv(DATA / "emoji_map.csv").values)
tu_dien = dict(pd.read_csv(DATA / "tu_dien_chuan_hoa.csv").values)

def tien_xu_ly_full(text):
    text = str(text).lower()
    for k, v in emoji_map.items():
        text = text.replace(k, f" {v} ")
    text = word_tokenize(text, format="text")
    words = [tu_dien.get(w, w) for w in text.split()]
    text = re.sub(r"[^\w\s_]", "", " ".join(words))
    return " ".join(w for w in text.split() if w not in stopwords)

df["noi_dung_sach"] = df["noi_dung"].apply(tien_xu_ly_full)
df.to_csv("buoc1_sach.csv", index=False, encoding="utf-8")

# Cau 3
bigram = CountVectorizer(ngram_range=(1, 2))
X_ng = bigram.fit_transform(df["noi_dung_sach"])
counts = X_ng.toarray().sum(axis=0)
top10 = sorted(zip(bigram.get_feature_names_out(), counts), key=lambda x: -x[1])[:10]
pd.DataFrame(top10, columns=["cum_tu", "tan_suat"]).to_csv("top10_bigram.csv", index=False)

# Cau 4a - neu la phan cum
Xc = TfidfVectorizer().fit_transform(df["noi_dung_sach"])
km = KMeans(n_clusters=3, random_state=42, n_init=10).fit(Xc)
df["cum"] = km.labels_

# Cau 4b - neu la phan lop (doi tu_khoa_xau theo de cho)
# tu_khoa_xau = ["te", "dom", "xau"]
# df["nhan"] = df["noi_dung_sach"].apply(lambda t: "tieu_cuc" if any(k in t for k in tu_khoa_xau) else "tich_cuc")
# ... train_test_split + LogisticRegression + in 4 chi so nhu Cau 4 De 1
```

## Cách "nhạy" để xử lý khi đề thay đổi

Mọi đề dù khác nhau đều dùng chung 1 khung — chỉ đổi tham số. Nhận diện đúng khung + tham số là cách nhanh nhất để không bị động:

**1. Khung cố định (giống nhau giữa các đề):**

- Chương 2: đọc file → BeautifulSoup/Regex → DataFrame → `to_csv`
- Chương 3: lower → xóa URL/số → tokenize → xóa stopword → lưu + tần suất + biểu đồ
- Chương 4: Vectorizer (`CountVectorizer`/`TfidfVectorizer`) → `fit_transform` → DataFrame
- Chương 5: Vectorizer → (Elbow/Silhouette chọn K) → `KMeans` → gán nhãn cụm
- Chương 6: Vectorizer → `train_test_split` → `model.fit` → `model.predict` → in 4 chỉ số

**2. Tham số hay đổi theo đề (đọc kỹ đề để thay đúng chỗ):**

- Tên file/thư mục dữ liệu, tên cột, tên class CSS (`.product-name` có thể đổi thành `.ten-san-pham`)
- Ngưỡng gán nhãn (`so_sao >= 4` có thể đổi thành `>= 3` hay theo từ khóa)
- Tỷ lệ train/test (70/30, 66/33, 80/20)
- Số K cụm, hoặc yêu cầu tự tìm K bằng Elbow/Silhouette
- Tên file/cột output — phải đúng chính tả như đề yêu cầu

**3. Gặp dạng lạ chưa luyện:** tìm dạng GẦN NHẤT trong bảng Ngân hàng dạng bài ở trên, áp khung tương ứng — khác biệt thường chỉ nằm ở tham số, không phải toàn bộ logic.

**4. Luôn kiểm tra giữa chừng:** in `.shape`, `.head()`, `.columns` sau mỗi bước — phát hiện lỗi sớm thay vì chạy xong mới biết sai.
