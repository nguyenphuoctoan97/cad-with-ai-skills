---
name: cad-boc-khoi-luong
description: Cách đếm block, đo dây, đối chiếu tên thiết bị trên mặt bằng AutoCAD và xuất Excel. Đọc khi bóc khối lượng, đếm lại sau khi sửa bản vẽ hoặc sửa công cụ DEMTON.
---

# Bóc khối lượng trên mặt bằng

## 1. Chọn nút trên thẻ TOOL - TENDER - TÒN

| Nút | Lệnh | Dùng khi nào |
|---|---|---|
| Đếm all | `DEMTONALL` | Gộp block, dây và chữ vào một bảng, đối chiếu chữ với block. |
| Đếm block | `DEMTONBLOCK` | Kiểm số thiết bị theo từng loại. |
| Đo dây | `DEMTONDAY` | Chọn layer để đo dây, máng, thang cáp. |
| Đếm text | `DEMTONTEXT` | Đếm chữ theo mẫu và đối chiếu với block. |
| Đếm lại bảng | `DEMTONLAI` | Cập nhật các bảng DEMTON trên trang hiện hành. |

Gõ lệnh gộp `DEMTON` để tự chọn phần cần bóc. Với bốn nút đầu, quét vùng rồi Enter, bấm điểm đặt bảng.
Khi hỏi điểm đặt, gõ từ khóa cần dùng trong số các lựa chọn đang hiện.
- `Ten` gom theo tên gốc block động. `Hienthi` tách từng trạng thái hiển thị.
- `thUoctinh` tách theo nội dung tag. Chọn tag phân loại, tránh tag số thứ tự.
- `chuaMa` lấy hoặc bỏ block chưa có mã. `Block` bật/tắt block. `teXt` bật/tắt chữ.
- `Dodai` chọn layer đo. `tRung` bật/tắt trừ nét đè. `haOhut` nhập phần trăm hao hụt.
- `Kiemtra` đối chiếu chữ với block. `Caochu` đổi chiều cao chữ. `Excel` xuất sổ thay cho đặt bảng.

## 2. Bóc một mặt bằng

1. Dọn vùng quét. Chỉ lấy một mặt bằng, chừa bảng chú dẫn, sơ đồ nguyên lý và bảng thống kê ra ngoài.
   Enter ngay khi hỏi chọn sẽ lấy cả trang hiện hành. Kiểm tra layer cần tính đã bật và rã đông.
   Công cụ bỏ qua layer tắt hoặc đóng băng, xref và block lồng.
2. **Đếm block** trước. So từng loại với ký hiệu trên mặt bằng. Bật `chuaMa` để rà phần chưa có mã.
3. **Đo dây** cùng vùng. Chọn nét mẫu từng layer, kiểm đơn vị, hệ số và phần trùng theo mục 3.
4. **Đếm text** cùng vùng. Đọc dòng lệnh theo mục 4. Muốn xem từng chỗ sai, chọn `Kiemtra` rồi `Co`
   khi được hỏi. Enter sang chỗ kế, `Thoat` để dừng.
5. Sửa trên mặt bằng. Bấm **Đếm lại bảng**, xem từng dòng thay đổi. Chọn lại vùng nếu bảng cũ chọn lẻ
   hoặc công cụ không xác nhận được vùng. Muốn cập nhật một bảng, gõ `DEMTON` rồi chọn bảng cũ.
6. Chạy **Đếm all** trên vùng đã sửa, rà lại layer dây và các tùy chọn, chọn `Excel` lúc hỏi điểm đặt.
   So trang **Khối lượng** với các bảng vừa kiểm. Sổ có thêm trang **Đối chiếu** khi đã đối chiếu.

## 3. Đo dây và máng

- **Đếm all** chỉ tự lấy layer có nét khớp mẫu đã khai trong `boc-dai.txt`. Thiếu layer thì dùng `Dodai`.
- **Đo dây** cho chọn một nét mẫu mỗi layer. Enter ở bước này lấy mọi layer có nét trong vùng, dễ lẫn tường.
  Layer chưa khai vẫn đo được khi chọn riêng, lấy tên layer làm mô tả.
- Mỗi dòng `boc-dai.txt` có 5 cột theo thứ tự `mẫu layer | mã | mô tả | hệ | hệ số`.
  Mã trống vẫn giữ đủ dấu ngăn. `*` thay chuỗi bất kỳ. Lấy dòng khớp đầu tiên, đặt mẫu cụ thể lên trước.
- Bản vẽ mm tự đổi ra mét. `1,246.9` là 1 246 mét 9 đề-xi-mét.
- Xem cảnh báo trùng theo layer. Chỉ bật `tRung` khi nét đè là phần vẽ thừa. Kiểm tra lại `haOhut` (0–100%)
  vì lệnh nhớ mức lần trước. Trừ phần trùng nếu bật, đổi ra mét, nhân hệ số rồi nhân (1 + hao hụt/100).
- Máng một nét tim dùng `1`. Các dòng máng hiện khai `1`. Máng vẽ hai nét mép phải đổi dòng khớp sang `0.5`.
  Ví dụ tổng hai mép 200 m, hao hụt 10% thì tính 200 × 0.5 × 1.1 = 110 m.
- Cộng riêng trục đứng và đoạn thả chưa vẽ. Một nét đại diện nhiều sợi thì nhân chiều dài đoạn đó với số sợi.

## 4. Ghép chữ với block và đọc kết quả

1. Đếm `TEXT`, từng dòng có nội dung của `MTEXT` và attribute hiện, bỏ attribute hằng.
   Chữ không có chữ cái vẫn vào bảng đếm nhưng không tham gia đối chiếu.
2. Bỏ khoảng trắng thừa, chuyển sang chữ hoa, thay mỗi cụm chữ số bằng một dấu `#`.
   Ví dụ `PL01-ITC-07` thành `PL#-ITC-#`.
3. Đo từ mép khung bao chữ tới mép khung bao block. Hai khung chạm hoặc chồng nhau thì khoảng cách bằng 0.
   Chỉ xét trong ngưỡng lớn hơn giữa 6 lần chiều cao chữ và 2 lần cạnh dài khung bao block.
   Attribute chỉ xét block cha, không bị giới hạn bởi ngưỡng này.
4. Mỗi chữ bỏ một phiếu cho loại block gần nhất nếu tìm được. Bằng khoảng cách mép thì xét tâm chữ tới khung block.
   Phải quá nửa **tổng số chữ của mẫu** cùng chọn một loại. Không đủ phiếu thì chỉ báo số chữ, chưa gắn loại block.
5. Các mẫu cùng loại có thể gộp nếu các tập block nhận phiếu không giao nhau. Trong từng nhóm, ghép 1-1,
   ưu tiên attribute với block cha rồi đến cặp gần nhất. Ghi lại chữ lạc và block thiếu chữ.
6. Xét riêng từng mẫu. Có ít nhất 3 chữ và số tên khác nhau không quá nửa số chữ thì coi là ghi chú lặp:
   không gộp với mẫu tên thật, chỉ in số chữ và số block để tham khảo, không kết luận KHỚP hay LỆCH. Các mẫu còn lại kiểm tên trùng và số đuôi bị thiếu giữa dãy cùng tiền tố.

| Dòng lệnh | Cách đọc |
|---|---|
| KHỚP | Hai tổng bằng nhau, không phát hiện lỗi ghép hoặc lỗi tên đang xét. Vẫn so đầu và cuối dãy. |
| LỆCH | Hai tổng khác nhau. Xem số chữ và số block để biết bên nào nhiều hơn và chênh bao nhiêu. |
| CẦN KIỂM | Hai tổng bằng nhau nhưng có tên trùng, số nhảy cóc, chữ lạc hoặc block thiếu chữ. |

## 5. Chỗ dễ sai

- Mất cả chữ lẫn block cuối dãy vẫn có thể **KHỚP**. So số cuối với danh sách thiết bị dự kiến.
- Gõ chữ `O` thay số `0` làm tách mẫu. Rà cả mẫu ít chữ hoặc không gắn được block.
- Copy chồng block nhìn như một thiết bị. Kiểm số đối tượng tại chỗ trước khi bỏ bản thừa.
- Quét dính chú dẫn hay sơ đồ nguyên lý làm đếm hai lần. Quét lại riêng mặt bằng.
- Block bị phá khối còn hình nhưng mất lượt đếm. Kiểm loại đối tượng và khôi phục đúng block.
- Tráo tên hai thiết bị cạnh nhau vẫn có thể đủ số. Dò từng tên theo vị trí và tuyến dây.

## 6. Khi AI sửa công cụ

- Thử trên bản sao, kiểm đúng tên DWG trước khi chạy. Không để lệnh chờ nhập trên bản đang làm việc.
- Nút ribbon gửi lệnh bất đồng bộ. Thử từng nút một, chờ lệnh kết thúc và kiểm kết quả rồi mới bấm nút kế.
- Trong `DemTon.cs`, thử nhãn dài có mép sát block nhưng tâm ở xa. Đo từ tâm dễ bỏ sót hoặc ghép nhầm.
  Thử thêm trường hợp đúng nửa số phiếu, tên lặp và hai chữ cùng gần một block.
- Ghi chú lặp như `H=3M` nằm cạnh block chưa có tên không được gộp với mẫu tên, nếu gộp sẽ che mất block thiếu tên.
- Đọc đúng số trong ô vẫn có thể sót chữ dính vạch hoặc vỡ dấu tiếng Việt. Đặt lề bằng `HorizontalCellMargin`,
  tránh `Borders.Margin`. Bảng tạo bằng mã phải chụp ảnh xem cả bảng rồi phóng to kiểm từng dòng.
