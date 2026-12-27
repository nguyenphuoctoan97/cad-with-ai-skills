---
name: cad-device-block
description: Quy trình dựng bộ block CAD thiết bị 1:1 (mm) từ catalogue và bản vẽ DIMENSIONS/INSTALLATION của hãng; tách nét PDF vector hoặc dò nét từ ảnh, đặt tên EBS-<loại>-<cỡ>-<mặt>, gom vỏ chung, dựng theo cỡ cho lệnh DOIDOI, kiểm hộp bao và phối hợp 3 AI
---

# Dựng block thiết bị từ catalogue hãng

Dựng bộ block 2D/3D đúng kích thước thật từ tài liệu hãng để dùng cho mặt bằng, chi tiết lắp đặt và thư viện đổi cỡ. Đọc `../QUY-TAC-CHUNG.md` trước. Mã đã dựng nằm ở `BANG-THIET-BI.md`.

## 0. Các bước làm một mã mới
1. Dò `BANG-THIET-BI.md` và danh sách mã của thư viện: có rồi thì dùng lại, cùng vỏ thì dùng chung hình.
2. Tải đủ tài liệu: kích thước, lắp đặt, datasheet, **ảnh các mặt**, và **manual** nếu máy có cầu đấu (mục 1).
3. Lập bảng số đo, mỗi số ghi nguồn: hãng ghi, đo trên bản vẽ, hay ước từ ảnh.
4. Chốt hướng nhìn của từng mặt (mục 4) rồi mới vẽ.
5. Vẽ các mặt, rồi vẽ chân đấu nối (mục 5).
6. Kiểm bằng số và bằng ảnh (mục 8).
7. Mở bản duyệt trên CAD, nêu rõ chỗ chưa chắc. Có "duyệt" mới đưa vào thư viện.

## 1. Tài liệu cần chuẩn bị
- Cần đủ 4 nguồn: bản vẽ **DIMENSIONS**, bản vẽ **INSTALLATION**, **datasheet** và ảnh sản phẩm. Máy có cầu đấu thì cần thêm **manual / quick start guide**.
- Các nguồn nói khác nhau thì chọn theo việc: **kích thước** lấy số ghi trên bản vẽ DIMENSIONS; **cấu hình** (số cổng, công suất, biến thể) lấy datasheet; **chữ in, tên chân, hình dáng** lấy ảnh máy thật khi ảnh đúng mã đang vẽ. Hình minh họa trong manual tin sau cùng. Ghi lại chỗ khác nhau.
- Ảnh sản phẩm thường dùng chung giữa nhiều biến thể (khác mặt ống kính, mặt sau, số dòng hiển thị). Luôn lấy **datasheet** và bản vẽ kích thước làm căn cứ chốt cấu hình; ảnh chỉ dùng đối chiếu hình dáng bề mặt.
- **So mặt trước vừa tách với ảnh sản phẩm trước khi dựng**: tờ kích thước của hãng có khi vẽ máy nằm xoay 90°, hoặc đăng nhầm file của mã khác. Kiểm chiều đứng, camera, nút bấm, số cổng.

### Tra mã Dahua
Có mã hàng Dahua thì tự tìm tài liệu, không chờ gửi file. Chỉ áp dụng cho hàng Dahua; hãng khác tìm ở web hãng đó.
- Tay: vào `https://www.dahuatech.com/global`, tìm mã ở ô tìm kiếm, bấm kết quả, vào mục Download.
- Tự động: `python cong-cu/tim-dahua.py <MÃ> --tai`, tài liệu tải về thư mục con tên mã. Công cụ tự bỏ `DHI-`/`DH-`, tự rút đuôi (web hay ghi `=S2` thay cho `-S2`) và báo mã nằm ở trang nào của PDF (cần `pymupdf`).
- Manual cũng nằm trong mục Download. Tìm chưa thấy thì mở lại mục này, đừng vội kết luận hãng không có. Một manual có thể dùng chung cho nhiều mã, phải chọn đúng hình của mã đang vẽ (số cửa, một chiều hay hai chiều).
- Nhiều mã chỉ có trong trang chung của cả dòng: phải thấy đúng mã trong tài liệu rồi mới dùng số liệu.
- Mở từng file bản vẽ ra xem: tên file kích thước và kiểu lắp có khi bị hãng đặt lẫn nhau.
- Chia việc: Codex đọc bản vẽ kích thước, Antigravity đọc phần chữ, Claude đối chiếu với bản gốc rồi vẽ.

## 2. Tách nét từ PDF vector và bản vẽ ảnh
- **PDF vector**: tách trực tiếp đoạn thẳng, đường cong Bézier (chia đoạn nhỏ) và hình chữ nhật; chú ý trang xoay **90 độ** (nhân tọa độ với ma trận xoay trang `rotation_matrix` trước khi cắt vùng).
- Lọc nét theo khung hình chiếu, bỏ nét trùng, nối các đoạn liền đầu mút thành polyline khép kín/liền mạch và giản lược đỉnh thẳng hàng.
- **Nét tách từ PDF chỉ là số đo để dựng lại, không dùng thẳng làm block.** Nét tách ra hay đứt ở góc bo, chồng nhau và lệch trái phải. Vẽ lại vỏ bằng polyline kín, đối xứng qua tim, góc bo bằng cung; bỏ các nét đôi quá sát. Riêng hình phối cảnh 3D được giữ nét tách.
- **Tính tỉ lệ sang mm**: lấy một kích thước ghi trên hình để tính hệ số quy đổi `mm`, lật trục Y về hệ tọa độ CAD, rồi **kiểm chéo bằng kích thước thứ hai** (ưu tiên phương vuông góc) trước khi dựng.
- **Bản vẽ là ảnh**: dò đường nét biên ngoài và lỗ trong bằng xử lý ảnh, quy đổi về mm theo kích thước danh định và **ghi rõ sai số** (mm).

## 3. Quy tắc cố định
- Mọi block luôn ở tỉ lệ **`1:1`**, đơn vị **`mm`** (`$INSUNITS = 4`, `$MEASUREMENT = 1`), đúng kích thước thật của thiết bị.
- **Ngoại lệ duy nhất: ký hiệu camera trên mặt bằng** (`EBS-CAMERA-ITC-02/03/06`). Thân thật chỉ 120 x 136 nên in ra không thấy; thân được dựng sẵn **gấp 10** (1200 x 1360) ngay trong định nghĩa block, vẫn chèn tỉ lệ `1`. Nét chữ V vẫn dừng đúng vị trí ô đỗ thật. Không dùng ký hiệu này để đo kích thước máy; chi tiết lắp đặt dùng các block `EBS-CAMERA-CT-...` đúng 1:1.
- Thiết bị khác muốn phóng ký hiệu thì hỏi chủ dự án trước.
- **Mọi block camera có tim**: hai nét chấm gạch màu đỏ (màu 1) cắt nhau tại tâm thân, điểm chèn của mặt bằng trùng tim. Vẽ nét chấm gạch bằng đoạn thẳng thật để không phụ thuộc `LTSCALE`.
- **Không** chèn block con có tỉ lệ khác `1`; các phần tử lặp (ô số, mũi tên, lỗ bu-lông) dựng đúng kích thước thật rồi chèn tỉ lệ `1`.

## 4. Phân tách mặt, đặt tên và điểm chèn
- Mỗi mặt là một block riêng: mặt bằng (nhìn trên `TREN`/`MAT-BANG`, nhìn dưới `DUOI`), mặt đứng trước (`TRUOC`), sau (`SAU`), hông (`HONG`), phối cảnh (`3D`) và mặt cắt lắp đặt (`LAP-...`).
- Cách đặt tên: **`EBS-<loại>-<cỡ>-<mặt>`** (bỏ `<cỡ>` với các mặt dùng chung không thay đổi theo cỡ).
- **Điểm chèn thống nhất giữa các mặt** để ghép chi tiết không bị lệch: mặt đứng và mặt cắt lắp đặt đặt gốc tại **giữa cạnh đáy thân/đế** (`0, 0`); mặt bằng nhìn trên và nhìn dưới đặt gốc tại **tâm thân** (`0, 0`).

### Chốt hướng nhìn
- Mặt sau và mặt trong là **ảnh gương trái phải** của nhau. Bản vẽ lỗ treo của hãng có khi là nhìn từ trong tủ, có khi là nhìn từ sau lưng, và thường không ghi.
- Tìm một điểm lệch hẳn một bên (ăng ten, khóa, chỗ nguồn, móc dây) rồi so với ảnh chụp để biết hình đang nhìn từ phía nào.
- Mặt trên: lưng máy nằm phía trên hình, mặt máy phía dưới. Mặt dưới thì ngược lại. Cả hai giữ nguyên trái phải như mặt trước.

## 5. Chân đấu nối
Áp dụng cho bộ điều khiển, tủ báo động, bộ nguồn và mọi máy có cầu đấu.
- Vẽ **từng chân**, ghi **đúng tên in trên máy**, đủ số chân, đúng thứ tự, kèm tên cụm (Door1, Reader1, AUX IN...). Không vẽ dải chân chung chung.
- Tên chân lấy từ manual rồi **đối chiếu ảnh máy thật**. Hai bên khác nhau thì theo máy thật: manual `ASC4204B-S` in `COM1` ở cả 4 cửa, trên máy là `COM1` đến `COM4`.
- Bộ nguồn: đọc tem dán trên máy. `PFM320S-150`: 1 `L`, 2 `N`, 3 tiếp địa, 4-5 `-V`, 6-7 `+V`.
- Chân manual không ghi tên thì để trống và báo lại, không đoán.
- Tính cỡ bo mạch từ hình manual: bước chân thường là **3.81** (cầu đấu nhỏ) hoặc **5.08** (cầu đấu lớn, chân nguồn). Lấy bước chân trên hình suy ra tỉ lệ, rồi kiểm chéo bằng ổ RJ45 (rộng khoảng 16 mm) hoặc khoảng cách lỗ bắt bo.
- Mỗi chân có một vòng tròn để bắt điểm khi đi dây.
- Máy có cầu đấu ở mép ngoài: vẽ chân ngay trên mặt trước và mặt trên / mặt dưới.
- Máy kiểu tủ: thêm mặt `TRONG` (mở nắp, thấy bo mạch trong tủ) và block riêng `BO` (chỉ bo mạch) để dùng cho sơ đồ đấu nối, vì trong tủ chữ rất nhỏ.
- Vị trí bo trong tủ mà hãng không ghi thì suy từ lỗ bắt bo và nói rõ là ước lượng.

## 6. Vỏ dùng chung và dòng sản phẩm theo cỡ
- Phần dùng chung vỏ chỉ dựng **một bộ block chung** cho các mặt giống nhau (hông, trên, 3D, đế); chỉ tách riêng các mặt khác nhau (mặt trước có ống kính hay bịt kín, mặt dưới theo số hướng nhìn).
- Dòng sản phẩm thay đổi theo cỡ (**số chỗ, số hướng, số dòng**) thì dựng bằng **công thức** từ bảng thông số (kích thước vỏ, tâm tai treo, vị trí ô hiển thị, cửa bảo trì) và đưa vào lệnh đổi cỡ **`DOIDOI`** giữ nguyên điểm chèn.

### Tai rack của thiết bị 19 inch (chủ dự án chốt 2026-12-25)
- Mọi thiết bị gắn rack (patch panel, switch, ODF, PDU, UPS, đầu ghi, âm thanh, mâm) dùng chung một kiểu tai: lỗ hình bầu 11.8 x 5.2, bên trong có **dấu cộng 2 nét chạm mép lỗ**, đủ ở mọi góc.
- Bản vẽ của hãng thường bỏ tai rack ra ngoài: máy cao 1U, 2U, 3U vẫn phải vẽ tai theo đúng số U (`NVR5464-EI2` là máy 2U có tai).
- Tâm dấu cộng là điểm bắt khi đặt vào tủ, nên phải **trùng tâm lỗ thanh rack**: hai bên cách nhau 464, cách đáy U 7.3 và 36.7. Tai phải đối xứng gương với tai trái.
- Sửa kiểu tai thì sửa ở hàm dùng chung, rồi tạo lại toàn bộ block, file nguồn `DOIDOI` và bản mẫu; không sửa lẻ từng thiết bị.

## 7. Mặt cắt lắp đặt
- Tách bạch rõ phần hãng ghi và phần giả định trên cùng bản vẽ mặt cắt:
  - **Phần hãng ghi**: kích thước thân máy, tai treo, bích đế, tâm lỗ bu-lông, khoảng hở lắp đặt theo tài liệu INSTALLATION.
  - **Phần giả định**: máng cáp, chiều dài ty ren, bề dày trần, móng bê tông, ống luồn cáp.
- Mọi chi tiết giả định phải nói rõ là **theo thiết kế** (nên tách màu/nét riêng để dễ chỉnh theo từng công trình).

## 8. Kiểm tra trước khi chốt
- **Phóng to soát góc và mép**: mọi đường bao phải kín, không hở, không chồng nét; giao điểm tim phải trùng điểm chèn.
- **Thử trên bản vẽ sạch**: bản vẽ đã có block cùng tên sẽ giữ định nghĩa cũ, chèn lại không thấy bản mới.
- **Đo hộp bao (bounding box)** của từng block theo X, Y rồi so với datasheet; ghi nhận sai số nếu tách từ ảnh.
- **Đếm chân** và đọc lại từng tên chân, so với manual và ảnh máy thật.
- Tìm chữ chồng nhau, chữ hãng còn sót, vật lòi ra khỏi vỏ.
- Kiểm tỉ lệ mọi block và block con bằng **`1`**, đơn vị bản vẽ là **`mm`**.
- Xuất và **xem ảnh từng block** (kiểm đủ nét, đúng chiều mũi tên/chữ, không vỡ hatch, không dính nét thừa từ hình chiếu kế bên).
- **Chèn thử trong CAD**: kiểm khớp điểm chèn khi ghép mặt đứng – hông – mặt cắt, kiểm màu/nét, và thử chạy **`DOIDOI`** qua lại giữa các cỡ.

## 9. Chia việc 3 AI
- **Claude**: đọc tài liệu khó, chốt số đo và hướng nhìn, viết bản yêu cầu, soát hình của AI khác, chuyển sang DWG, sửa thư viện và `DOIDOI`.
- **Codex**: vẽ trọn từng nhóm mã trong thư mục riêng theo bản yêu cầu có sẵn số đo; đo hộp bao, soát chỉ đọc.
- **Anty**: tra cứu web, lập bảng thông số, viết tài liệu. Dán chữ vào câu hỏi vì không tự đọc file được.
- Bản yêu cầu cho AI khác phải ghi: số đo kèm nguồn, hướng nhìn từng mặt, không logo Dahua, vẽ đủ chân đấu nối, cách kiểm.
- Soát lại từng hình bằng ảnh thật. Lỗi đã gặp: Codex hiểu "600 mm" của cổng phân làn là chiều dài cánh, thật ra là bề rộng lối đi (đo trên bản vẽ hãng cánh chỉ nhô 279.5).

## 10. Lỗi thường gặp và cách tránh
- **Quên trang PDF xoay 90 độ**: cắt trượt khung hoặc hình quay sai chiều → luôn áp dụng ma trận xoay trang trước khi quy đổi tọa độ và cắt vùng.
- **Tin ảnh sản phẩm dùng chung**: dựng sai số ống kính hoặc mặt sau → luôn đối chiếu từng biến thể theo datasheet và bản vẽ DIMENSIONS.
- **Tính tỉ lệ từ một cạnh hoặc quên lật trục Y**: hình méo tỉ lệ hoặc ngược trên dưới → luôn kiểm chéo bằng kích thước thứ hai và đảo trục Y khi chuyển sang CAD.
- **Đưa thẳng nét PDF vào block**: nét không liền, nhìn xấu, không có tim → dựng lại bằng đường kín theo mục 2 và 3.
- **Phóng to ký hiệu ngoài ngoại lệ ở mục 3 hoặc chèn block con tỉ lệ khác `1`**: lệch kích thước khi ghép chi tiết → giữ cứng tỉ lệ `1:1`, đơn vị `mm` cho cả block cha và block con.
- **Lệch điểm chèn giữa các mặt**: ghép mặt cắt bị nhảy vị trí hoặc `DOIDOI` làm lệch thiết bị → chốt quy ước gốc tọa độ thống nhất ngay từ đầu.
- **Trộn phần giả định với thông số hãng**: dễ hiểu nhầm kích thước máng cáp, ty treo, móng là tiêu chuẩn hãng → tách nét và ghi chú rõ là *theo thiết kế*.
- **Số nhập vào lệnh đổi cỡ hiểu khác cách gọi của người dùng**: cần gập 2525 từng bị hiểu là tổng dài 2.5 m nên cắt sai nửa trong → số nhập theo đúng cách mã hãng đọc, câu nhắc ghi rõ đang hỏi phần nào.
- **Phần tô đặc bằng HATCH trên thiết bị phải cắt ngắn**: khó dời theo khi đổi chiều dài → dùng `SOLID` hoặc polyline để lệnh dời đỉnh được.
- **Chỉ đọc số liệu mà không xem ảnh và chèn thử**: bỏ sót nét hở, vỡ hatch hoặc mất chi tiết → bắt buộc xem ảnh từng block và chèn thử trên CAD trước khi bàn giao.
- **Vẽ dải chân chung chung, không ghi tên**: không dùng được cho sơ đồ đấu nối, phải làm lại → đọc manual ngay từ đầu, theo mục 5.
- **Lấy hình nhìn từ trong tủ làm mặt sau**: lỗ treo bị ngược trái phải (tủ `ASC2202C-S`) → so điểm lệch với ảnh trước khi vẽ, theo mục 4.
- **Tin hình minh họa trong manual**: nhãn in nhầm, mặt trên và mặt dưới bị đặt lộn → so với ảnh máy thật.
- **Hiểu nhầm con số không ghi rõ của gì** (cánh hay lối đi, thân hay cả tai) → đo lại trên bản vẽ vector rồi mới dùng.
