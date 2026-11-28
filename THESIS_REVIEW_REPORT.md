# Báo cáo phản biện và biên tập khóa luận

**Ngày đối chiếu 28/11/2026.** Bản giao gồm [nguồn LaTeX tiếng Việt](thesis/main.tex) và [PDF toàn văn](outputs/thesis/thesis.pdf). Các số mục, bảng và hình dưới đây theo bản giao.

## Đánh giá của người phản biện

Đóng góp có thể bảo vệ của khóa luận là thiết kế và đánh giá một cơ chế dùng lịch sử đã tất toán để xét lại quyết định mua hoặc giữ tiền mặt. Với cùng cặp mã–ngày và cùng báo cáo đầu nguồn, bản ghi cho phép xác định nhánh nào nhận thêm thông tin, đề xuất nào bị bác và lệnh nào cuối cùng được hạch toán. Đây là bằng chứng trực tiếp cho đóng góp về kiến trúc và phương pháp đánh giá.

Bằng chứng về lợi ích kinh tế hẹp hơn. Trong đánh giá bổ sung, v1–v4 chỉ đổi hành động của Common ở một hoặc hai mã–ngày mỗi phiên bản. Ba lần v5 đổi hành động của Fact Anchor đều thuộc một mã–ngày. Trên 45 tài khoản đủ hai chu kỳ, cả tám cấu hình có lợi suất trung bình âm và đối chứng giữ tiền có lợi suất bằng 0. Bản thảo phân biệt kết quả này với kết quả của nghiên cứu ngữ cảnh ban đầu và với độ nhạy khi thay cấu hình LLM. Các số liệu ủng hộ kết luận về độ phủ và tần suất đổi lệnh. Chúng chưa đủ để khẳng định khả năng sinh lời trên một giai đoạn mới.

## Vấn đề theo mức độ ưu tiên

| Mức | Vị trí cụ thể | Phát hiện và cơ sở | Xử lý trong bản giao |
| --- | --- | --- | --- |
| P0 | `frontmatter/content.tex`, mục 5.2 và câu CH2 ở mục 6.2 | Bản cũ nói một số chênh lệch có phương sai bootstrap bằng 0. Hồ sơ FIN12 ghi đúng một cột có độ lệch chuẩn bằng 0, là lợi suất v3 trừ Common. Hai nhánh đổi vai ở lượt 0 và 2 tại VNM ngày 01/10/2025. | Sửa cả ba vị trí. Chỉ ra vì sao việc lấy trung bình các lượt làm chênh lệch triệt tiêu và vì sao điều đó khiến dải đồng thời cho cả 20 chênh lệch không xác định. |
| P0 | Mục 3.1, 4.1, 5.2 và 5.6 | Quy tắc tạo nhãn, giá lưu trong kho lịch sử và khả năng thực thi là ba vấn đề khác nhau. Có 828/852 lợi suất trong kho tín hiệu ban đầu khác phép tính đối chiếu quá ngưỡng đã nêu. Sáu mốc FIN12 thiếu nhãn thực thi. | Ghi rõ kho và giai đoạn của sai khác. Xác định miền áp dụng của công thức nhãn, phân biệt giá tham chiếu với giá sau chi phí, giải thích hệ quả của việc chỉ xét tài khoản đủ chu kỳ. Tác động của sai khác nguồn giá lên kết quả vẫn chưa được định lượng. |
| P1 | Tóm tắt, mục 1.2–1.3, 5.1–5.2, 6.1–6.2 | Người đọc cần biết đâu là số quan sát thị trường, đâu là số lần ra quyết định trên cùng quan sát. | Đặt 102 mã–ngày, 96 nhãn và 90 mốc của 45 tài khoản cạnh kết quả tương ứng. Tách chỉ tiêu định trước trên toàn mẫu khỏi phân tích phụ. Liên kết năm câu hỏi với đúng đối chứng. |
| P1 | Mục 2.4, 3.4–3.5, 4.6 và 5.1 | Độ sát teacher trên dữ liệu tổng hợp, chất lượng dự báo xác suất thị trường và lợi ích của chính sách là các phép đo khác nhau. Brier và log loss tổng hợp chưa chứng minh hiệu chuẩn theo từng mức xác suất. | Giải thích tiên nghiệm ước lượng từ tập nền, quan hệ giữa thành phần hỗn hợp và tỷ lệ riêng của tác vụ, cùng vai trò của student và teacher. Bổ sung cách đọc Brier khi hai mô hình có mẫu số khác nhau. |
| P1 | Mục 4.1, Thuật toán 1, mục 4.3 và phương trình 4.3 | Mã giả dùng cùng một ký hiệu kho và so ngày tất toán với chỉ số phiên. Liên kết tới định nghĩa bốn đặc trưng đi qua nhãn đặt sau một hình. | Phân biệt ngày giao dịch với chỉ số phiên, giải thích kho theo nhánh. Đặt nhãn tại chính phương trình đặc trưng và dẫn thẳng đến phương trình. |
| P1 | Mục 5.3, 5.5 và CH1, CH5 ở mục 6.2 | BA của hệ thống tăng dù lợi suất thấp hơn QuantAgent. Phép so Groq/Luna còn thay cấu hình thị giác, sinh quyết định và xử lý phản hồi. | Dẫn giải mức tăng 3.247 điểm phần trăm từ năm mốc DOWN nhận đúng thêm trong số 77 mốc DOWN. Giữ kết quả lợi suất và phạm vi thay đổi cấu hình ngay cạnh kết luận. |
| P2 | Hình 4.1 và mục 4.1 | Sơ đồ tổng quan thiếu kênh tin đủ điều kiện dù mô tả hệ thống có Sentiment Agent. Ví dụ FPT xuất hiện trong hai nghiên cứu với trạng thái nhãn khác nhau. | Bổ sung đường tin vào báo cáo chung, tách khỏi đường giá dùng chọn lịch sử. Gắn ca FPT với nghiên cứu ban đầu ngay lần xuất hiện ở Chương 4 và ghi đơn vị giá. |
| P2 | Tóm tắt, danh mục ký hiệu, Chương 1–6, các bảng tại mục 4.1 và 5.2–5.6 | Có hai cách ghi 2.448 và 2,448 cho cùng một số lượng. Tên “My system” xen với “cấu hình gốc”. Một số đoạn dùng từ tiếng Anh khi đã có thuật ngữ Việt. | Dùng khoảng cách mảnh để nhóm hàng nghìn và giữ dấu chấm thập phân trong bảng. Thống nhất nhãn cấu hình gốc, Common, truy vấn, hậu nghiệm và phép lọc tiến trong các đoạn liên quan. Bổ sung từ khóa cho tóm tắt. |
| P2 | `references.bib`, các mục Alpha101, PFN, ViSoBERT, VSD, White, Xie và Sharpe | Trang cuối của Alpha101 khác bản tạp chí. Thiếu một phần họ Pineda Arango. Mục VSD dùng tên mô tả tiếng Anh thay cho nhan đề của thông báo. | Sửa trang, tên và nhan đề theo nguồn. Đồng bộ tên tác giả ViSoBERT với bản ghi ACL, bổ sung hội nghị của Xie, thông tin số phụ trương của Sharpe và ba DOI đã xác minh. Giữ các khóa trích dẫn để bảo toàn liên kết. |
| P3 | `main.tex`, `latex/preamble.tex`, cuối Chương 1–2, Hình 5.2 và danh mục tài liệu | Mục lục thiếu đường tới hai danh sách hình và bảng. Cụm URL dài làm giãn chữ trong thư mục tài liệu. Vị trí của Hình 5.2 trong bản dựng thử khiến biểu đồ dễ bị đọc như một phần của nghiên cứu thành phần. | Bổ sung đường dẫn mục lục, căn trái danh mục tài liệu, dùng ngày ISO. Rút đoạn lặp để tránh trang cuối chương chỉ có vài dòng. Đưa Hình 5.2 đến cạnh lời dẫn về hai mẫu số. |

Các tệp Chương 1–6 nằm trong [thư mục chương](thesis/latex/chapters/). Phần đầu, bảng ghép từ tệp riêng và sơ đồ gốc lần lượt nằm trong [frontmatter](thesis/latex/frontmatter/), [tables](thesis/latex/tables/) và [draw.io](thesis/assets/drawio/Thesis-figures.drawio).

## Bảng, hình và thuật toán

Bản nộp có **23 bảng đánh số, 19 hình đánh số và một thuật toán**. Cả hai phần hình 4.3 được tính chung một số hình. Đã đọc danh mục viết tắt, ký hiệu và kiểm tra đối chiếu số thứ tự với nội dung.

| Đối tượng | Nội dung kiểm tra hoặc thay đổi |
| --- | --- |
| Bảng 2.1 và 4.1–4.6 | Đối chiếu vai trò tác tử, đối chứng, điều kiện thống kê, điều kiện truy xuất và quy tắc đổi lệnh. Sửa nhãn phương pháp ở 4.1 và cách nhóm số đếm ở các bảng cấu hình. |
| Bảng 5.1–5.4 | Đối chiếu lịch, số tài khoản, độ phủ và kiểm tra student. Bảng 5.4 phân nhóm cột lợi suất/BA trên 45 tài khoản và cột đếm trên 306 vị trí. Cột cuối đếm số mã–ngày có đổi. |
| Bảng 5.5–5.11 | Thống nhất tên các đối chứng, Việt hóa hồi quy logistic và ghi rõ công thức tương tác ở Bảng 5.7. Các dòng lịch sử đã chọn và 20 chênh lệch lợi suất/BA được so với bản ánh xạ P8. |
| Bảng 5.12–5.16 | Kiểm tra chiều Groq sang Luna và độ chính xác làm tròn. Làm rõ số lượt đổi có gồm mốc thiếu nhãn, thứ tự hai số lệnh bị chặn và phạm vi của kho giá ở bảng kiểm chứng. |
| Hình 3.1–3.3, 4.2–4.12 | Kiểm tra trục phiên, cách lọc trạng thái, điều kiện truy xuất, hai đầu ra teacher/student và hướng kiểm phân vị. Ảnh của Zhu và cộng sự có nguồn và giấy phép ở chú thích. Hai ảnh FPT giữ dữ liệu nến gốc và lớp đánh dấu để đối chiếu báo cáo thị giác. |
| Hình 4.1 | Sửa trang sơ đồ trong nguồn draw.io và tái tạo PDF vector. Đã so cấu trúc 20 trang draw.io trước và sau, chỉ trang 4.1 thay đổi. |
| Hình 5.1–5.4 | Tinh chỉnh chú thích 5.1 và 5.2. Hình 5.2 nêu mẫu số riêng của từng nửa. Đối chiếu thang lợi suất, mốc 0, dải mô tả và phân rã các trường hợp v5 với bảng, mã tạo hình và hồ sơ. |
| Thuật toán 1 | Giữ thứ tự dùng chung báo cáo, ra quyết định theo lượt và ghép nhãn sau bước chốt. Làm rõ điều kiện ngày tất toán và nguồn lịch sử của từng nhánh. |

## Đối chiếu nguồn và khả năng tái lập

- Hàm `compute_round_trip_net_return` trong [mã hạch toán](core/backtest_engine.py) cho ca FPT lợi suất ròng khoảng −0.264732% với hai giá tham chiếu 48 180 và 48 390 đồng. Mục 3.1 làm tròn thành −0.265%. Đánh giá bổ sung giữ dự báo tại mốc này nhưng ghi thiếu nhãn do sự kiện doanh nghiệp.
- Đối chiếu phép tính teacher với [mã hỗn hợp Beta–Bernoulli](core/mt_bicl_teacher.py), phép gộp tài khoản và BA với [mã thống kê ghép cặp](core/unified_analysis/statistics.py), rồi kiểm cách chọn mẫu với [mã đánh giá FIN12](scripts/fin12_evaluation.py). BA gộp các mốc hợp lệ trong từng lượt trước khi lấy trung bình ba lượt. Hai chu kỳ của tài khoản được ghép theo lãi kép.
- Hàm `audit_evidence()` cho kết quả bằng `read_results()`. Hàm kiểm hash và cấu trúc bản ghi nguồn, 102 prompt compact, ma trận phân loại thành phần và bản chiếu FIN12. Đã so riêng các ô số trong tám dòng bảng 5.4 với kết quả đó, gồm lợi suất, BA, phản hồi mới, kế thừa, lượt đổi và số mốc đổi. [Mã đối chiếu](scripts/project_finalize_manuscript_tables.py) · [Bản chiếu đã khóa](evidence/manuscript_evidence.json)
- Đã so 56 dòng đang trình bày của tám bảng lịch sử với các cột tương ứng trong [bản ánh xạ P8](evidence/thesis/assets/tables/concise_results.source.json), gồm cả hai đối chứng hồi quy logistic và CASH ở Bảng 5.5. Sáu phụ lục A–F của bản lịch sử nằm trong [gói P8](evidence/thesis/archive/p8-source.zip). Bản nộp hiện hành dùng sáu chương và dẫn người đọc đến kho bằng chứng.
- Ba báo cáo Groq/Luna khớp ba SHA-256 trong [hướng dẫn nguồn khóa luận](thesis/README.md). Đã đối chiếu các cặp lợi suất/BA và số lượt đổi của 18 dòng phương pháp–nghiên cứu được trình bày. Tổng số vị trí đổi trong hai nghiên cứu BICL là 488 và 435. Hồ sơ này gắn với nhánh đánh giá Luna tại commit `af172386`.
- SHA-256 của [bản chiếu số liệu](evidence/manuscript_evidence.json) là `3bdfe52bec74e9c5ded71e4265f3d285d3b22855ec27e734b1071817d5cb2118`. SHA-256 của biên nhận trong [gói FIN12](evidence/fin12_audit.zip) là `d304f01ca78f3eef6666f14a6e39df60dd6dda4af3a8095c1a490ff9ec831c31`.
- Hai phép so nguyên văn dành cho bản công bố tiếng Anh đã báo khác ngay trên bản tiếng Việt trước khi sửa. `project_finalize_manuscript_tables.py --audit --check` dừng tại `finalize_results.tex`. `thesis_docs/check.py --strict-cutover-targets` dừng tại `tab:component`. Hai trạng thái này được ghi riêng với phép đối chiếu giá trị số đã đạt. Chạy công cụ chiếu ở chế độ ghi có thể thay bảng tiếng Việt bằng bản tiếng Anh.
- Kiểm cặp tiêu đề–DOI cho 15 DOI vốn có qua bản ghi đăng ký hoặc dịch vụ DOI. Đối chiếu thêm phiên bản bản thảo, thông tin hội nghị, thẻ mô hình và văn bản nguồn cho các mục liên quan. Các nguồn trực tiếp cho các sửa đổi thư mục gồm [Alpha101](https://doi.org/10.1002/wilm.10525), [PFN](https://arxiv.org/abs/2112.10510v7), [ViSoBERT](https://aclanthology.org/2023.emnlp-main.315/), [Xie và cộng sự](https://arxiv.org/abs/2111.02080v6), [White](https://doi.org/10.1111/1468-0262.00152), [Sharpe](https://doi.org/10.1086/294846) và [thông báo VSD ngày 19/08/2022](https://vsdc.vn/vi/ad/152750). Nguồn khung lý thuyết đa nhiệm và nguồn hình 3.2 là [bài báo PMLR](https://proceedings.mlr.press/v306/zhu26aj.html).

## Kiểm tra bản giao

Hai bìa ghi “KHÓA LUẬN TỐT NGHIỆP ĐẠI HỌC HỆ CHÍNH QUY” và “Ngành: Trí tuệ nhân tạo”. Phần Tóm tắt được rút gọn, giữ kết quả chính và năm từ khóa. Lời cảm ơn nêu rõ hơn sự hỗ trợ của giảng viên hướng dẫn, nhà trường, gia đình và bạn bè. Đã dựng lại bằng XeLaTeX và kiểm tra trực quan hai trang vừa sửa. Phép so ảnh kết xuất xác nhận 63 trang còn lại giống bản đã kiểm tra ở lượt trước.

- **Bản PDF giao nộp.** XeLaTeX chạy bốn lượt và Biber 2.21 chạy một lượt. PDF có 65 trang A4, gồm hai bìa, tám trang đầu đánh số La Mã và 55 trang từ Chương 1 đến hết tài liệu tham khảo. SHA-256 là `8f99947b203149a7784cdeae51dda151550ca4010fb252f37c3043f28b8019e2`. Có thể biên dịch từ gốc kho bằng lệnh dưới đây.
- **Kết quả kiểm tra.** Đã kết xuất từng trang bằng Poppler ở 115 dpi, đọc lại công thức, bảng, hình và kiểm tra các trang chuyển mục, trang cuối chương, đầu trang và chân trang. PDF có 223 liên kết. Đã kiểm tra 109 nhãn duy nhất, 51 lần gọi tham chiếu và sự tương ứng của cả 27 tài liệu trích dẫn với danh mục. Nhật ký XeLaTeX lượt cuối và Biber không có lỗi, cảnh báo tràn/thiếu hộp, thiếu ký tự, tham chiếu hoặc trích dẫn chưa xác định.
- **Thông báo môi trường.** MiKTeX nhắc rằng máy chưa kiểm tra cập nhật. Thông báo xuất hiện ở đầu ra công cụ. Các lượt biên dịch bản giao đã kết thúc thành công.
- **Kiểm tra tương thích pdfLaTeX trong lượt rà soát toàn văn.** Bản dựng phụ kết thúc thành công và có 66 trang do khác cách dàn chữ. Nhật ký cuối có 66 cảnh báo `csquotes` về mã khoảng trắng của T5, một cảnh báo `microtype` thiếu bảng nhô chữ cho `T5/lmtt/m/n/12` và 19 cảnh báo về việc nhúng hình PDF 1.7 vào đầu ra PDF 1.5. Bản XeLaTeX giao kèm không phát sinh các cảnh báo này.
- **Phạm vi kiểm thử.** Các thay đổi thuộc nguồn khóa luận và tài liệu. Đã kiểm tra kết quả biên dịch, mã băm, trích dẫn, bằng chứng và ô số. Không chạy lại unit test, E2E, leakage suite hay gọi LLM. Hai phép so nguyên văn có kết quả khác bản tiếng Anh như ghi ở mục trước.

~~~powershell
py -3.13 -X utf8 scripts/thesis_docs/build.py --engine xelatex --passes 4 --pdf outputs/thesis/thesis.pdf
~~~

## Những việc cần tác giả xác minh trước khi nộp

1. **Mẫu áp dụng cho ngành và khóa học.** Bản giao giữ lớp `report`, A4, Latin Modern 12 pt, giãn dòng 1,5, hai bìa và kiểu trích dẫn đánh số của workspace. Hướng dẫn UET công khai cho chương trình chuẩn/CLC ghi cỡ chữ thân bài 13 pt, giãn dòng 1,3, lề trên/dưới/trái/phải 2,5/3/3/2 cm và số trang ở giữa chân trang. Mẫu công khai còn có cách sắp xếp thư mục theo ngôn ngữ và tác giả, cùng yêu cầu tiếng Anh riêng cho CLC. Cần xác nhận với Viện hoặc giảng viên hướng dẫn văn bản nào áp dụng cho đợt bảo vệ này. Khác biệt hình thức còn mở cho đến khi có xác nhận. [Hướng dẫn do UET công bố](https://uet-test.uet.edu.vn/mau-bieu-ve-trinh-bay-khoa-luan-tot-nghiep-va-tot-nghiep-cho-sinh-vien/)
2. **Bìa và cam đoan.** Tác giả kiểm tra nguyên văn tên đề tài theo quyết định giao đề tài, thông tin người hướng dẫn, năm bảo vệ, khai báo sử dụng công cụ AI và ký bản nộp theo hướng dẫn của Viện.
3. **Dữ liệu đúng thời điểm.** Nếu muốn khẳng định nguồn giá hay tin đã sẵn có tại từng thời điểm lịch sử, cần có bằng chứng phát hành của nhà cung cấp. Kho ban đầu còn thiếu nhật ký tạo khóa. Bản thảo giữ cả kết quả chẩn đoán alpha thay đổi khi nối thêm nến. Chưa có thí nghiệm cô lập ảnh hưởng của hiện tượng này lên lợi suất.
4. **Suy rộng và hiệu quả riêng của student.** Việc diễn giải trên toàn thị trường, xác nhận hiệu chuẩn theo từng mức xác suất, hoặc tách tác dụng của student khỏi Fact Anchor và cổng lợi ích cần dữ liệu hoặc thí nghiệm bổ sung. Chín mã và sáu khung đã xem xét trước chưa đáp ứng các mục tiêu đó.

## Câu hỏi có thể gặp khi bảo vệ

| Câu hỏi | Bằng chứng nên dùng để trả lời |
| --- | --- |
| Phần nào thực sự dùng suy luận Bayes? | Mục 3.4–3.5 và Bảng 4.4. V1 báo tỷ lệ thực nghiệm. V2–v4 dùng hậu nghiệm Beta. V5 dùng hỗn hợp theo tác vụ và student xấp xỉ xác suất teacher. |
| Vì sao có 2 448 vị trí mà chỉ báo lợi suất trên 45 tài khoản? | Hình 5.1 và Bảng 5.4. Phân biệt 102 cặp mã–ngày với số phương pháp và số lượt. Sáu mốc thiếu nhãn khiến sáu tài khoản thiếu một chu kỳ. |
| Phương pháp nào thực sự thay đổi quyết định? | Mục 5.2. So số phản hồi mới với số hành động đổi, rồi gộp các lượt cùng mã–ngày. Dùng VNM cho v3 và HVN cho v5 để minh họa. |
| Vì sao vẫn có thể báo ước lượng điểm khi thiếu dải bất định? | Công thức ở mục 5.1 và ca VNM ở mục 5.2. Ước lượng điểm xác định trên tập đủ chu kỳ. Phép chuẩn hóa đồng thời chia cho độ lệch chuẩn bằng 0 ở một thành phần. |
| Tăng BA có tạo ra lợi nhuận không? | Bảng 5.5. Hai hệ thống cùng nhận đúng 7/25 mốc UP. Hệ thống đề xuất tránh thêm năm lần mua sai. BA chỉ đếm theo lớp, còn lợi suất phụ thuộc cả quy mô lãi lỗ và chi phí. |
| Khóa dữ liệu theo ngày đã đủ để loại rò rỉ chưa? | Mục 3.6 và 5.6. Đối chiếu ngày kết thúc, thời điểm tất toán và phép thử nối thêm dữ liệu. Giải thích riêng điều kiện sẵn có của nguồn và bất biến của đặc trưng. |
| Có thể quy mức giảm lỗ với Luna cho Decision Agent hoặc student không? | Mục 5.5, Bảng 5.12–5.13. Phép thử thay đồng thời đường thị giác và quyết định. Muốn cô lập một thành phần phải cố định đầu vào, chính sách còn lại và các mốc đánh giá. |
| Người khác tái lập được đến bước nào? | Phân biệt tính lại chỉ tiêu từ bản ghi với gọi lại mô hình từ xa. SHA-256 xác định tệp đã dùng. Lượt chạy mới còn phụ thuộc dữ liệu và mô hình mà nhà cung cấp phục vụ. |
