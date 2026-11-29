# Báo cáo phản biện và biên tập khóa luận

Ngày đối chiếu 29/11/2026. Bản đọc là [PDF tiếng Việt](outputs/thesis/thesis.pdf). [Nguồn LaTeX](thesis/main.tex) dùng XeLaTeX và Biber. Bản trước lượt này có 65 trang và SHA-256 `8f99947b203149a7784cdeae51dda151550ca4010fb252f37c3043f28b8019e2`.

## Nhận định của người phản biện

Đóng góp có thể bảo vệ là một thiết kế ghép cặp cho phép truy từ chu kỳ lịch sử đến đề xuất, hành động cuối và lợi suất sau chi phí. Cách tổ chức năm biến thể cho thấy bộ phận nào dùng tỷ lệ thực nghiệm, bộ phận nào cập nhật hậu nghiệm và khi nào một đề xuất đủ điều kiện làm đổi lệnh. Ví dụ FPT cho thấy ngay cả khi có dự báo số, quy tắc chọn hành động và quy tắc ghi nhãn vẫn phải được kiểm tra riêng.

Bằng chứng về lợi ích kinh tế còn hạn chế. Trong đánh giá bổ sung, tám phương pháp đều lỗ trung bình trên 45 tài khoản đủ chu kỳ. So với Common, mỗi biến thể v1–v4 chỉ đổi hành động ở một hoặc hai cặp mã–ngày. Ba lần v5 đổi hành động của Fact Anchor cùng thuộc một cặp mã–ngày. Lợi suất ở các tài khoản còn lại và hiệu quả trên giai đoạn mới vẫn là câu hỏi mở. Các bảng và kết luận đã giữ cả đối chứng tiền mặt lẫn kết quả bất lợi.

Phạm vi đọc gồm hai bìa, phần đầu, sáu chương, danh mục tài liệu tham khảo, 23 bảng, 19 hình đánh số và một thuật toán. Hai khung của Hình 4.3 dùng chung một số hình. Sáu phụ lục A–F thuộc [bản lịch sử P8](evidence/thesis/archive/p8-source.zip). Bản tiếng Việt hiện hành kết thúc ở tài liệu tham khảo.

## Phát hiện và quyết định biên tập

| Mức | Vị trí trong bản thảo | Phát hiện và xử lý |
| --- | --- | --- |
| P0 | Chương 4 §4.1, Chương 5 §5.1 và Bảng 5.16 | **Sai phạm vi quy tắc vận hành.** Cách ghi “tối đa ba lần thử” có thể áp cho cả hai nghiên cứu. Phụ lục C của P8 và hồ sơ thực thi phân biệt trần ba lần, kể cả sửa định dạng, trong nghiên cứu ngữ cảnh ban đầu với lần thu cuối của nghiên cứu thành phần đã bỏ trần nội bộ. Đã sửa ở cả mô tả phương pháp và bảng kiểm chứng. |
| P0 | Chương 3 §3.1, Chương 4 §4.1, Chương 5 §5.2 và §5.6 | **Giới hạn dữ liệu đã xác minh.** Tư liệu Common lịch sử còn ghi thời hạn theo cách cũ. Đã dẫn tới công thức mua ở giá mở phiên kế và bán ở giá đóng phiên thứ ba. Kho ban đầu có 828/852 giá trị lợi suất lệch quá ngưỡng $10^{-8}$ điểm phần trăm. Đã ghi rõ đây là số sai khác về giá trị. Sáu mốc FIN12 thiếu nhãn thực thi. Hai chỉ tiêu toàn mẫu vẫn để chưa xác định. |
| P1 | Tóm tắt, Chương 1 §1.3, Chương 5 §5.1–5.2 | **Đại lượng cần ước lượng.** Đã viết công thức lợi suất theo tập tài khoản và số lượt, giải thích MDD là trung bình mức sụt giảm tối đa của từng tài khoản và làm rõ giả định vốn riêng. Bản tóm tắt nêu ngay việc thiếu hai chỉ tiêu toàn mẫu trước kết quả phân tích phụ. |
| P1 | Chương 2 §2.5, Chương 5 §5.1 và Chương 6 §6.3 | **Phụ thuộc thời gian và thứ tự chạy.** Trong 147 nhóm ghép cặp của nghiên cứu thành phần, 40 nhóm lệch thứ tự thực hiện dự kiến và chín nhóm trải qua nhiều đợt thực thi. Ba lượt trong nghiên cứu ngữ cảnh dùng chung báo cáo đầu nguồn. Đã phân biệt hai nguồn biến thiên và dẫn nguồn phù hợp với bootstrap khối vòng độ dài cố định. |
| P1 | Chương 3 §3.4–3.5, Chương 4 §4.1 và §4.6 | **Diễn giải phương pháp.** Đã phân biệt lưới Beta ấn định trước với trọng số được khớp, làm rõ khóa truy xuất riêng của v1–v4 và v5, dùng ngày giao dịch trong điều kiện tất toán và thống nhất ký hiệu vectơ. |
| P1 | Chương 5 §5.2 và §5.6 | **So sánh trên cùng tập mốc.** Đã giữ hai điểm Brier công bố trên các tập riêng, tính bổ sung điểm Brier trên 66 mốc chung từ dự báo đã lưu và ghi mẫu số ngay cạnh kết quả. Đã tách 189 phản hồi mới của v5 trong FIN12 thành 182 đề xuất trùng neo, bốn đề xuất khác neo bị bác và ba đề xuất được chấp nhận. |
| P1 | Chương 5 §5.6 và Chương 6 §6.3 | **Rủi ro cần bằng chứng mới.** Mười mốc HVN trong hồ sơ có cờ cần kiểm tra sàn hoặc lịch phiên. Chưa xác định mức ảnh hưởng tới kết quả. Cửa sổ giá hợp lệ cũng chưa đủ để chứng nhận lịch sử phát hành dữ liệu hoặc tri thức tiền huấn luyện của LLM từ xa. |
| P2 | Chương 3 §3.5, Chương 4 §4.1 và §4.6, Chương 5 §5.1, §5.5, danh mục tài liệu | Đã làm rõ xuất xứ và giấy phép Hình 3.2, thống nhất thuật ngữ cho tác vụ lịch sử, tác vụ đích và hàm hợp lý, chỉnh tên chỉ tiêu, đơn vị của tổng lỗ qua các lượt. Chương 2 dẫn báo cáo kỹ thuật khối vòng của Politis và Romano theo bản lưu tại Stanford. |
| P3 | Hình 5.2–5.3, Chương 6 §6.3 | Đã đồng bộ dấu thập phân với bảng số, thứ tự phương pháp ở Hình 5.2 với Bảng 5.4 và phân biệt “phản hồi mới” với “kế thừa”. Đã gộp các câu lặp ở phần giới hạn thành ba đoạn theo nguồn sai lệch, tránh dòng cuối chương trôi sang trang riêng. |

Các thay đổi thuộc [các tệp chương](thesis/latex/chapters/), [phần đầu](thesis/latex/frontmatter/content.tex), [Bảng 4.1](thesis/latex/tables/system_versions.tex), [nguồn hình](thesis/assets/drawio/Thesis-figures.drawio) và [thư mục tham khảo](thesis/references.bib). Hồ sơ xác nhận giới hạn thử lại và thứ tự ghép cặp nằm ở Chương 5 và Phụ lục C của P8. Các thông số chạy, cờ HVN và giới hạn của dữ liệu được đối chiếu thêm với [thiết kế thực nghiệm đã công bố](paper/content/experimental_setup.tex) và [các đối chứng thành phần](outputs/revision/final_baselines_v1/report.md).

## Bảng, hình và bằng chứng số

| Đối tượng đã chỉnh | Nội dung |
| --- | --- |
| Bảng 4.1 | Lược câu lặp ở hai nhánh tham chiếu, giữ đặc trưng dùng để phân biệt cấu hình. |
| Bảng 5.16 | Giới hạn phát biểu về số lần thử theo đúng nghiên cứu, rút gọn chú thích và nêu miền áp dụng của kiểm tra. |
| Hình 3.2 | Chú thích phân biệt số hình trong khóa luận với số hình trong công trình gốc. Ảnh và giấy phép giữ theo bản công bố. |
| Hình 5.2 | Vẽ lại từ các dòng Bảng 5.4. Nửa trái dùng lợi suất trên 45 tài khoản, nửa phải phân loại 306 vị trí mỗi phương pháp. Đếm phản hồi mới bao gồm cả đề xuất trùng neo hoặc bị bác. |
| Hình 5.3 | Vẽ lại hai nhóm chênh lệch và các đầu mút từ bảng contrasts gốc, giữ mốc 0 và cùng thang đo cho hai đối chứng. |
| Thuật toán 1 | Làm rõ kho theo khung và cách diễn giải khóa của từng nhánh. |

Đã so các ô số trong 56 dòng của tám bảng lịch sử với các cột tương ứng của P8, tám dòng Bảng 5.4 với bản chiếu FIN12, và 18 dòng phương pháp–nghiên cứu trong Bảng 5.12–5.13 với ba báo cáo Groq/Luna. Cả ba mã băm khớp hướng dẫn của bản thảo. Kiểm tra độc lập bằng `audit_evidence() == read_results()` đối chiếu cả nguồn, dự báo và sổ tài khoản. Trên 20 trang nguồn draw.io, chỉ trang 5.2 và 5.3 thay đổi. [Ánh xạ P8](evidence/thesis/assets/tables/concise_results.source.json) · [Bản chiếu FIN12](evidence/manuscript_evidence.json) · [Bảng chênh lệch U09](outputs/revision/u09_manuscript_assets_v1/artifacts/supplement/contrasts.csv) · [Nguồn Groq/Luna](thesis/README.md)

### Tính lại điểm Brier ở mục 5.6

Trong [gói U09](evidence/unified_analysis_results.zip), tệp `outputs/unified_integration/u09_analysis_r1/predictions.csv` có SHA-256 `d7d5f9b90d009f3da31de64df067ae9ac4ff72ccd395debf6c7f8ff08aa1da32`, khớp mục `members` của manifest. Lọc `method == "MT_BICL"`, giữ dòng có cả `numeric_probability` và `teacher_probability`. Có 198 dòng và 66 giá trị `point_id` riêng biệt. Trong mỗi nhóm ba lượt, cả nhãn và hai xác suất đều trùng nhau. Lấy một dòng mỗi mã–ngày, mã hóa UP bằng 1 và DOWN bằng 0, rồi lấy trung bình bình phương sai lệch giữa từng xác suất và nhãn.

| Tập tính điểm | Student | Teacher |
| --- | ---: | ---: |
| Tập có dự báo của từng mô hình, theo bản ghi | 0.205811 (258 vị trí) | 0.212024 (198 vị trí) |
| Cùng 66 mã–ngày, trọng số đều, tính lại trong lượt phản biện | 0.214438 | 0.212024 |

Điểm thấp hơn tương ứng với sai số bình phương nhỏ hơn. Khác biệt giữa hai dòng cho thấy việc xếp hạng từ hai mẫu số riêng có thể gây hiểu nhầm. Phép tính trên tập giao là phân tích mô tả hồi cứu. Nó chưa đo hiệu chuẩn theo khoảng xác suất, ý nghĩa thống kê hay tác động riêng của student lên lệnh giao dịch.

## Xác minh nguồn trích dẫn

Các khóa trích dẫn và mục tài liệu tham khảo khớp hai chiều. Đã tra nhan đề qua DOI, kiểm tên tác giả, phiên bản hoặc dải trang ở các nguồn nền tảng có liên quan. Bản thảo dùng QuantAgent v3 theo phiên bản đã ghi nhận. Tài liệu mới thay cho trích dẫn về stationary bootstrap là báo cáo kỹ thuật EFS NSF 370 (1991), đúng loại khối được lấy trong mã `indices()`. [Stanford](https://statistics.stanford.edu/technical-reports/circular-block-resampling-procedure-stationary-data) · [QuantAgent v3](https://arxiv.org/abs/2509.09995v3) · [ViSoBERT tại ACL](https://aclanthology.org/2023.emnlp-main.315/) · [MT-BICL tại PMLR](https://proceedings.mlr.press/v306/zhu26aj.html) · [Mã lấy mẫu và ước lượng](core/unified_analysis/statistics.py)

## Biên dịch và kiểm tra bản giao

| Kiểm tra | Kết quả của lượt này |
| --- | --- |
| XeLaTeX và Biber 2.21 | Bốn lượt XeLaTeX, một lượt Biber. PDF nộp có 65 trang A4, gồm hai bìa, tám trang đầu đánh số La Mã và 55 trang đánh số Ả Rập. SHA-256 `2a4d063b7025cd67dcb68a1c5c41005a577dcbec8e672218f5b0691984b8b0ba`. |
| Tham chiếu và thư mục | 109 nhãn riêng biệt, 52 lần gọi tham chiếu, 27 tài liệu được trích dẫn. PDF có 223 liên kết. Đã kiểm đích trang nội bộ. |
| Nhật ký bản giao | Lượt XeLaTeX cuối và Biber không báo lỗi, thiếu ký tự, trích dẫn hoặc tham chiếu chưa giải quyết, hộp tràn hoặc hộp thiếu. MiKTeX có thông báo môi trường nhắc kiểm tra cập nhật. |
| Đọc bản in | Kết xuất đủ 65 trang bằng Poppler ở 115 dpi. Đã xem các trang theo thứ tự, kiểm tra bìa, mục lục, công thức, số trang, bảng, hình và thư mục. Kiểm tra ở kích thước lớn Bảng 5.4 cùng Hình 5.2 và trang Thuật toán 1. Đã sửa một dòng cuối Chương 6 bị đẩy sang trang riêng trong bản dựng thử. |
| pdfLaTeX, bản tương thích | Biên dịch thành công, 66 trang. Còn 66 cảnh báo `csquotes` về mã khoảng trắng bảng mã T5, một cảnh báo `microtype` thiếu bảng nhô chữ của `T5/lmtt/m/n/12` và 19 cảnh báo nhúng hình PDF 1.7 vào đầu ra mặc định 1.5. |
| Hai phép kiểm nguyên văn cho bản phát hành FIN15 | `project_finalize_manuscript_tables.py --audit --check` báo bảng tiếng Việt `finalize_results.tex` khác bản chiếu tiếng Anh. `thesis_docs/check.py --strict-cutover-targets` dừng ở `tab:component`, nơi bản tiếng Việt trình bày thêm hai đối chứng. Đây là hai kiểm tra chưa đạt theo tiêu chí nguyên văn, đã có ở bản đầu vào. Đối chiếu giá trị sau biên tập đạt như mục trên. |
| Phạm vi kiểm thử | Chỉ sửa tài liệu và hình của bản thảo. Đã kiểm biên dịch, số liệu, nguồn, PDF và liên kết. Unit test, E2E, leakage suite và các lượt gọi LLM nằm ngoài phạm vi kiểm lại lần này. |

Có thể dựng lại bản giao từ gốc checkout chứa thư mục nguồn tiếng Việt.

~~~powershell
py -3.13 -X utf8 scripts/thesis_docs/build.py --engine xelatex --passes 4 --pdf outputs/thesis/thesis.pdf
~~~

Quy ước của kho lưu nguồn khóa luận và PDF dưới dạng tệp cục bộ. Khi chuyển máy, cần sao chép toàn bộ thư mục [thesis](thesis/) và [PDF đã dựng](outputs/thesis/thesis.pdf). Ba báo cáo ghép cặp Groq/Luna cũng là hiện vật cục bộ. Mã ở commit `af172386` và mã băm giúp nhận diện lần chạy. Tính lại các chỉ tiêu này đòi hỏi người tái lập có các tệp tương ứng.

## Những điểm còn mở trước khi nộp

1. **Mẫu áp dụng cho đợt bảo vệ.** Bản thảo theo mẫu hiện có trong workspace, dùng lớp `report`, Latin Modern 12 pt, giãn dòng 1,5 và hai bìa. Hướng dẫn UET công khai có khác biệt về cỡ chữ, giãn dòng, lề và vị trí số trang. Cần tác giả hoặc Viện xác nhận mẫu áp dụng cho ngành, khóa và đợt nộp. Kiểm lại nguyên văn tên đề tài, thông tin người hướng dẫn, khai báo sử dụng AI và chữ ký trên bản nộp. [Mẫu biểu UET](https://uet-test.uet.edu.vn/mau-bieu-ve-trinh-bay-khoa-luan-tot-nghiep-va-tot-nghiep-cho-sinh-vien/)
2. **Giá và tin đúng thời điểm.** Phép lọc theo ngày và mã băm xác nhận nội dung đầu vào đã lưu. Để khẳng định dữ liệu đã có tại từng thời điểm, cần dấu thời gian phát hành, hồ sơ điều chỉnh giá và nhật ký tạo khóa. Bằng chứng hiện có chưa định lượng ảnh hưởng của sai khác lợi suất trong kho ban đầu hoặc của đặc trưng alpha thay đổi khi nối thêm nến.
3. **Khả năng thực thi.** Cần nguồn độc lập về sàn/lịch giao dịch HVN và dữ liệu lệnh để xác minh giá, khối lượng và khả năng khớp. Các cờ ở mười mốc là lý do để đối chiếu lại. Chưa có cơ sở gán một lỗi cụ thể cho lệnh ngày 01/07/2024.
4. **Suy rộng và quy kết.** Kiểm chứng lợi ích trên giai đoạn mới cần lịch lấy mẫu chưa xem trước. Để đo tác dụng riêng của student, cần cố định ngữ cảnh, Fact Anchor và chính sách kiểm tra lợi ích. Tác dụng riêng của việc thay mô hình thị giác hoặc Decision Agent cũng cần thiết kế tách từng thành phần.

## Câu hỏi nên chuẩn bị cho buổi bảo vệ

| Câu hỏi hội đồng có thể đặt | Căn cứ để trả lời |
| --- | --- |
| Thành phần nào thực sự suy luận Bayes? | Đối chiếu v1 dùng tỷ lệ đếm, v2–v4 cập nhật Beta từ hai tập rời nhau, v5 dùng hỗn hợp phân cấp và student xấp xỉ teacher. Xem phương trình ở §3.4–3.5 và Bảng 4.4. |
| Vì sao 2 448 dự báo chỉ cho 45 tài khoản dùng để tính lợi suất? | Hình 5.1 phân biệt 102 cặp mã–ngày, 96 mốc có nhãn và 90 mốc thuộc tài khoản đủ hai chu kỳ. Ba lượt cùng mã–ngày dùng chung quan sát. |
| Vì sao 189 phản hồi v5 chỉ đổi ba hành động? | Trong §5.2, 182 phản hồi trùng neo, bốn đề xuất khác neo bị bác qua kiểm tra lợi ích, ba đề xuất được chấp nhận đều thuộc một mốc. |
| Có thể nói student dự báo tốt hơn teacher từ 0.205811 và 0.212024 không? | Dùng hai hàng của bảng Brier trong báo cáo này. Sau khi thống nhất tập mốc và trọng số, sai số của student là 0.214438. |
| Tại sao có BA cao hơn nhưng tài khoản lại lỗ nhiều hơn? | Bảng 5.5 cho thấy hai nhánh cùng nhận đúng 7/25 mốc UP. Thêm năm mốc DOWN nhận đúng làm BA tăng 3.247 điểm phần trăm. Lợi suất còn phụ thuộc độ lớn lãi/lỗ của từng lệnh và chi phí. |
| Vì sao báo ước lượng điểm mà thiếu dải đồng thời? | Hai lần v3 và Common đổi vai ở mốc VNM triệt tiêu sau khi lấy trung bình lượt. Độ lệch chuẩn bootstrap của một chênh lệch bằng 0 khiến phép chuẩn hóa đồng thời 20 thành phần không xác định. |
| Ghép cặp đã kiểm soát những khác biệt nào giữa hai lần gọi mô hình? | Cố định mã, ngày và báo cáo đầu nguồn trong cùng nghiên cứu. Lịch thực thi thực tế, phiên bản phục vụ và việc thay đồng thời nhiều thành phần khi so Groq/Luna vẫn giới hạn diễn giải. |
| Người khác có thể tái lập đến bước nào? | Có thể tính lại nhãn, chỉ tiêu và số lượt đổi từ các hiện vật tương ứng. Một lần gọi mới còn phụ thuộc dữ liệu, cấu hình và mô hình mà nhà cung cấp phục vụ. |

## Đối chiếu slide bảo vệ và lời thoại

[Bộ slide bảo vệ](Thesis.pptx) có ghi chú diễn giả theo [bản lời thoại mở rộng và hỏi đáp](Thesis-script-va-hoi-dap.docx). Sáu trang đầu theo thứ tự 25 slide, với ví dụ FPT xuyên suốt phần phương pháp và khung thời gian dự kiến 13 phút. Từ trang 7 đến trang 11 có 20 câu hỏi phản biện kèm lời đáp mẫu và dẫn chiếu đến slide, mục hoặc bảng. Phần hỏi đáp dành cho lúc luyện riêng. [Bản lời thoại 10 phút](Thesis-script-10min.docx) là phương án rút gọn. Thời lượng thực tế phụ thuộc vào tốc độ nói và khoảng dừng của tác giả.

| Mức | Vị trí | Vấn đề và chỉnh sửa |
|---|---|---|
| P1 | Slide 5, 14–15 | Làm rõ việc dùng chung báo cáo, tình trạng thiếu điểm tin trong đánh giá bổ sung và ý nghĩa của ba lượt lặp. Nêu lý do hai chỉ tiêu toàn mẫu chưa tính được và phân biệt 96 mốc có nhãn với 90 mốc thuộc 45 tài khoản đủ chu kỳ. |
| P1 | Slide 16–22 | Tách kết quả nghiên cứu thành phần, nghiên cứu ngữ cảnh ban đầu và đánh giá bổ sung. Làm rõ đường đi từ 189 phản hồi mới đến ba lượt đổi tại cùng mốc HVN. Bổ sung điểm Brier của teacher và student trên cùng 66 mốc trong nghiên cứu ban đầu. |
| P2 | Slide 4, 7, 10, 16–19, 22 | Chuẩn hóa tên cấu hình, tên chỉ tiêu và đơn vị. Chỉnh độ rộng cột ngày, thay bốn sơ đồ thu nhỏ trên slide 10 bằng phần so sánh có thể đọc khi chiếu. Giữ tham chiếu đến sơ đồ đầy đủ của khóa luận. |
| P2–P3 | Slide 5, 14, 17, 19 và 21 | Cập nhật Hình 4.1, ảnh Thuật toán 1 ở trang 21 và các biểu đồ 5.3, 5.2 từ bản khóa luận sau biên tập. Trình bày hai ca HVN/MWG cùng kết quả kiểm tra xác suất của nghiên cứu ban đầu. |
| P2 | Toàn bộ lời thoại và ghi chú diễn giả | Rút phần đọc lại bảng, bổ sung câu chuyển giữa ba nghiên cứu và phân bổ lại mốc giờ từ 00:00 đến 10:00. |

Ở lần biên tập bản 10 phút, đã mở và xuất đủ 25 slide bằng PowerPoint và sáu trang lời thoại bằng Word. Đã kiểm tra bố cục bản xuất, thứ tự trình chiếu, nội dung từng mục lời thoại và ghi chú tương ứng. Tám dòng kết quả của slide 18 khớp sáu cột số liệu trong Bảng 5.4 của khóa luận. Lượt biên tập này chỉ thay đổi tài liệu bảo vệ nên không chạy lại hệ thống giao dịch.

Ở lần biên tập mở rộng, đã kiểm tra 11 trang xuất từ Word, đối chiếu lời thoại và mốc giờ với 25 ghi chú diễn giả, đồng thời kiểm tra đủ 20 cặp câu hỏi và trả lời. Mỗi cặp nằm trọn trên cùng một trang. PowerPoint mở được đủ 25 slide. So sánh hai tệp trình chiếu cho thấy các thay đổi chỉ nằm trong 25 phần ghi chú.
