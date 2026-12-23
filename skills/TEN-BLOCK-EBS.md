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

Chưa có tên chuẩn EBS, dùng tên trong bản vẽ: `RACK PLOT` (tủ và vòng 40 m), `TU-RACK-*U` (chi tiết tủ), `PGS - Tuongcom` (bảng LED ngoài trời trên sơ đồ).

Đổi tên định nghĩa block bằng `vla-put-name` (đổi luôn mọi bản chèn). Hỏi chủ dự án bộ tên trước khi đổi.

## Phóng bảng ghi chú cho khớp mặt bằng
Hệ số = tỉ lệ camera trên mặt bằng / tỉ lệ camera trong bảng (CT5: 2.8438 / 1.0136 = 2.806). Phóng toàn bộ đối tượng của bảng quanh một góc, chọn góc sao cho vùng nở ra đang trống.
