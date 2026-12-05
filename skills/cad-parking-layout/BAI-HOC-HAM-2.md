# Bài học khi dựng khung SPACE cho hầm 2 (DRC607)

Tài liệu này tổng hợp các lỗi đã gặp khi dựng hàng loạt khung `01/02/03 SPACE` trên bản vẽ hầm 2. Đọc trước khi dựng khung cho bất kỳ bản vẽ mới nào để không lặp lại. Toạ độ cụ thể của hầm 2 chỉ là ví dụ, không sao chép sang bản vẽ khác.

## 0. Việc phải làm trước khi vẽ

1. **Xác định vùng làm việc.** Hỏi hoặc tìm khung (polyline màu xanh) giới hạn vùng cần làm. Ở hầm 2 vùng làm việc là hình chữ nhật trên layer `Defpoints` (x −265225..610943, y −141230..142884). Bản vẽ còn có các bản copy đã xong ở phía bên phải và phía trên: **không vẽ, không xoá ở ngoài vùng**.
2. **Lấy được mặt bằng thật.** Công cụ MCP chỉ đọc đối tượng trong Model Space, không đọc được nội dung của xref. Phía đặt ô đỗ xe phải nhìn từ mặt bằng, nên dùng một trong hai cách:
   - Bind xref kiểu **Insert** rồi **Explode** để thấy các đường kẻ ô (nên lưu bản sao DWG trước);
   - hoặc chụp màn hình AutoCAD (computer use), zoom từng vùng ~140000 × 78000 mm. Zoom lớn hơn thì ô quá nhỏ.
3. **Không đoán phía ô đỗ.** Nếu chưa có căn cứ thì để cụm đó lại và hỏi, đừng vẽ theo phỏng đoán rồi sửa nhiều lần.
4. Luôn báo rõ phần nào đã kiểm tra thật (số đèn, vị trí) và phần nào chỉ suy luận (phía ô đỗ).

## 1. Hình học khung (đã kiểm chứng)

Đèn (block `XR-EU-Carpark Barrier…`) nằm ở **cạnh mặt lòng đường** của ô đỗ, mỗi ô một đèn, cách nhau 2500 mm trong một cụm; giữa hai cụm thường 3000–3400 mm. Khung vươn từ đèn vào phía ô đỗ, sâu 5000 mm.

Kích thước local ở góc xoay 0° (mm):

| Block | x local | bề rộng |
| --- | --- | --- |
| 03 SPACE | −30820.88 … −23220.88 | 7600 |
| 02 SPACE | −22620.88 … −17520.88 | 5100 |
| 01 SPACE | −34020.88 … −31420.88 | 2600 |

y local của cả ba: −35346.727 … −30346.727 (sâu 5000). **Điểm chèn nằm rất xa hình học**, nên luôn tính điểm chèn = vị trí đích − (phép xoay × tâm local).

Tâm local: xc = (x0+x1)/2 (03: −27020.88, 02: −20070.88, 01: −32720.88), yc = −32846.727.

- **Hàng đèn ngang (cạnh đèn nằm ngang):** góc xoay 0°. Tâm khung = (trung bình x đèn, y đèn ± 2500): ô đỗ phía dưới đèn thì y đèn − 2500, phía trên thì + 2500. Điểm chèn = (cx − xc, cy − yc).
- **Cột đèn dọc:** góc xoay 90°. Tâm khung = (x đèn ± 2500, trung bình y đèn): ô phía phải thì +2500. Điểm chèn = (cx + yc, cy − xc).
- **Dãy xiên:** góc xoay r bằng góc của dãy đèn. Với r = 60° thì trục sâu (local +y) hướng 150° (tây bắc); với r = 300° thì hướng 30° (đông bắc). Đặt cạnh đèn là cạnh local y = −35346.727, rồi điểm chèn = tâm cạnh đèn − R(r)·(xc, −35346.727). Hầm 2: dãy 60° mở về phía tây bắc, dãy 300° mở về phía đông bắc, các dãy đối xứng nhau.
- Chiều rộng theo số đèn trong cụm: 1 đèn → `01`, 2 đèn → `02`, 3 đèn → `03`. Hai cụm 2 đèn liền nhau không gộp thành 4 đèn; ranh cụm là khoảng cách đèn > 2500.

Đặt khung bằng `cad_draw_entities` (type `block`, layer `E-SEC`) — chạy tốt và nhanh; đặt tối đa ~100 khung mỗi lần. `cad_insert_block` và lệnh `-INSERT` từng trả handle sai hoặc treo AutoCAD, tránh dùng.

## 2. Các lỗi đã gặp và cách tránh

| # | Lỗi | Nguyên nhân | Cách tránh |
| --- | --- | --- | --- |
| 1 | Vẽ khung lan sang bản copy ngoài vùng xanh (467 khung phải xoá) | Không xác định vùng làm việc trước | Hỏi/tìm khung xanh, lọc toạ độ trước khi vẽ; xoá chỉ các handle mình vừa tạo |
| 2 | Khung 01 đứng một mình đặt nằm ngang (xoay 0°) bên cạnh cột đèn dọc | Thuật toán đặt khung 01 theo hướng "chỗ còn trống", không biết ô nằm cạnh đèn | Cụm 1 đèn phải xét cả 4 hướng; có hàng xóm cùng cột thì theo hàng xóm; không rõ thì hỏi |
| 3 | Cột đèn dọc đặt khung bên trái trong khi ô đỗ nằm bên phải (và ngược lại) | Chỉ xét trống/chồng lấn, không có căn cứ phía ô | Chọn phía theo các khung đã duyệt cùng đường đèn; khung đối lưng (cạnh xa trùng cạnh xa của khung khác); đèn của hàng đối diện qua lòng đường |
| 4 | Hàng đèn ngang đặt khung phía trên trong khi hàng xóm đặt phía dưới | Cùng nguyên nhân #3 | Quét các khung cùng y đèn: nếu một khung lên, một khung xuống trên cùng hàng thì có lỗi |
| 5 | Cụm 2 đèn bị chia thành hai khung 01, hoặc khung 01 chỉ trùm 1 trong 2 đèn | Ghép cụm theo khoảng cách sai | Ghép theo quy tắc ở mục 1; sau khi xoá khung nào phải quét lại đèn chưa có khung |
| 6 | Xoá khung sai làm lộ đèn của khung khác (ví dụ khung 01 cũ đang che đèn kế bên) | Khung cũ che cả đèn ngoài ý định | Sau mỗi lần sửa hàng loạt, chạy lại kiểm tra độ phủ |
| 7 | Dãy đèn xiên 60°/300° bị phủ bằng khung xoay 0°/90° | Thuật toán chỉ có hai hướng | Dãy xiên dùng công thức ở mục 1, ghép từng cặp đèn |
| 8 | Kiểm tra "đèn có nằm trong khung" bằng hộp chữ nhật sai với khung xiên | Dùng bbox thẳng | Kiểm tra bằng toạ độ cục bộ của từng khung (xoay điểm về hệ của khung) |
| 9 | Báo "không còn lỗi" khi mới kiểm được số đèn | Kiểm tra số học không nói được phía ô đỗ | Ghi rõ: số đèn đã khớp, nhưng phía ô chỉ được xác nhận khi đối chiếu mặt bằng |
| 10 | Gõ lệnh vào cửa sổ AutoCAD bằng clipboard kích hoạt `PASTECLIP` | Dán qua clipboard | Chạy lệnh bằng `cad_run_command`, không gõ vào AutoCAD; nếu lỡ kích hoạt thì click vào dòng lệnh rồi Esc nhiều lần, không click vào vùng vẽ |

## 3. Quy trình kiểm tra bắt buộc sau khi vẽ

1. Đếm khung theo loại và số đèn trong khung (đèn nằm trên cạnh đèn đúng số lượng: 01=1, 02=2, 03=3). Phải bằng 0 khung lệch số đèn.
2. Tìm đèn chưa có khung (toạ độ cục bộ). Phải bằng 0.
3. Tìm khung chồng nhau (diện tích chồng > 5% khung nhỏ hơn). Phải bằng 0.
4. Tìm hai khung dựa vào cùng một đường đèn nhưng ở hai phía đối nhau, và hai khung cùng hàng đèn nhưng một lên một xuống. Phải bằng 0 hoặc đã được duyệt.
5. Quét hình ảnh (xem mục 0.2): zoom từng cửa sổ ~140000 × 78000 mm, đối chiếu với đường kẻ ô trên mặt bằng. Các chỗ cần nhìn kỹ nhất: khung 01 đứng một mình, cột đèn dọc, dãy xiên và các góc lối đi.
6. Nhắc người dùng Ctrl+S. Không lưu tự động.

## 4. Quan sát đã đối chiếu với mặt bằng hầm 2

- Hai hàng đèn đối nhau thuộc cùng một lối đi thường cách nhau 10400 mm khi hai hàng ô đỗ đứng lưng sát lưng (ô 5000 + tường), hoặc khoảng 6000 mm khi chúng nhìn nhau qua lòng đường.
- Các cột đèn dọc ở lõi (thang, kỹ thuật) thường có ô đỗ nằm ở **một** phía, phía còn lại là lòng đường hoặc phòng kỹ thuật. Phía đúng trong hầm 2 là phía có các khung đã duyệt cùng cột (ví dụ cột x = 263174, 436274, 561674).
- Hai dãy xiên bên trái và bên phải mặt bằng là đối xứng, dùng cùng công thức với góc 60° và 300°.
- Khung 01 đứng một mình thường nằm cạnh phòng kỹ thuật hoặc đầu dãy: cần nhìn ảnh để biết ô nằm ngang hay dọc.
