---
name: cad-schematic-layout
description: Vẽ sơ đồ nguyên lý từng tủ rack bãi xe (PARKING LOT nn) bằng cách sao chép tủ mẫu, đổi số CAT6, số switch và tên thiết bị, xếp cột đều trong khung; làm sau khi đã đặt tên thiết bị
---

# Sơ đồ nguyên lý tủ rack bãi xe

Làm sau `cad-device-naming`. Mỗi tủ một cụm sơ đồ, xếp thành một cột đều trong khung của chủ dự án.

## 1. Đọc tủ mẫu trước khi vẽ
- Chủ dự án vẽ mẫu tủ đầu tiên và chọn nó: đọc bằng cad_get_selection, rồi quét thêm vùng quanh đó (bảng chú thích bên cạnh KHÔNG thuộc cụm tủ).
- Thành phần một cụm: khung tủ, `LOCAL RACK 6U-D600`, `PARKING LOT nn`, switch, ODF, nhãn số switch (`1x`/`2x`), nhãn `nnX CAT6 UTP`, `3C x 2.5mm2`, nhóm camera (ITC đầu, `xN`, ITC cuối), nhóm LED (LED đầu, `xN`, LED cuối), kiosk, LED ngoài trời.
- Chủ dự án thường chỉnh tay vài tủ sau khi xem. Tủ đã chỉnh là mẫu mới: một mẫu cho tủ không kiosk, một mẫu cho tủ có kiosk, một mẫu cho tủ có LED ngoài trời. Trước khi nhân tiếp phải đọc lại mẫu, không dùng bản copy cũ.

## 2. Quy tắc số liệu (chủ dự án)
- `nnX CAT6 UTP` = tổng thiết bị PoE của tủ: camera + LED + kiosk + LED ngoài trời (suy từ mẫu: 21 + 3 + 1 = 25).
- Switch 24 cổng: CAT6 lớn hơn 24 thì `2x`, từ 24 trở xuống thì `1x`. Không được giữ nguyên `2x` của tủ mẫu.
- Số đếm lấy từ nhãn tên thiết bị `PLxx-...` đang có trong bản vẽ, đếm lại nếu thiết bị đã đổi.
- Nhóm camera và LED chỉ ghi số đầu, `xN`, số cuối. LED từ 10 trở lên viết hai chữ số bình thường.
- Tủ 2 kiosk: một biểu tượng, hai dòng chữ KIOSK-01 và KIOSK-02.
- Tủ không có LED và kiosk: bỏ nhóm LED, nhánh dây và dây nguồn, cắt đường cáp tại camera cuối; báo chủ dự án xác nhận.
- LED ngoài trời dùng khối bảng `P` (block `PGS - Tuongcom`, có B1, B2) và đúng một nhãn `PLxx-LEDOUT-01`. Không thêm nhãn LEDOUT chồng lên chữ kiosk.

## 3. Bố trí
- Một cột, cùng X, bước Y đều bằng khoảng cách hai tủ mẫu chủ dự án đã xếp (DRC607: 2734 mm; dự án khác phải đo lại).
- Nhiều hầm: mỗi hầm một khung đặt cạnh nhau, tủ đầu ngang hàng nhau.
- Kiểm tra khối rộng nhất (LED ngoài trời) có thò ra ngoài khung không.

## 4. Kỹ thuật
- Sao chép bằng `vla-copy` + `vla-move` theo danh sách handle của tủ mẫu, rồi đổi chữ theo mẫu `wcmatch` (không theo handle).
- Lọc đối tượng đã xóa trước khi copy: `handent` vẫn trả về đối tượng đã erase, `vla-copy` lỗi `unknown name: Copy` và bỏ dở giữa chừng. Thử `vla-get-layer` trong `vl-catch-all-apply`.
- Không xóa theo dải handle rộng: dễ xóa nhầm đối tượng người dùng vừa thêm. Ghi lại handle mới tạo của từng tủ để sửa sau.
- `ssget "C"` có thể bỏ sót đối tượng; quét bằng `ssget "X"` rồi lọc theo khung bao.
- Sau khi chạy: đếm lại `PARKING LOT` (mỗi tủ đúng một), đọc lại nhãn CAT6 và số switch, so vị trí ngang của nhãn ITC đầu giữa các tủ. Nói rõ nếu chưa xem hình và nhờ chủ dự án xem.
- Nhắc Ctrl+S.
