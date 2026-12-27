# Tên block chuẩn EBS (từ 2026-12-10)

Bản vẽ mới và template dùng tên `EBS-`. Bản vẽ cũ (vd DRC607) và các skill viết trước đó dùng tên cũ: tra bảng này, kiểm tra tên thật bằng `cad_list_blocks` trước khi lọc hay chèn.

| Tên cũ | Tên chuẩn |
|---|---|
| `cmr 2 dtt` | `EBS-CAMERA-02-SPACE` |
| `cmr 3 dtt` | `EBS-CAMERA-03-SPACE` |
| `cmr 6dtt` | `EBS-CAMERA-06-SPACE` |
| `LAYER 2-2` | `EBS-LED-INDOOR-2-LAYER` |
| `LED 3 LAYER` | `EBS-LED-INDOOR-3-LAYER` |
| `MUI TEN HUONG LED` | `EBS-LED-ARROW` |
| `FT-COT LED` | `EBS-LED-OUTDOOR` |
| `KIOSK - LOCATION CAR` | `EBS-KIOSK` |
| `SWITCH 16P` | `EBS-SWITCH-POE-24P` |
| `ODF-4FO` | `EBS-ODF-4FO` |
| `PS 220V 54V 120W` | `EBS-PSU-54V-120W` |
| `01 SPACE` / `02 SPACE` / `03 SPACE` | `EBS-01-SPACE` / `EBS-02-SPACE` / `EBS-03-SPACE` |
| `01 SPACE KT` | `EBS-01-SPACE-KT` |

## Bộ camera và LED dựng theo catalogue (từ 2026-12-25)
Tên mới: `EBS-CAMERA-ITC-02/03/06` (ký hiệu mặt bằng), `EBS-CAMERA-CT-...`, `EBS-LED-TRONG-{1..3}H-...`, `EBS-LED-NGOAI-{1..6}D-...`. Bảng mã gốc, kích thước và các mặt: `skills/cad-device-block/BANG-THIET-BI.md`. Tên ở bảng trên vẫn đúng cho bản vẽ đã làm trước đó; hai bộ có kích thước và điểm chèn khác nhau, không thay lẫn bằng cách đổi tên.

Chưa có tên chuẩn EBS, dùng tên trong bản vẽ: `RACK PLOT` (tủ và vòng 40 m), `TU-RACK-*U` (chi tiết tủ), `PGS - Tuongcom` (bảng LED ngoài trời trên sơ đồ).

Đổi tên định nghĩa block bằng `vla-put-name` (đổi luôn mọi bản chèn). Hỏi chủ dự án bộ tên trước khi đổi.

## Bộ tủ thang máy (từ 2026-12-26)
Tên mới: `EBS-TU-THANG-ACS-<số thang>-<số tầng>-<hình>` (kiểm soát từng thang: `1`, `2`, `3` thang; `16`, `32`, `48` tầng) và `EBS-TU-THANG-VDP-<số tầng>-<hình>` (1 tủ cho cả cụm thang: `16`, `32`, `48` tầng). Hình gồm: `TRUOC`, `TRONG`, `HONG`, `CAT`, `TREN`, `DUOI`, `DAU-DAY` (sơ đồ đấu dây), `CHI-TIET` (nguyên bộ có kích thước). File nguồn cả 12 tủ: `EBS-THU-VIEN-TU-THANG`. Đổi cỡ hoặc đổi hình bằng `DOIDOI`.

## Bộ theo mã hàng (từ 2026-12-27)
`EBS-<loại>-<mã>-<hình>`, loại là `SWITCH`, `CHUONG`, `MAN-HINH`, `RADAR`, `MANG`, `NGUON`; mã bỏ `DH-`, `DHI-`. Hình: `TRUOC`, `SAU`, `HONG`, `NGUON`, `MAT-BANG`, `DAY`, `DAU-DAY`, `CHI-TIET`. Tên switch không có đuôi hình (vd `EBS-SWITCH-S4220-16GT-240`) là bộ cũ, vẫn dùng được.

## Phóng bảng ghi chú cho khớp mặt bằng
Hệ số = tỉ lệ camera trên mặt bằng / tỉ lệ camera trong bảng (CT5: 2.8438 / 1.0136 = 2.806). Phóng toàn bộ đối tượng của bảng quanh một góc, chọn góc sao cho vùng nở ra đang trống.

## Thư viện block và lệnh DOIDOI
Các file DWG `EBS-...` và lệnh `DOIDOI` nằm trong thư mục `00. LIBRARY` ở máy của chủ dự án, **không có trên GitHub**. Máy khác cần dùng thì xin thư mục này; chưa có thì dựng lại theo `skills/cad-device-block/SKILL.md`.
