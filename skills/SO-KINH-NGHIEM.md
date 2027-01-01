# Sổ kinh nghiệm (Claude, Codex, Antigravity đọc trước khi nhận việc)

Mỗi dòng là một lỗi đã xảy ra thật. Đọc hết, làm theo cột **Lần sau**, nộp bài kèm phần tự kiểm ở mục 6.
Quy tắc đã chốt nằm ở `QUY-TAC-CHUNG.md`. File này ghi **lỗi và cách tránh**.

## 1. Hình khối
| Đã sai | Lần sau |
|---|---|
| Vẽ phỏng bằng vài hình chữ nhật trong khi hãng có bản vẽ PDF vector. Bị chê "như học sinh lớp 1" | Tải bản vẽ kích thước và bản vẽ cổng của hãng, lấy thẳng nét vector, chia tỉ lệ theo số hãng ghi |
| Dò viền tự động từ ảnh, nét răng cưa, chữ thành cục | Ảnh chỉ để đo. Dựng lại bằng đoạn thẳng, cung, tròn, rồi chồng lên ảnh, lệch tối đa 1 mm |
| Hình trên sai chiều sâu vì dùng nhầm chiều cao làm tỉ lệ | Mỗi hình chiếu tự kiểm: bề rộng và chiều sâu đo trên DXF phải bằng số ghi trên đường kích thước |
| Lấy nhầm số trên bản vẽ hãng (bề rộng thành chiều sâu) | Đối chiếu từng số với bảng thông số. Lệch thì ghi chú cả hai số |
| Nét nhỏ và nét bao cùng màu, nhìn thành mảng trắng | Nét bao và khối lớn màu 7, chi tiết nhỏ màu 8 |
| Còn sót logo hãng, kể cả biểu tượng nhỏ trên tay nắm khay ổ cứng | Phóng to **mọi** mặt, kể cả mặt trên và mặt sau, bỏ hết logo và tên hãng. Giữ mã gốc và chữ in cạnh cổng, chân |
| Sót đầu mũi tên, đường gióng của bản vẽ hãng | Xem ảnh phóng to từng hình sau khi cắt |
| Vẽ camera nghiêng bằng cách xoay nguyên nhóm đường, khớp hở và lòi nét | Cắt đường tại đường tròn tâm khớp: phần đế đứng yên, phần đầu xoay quanh tâm, bỏ nét khuất, thêm cung khép khớp; phóng to khớp để soát |

## 2. Sơ đồ đấu dây
| Đã sai | Lần sau |
|---|---|
| Chỉ có ô ghi tên chân, không có dây, không có thiết bị đầu kia | Máy ở giữa. Mỗi chân có dây màu, tên dây, đầu kia là thiết bị thật có tên cổng |
| Sơ đồ bé tí trong góc tờ | Sơ đồ chiếm khoảng nửa bề ngang tờ, chữ đọc được khi xem cả tờ |
| Dùng một sơ đồ cho cả dòng máy | Đấu theo **đúng từng mã**. LED ngoài trời mỗi dòng (mỗi hầm) là 1 CAT6 |
| Vẽ lẫn giải pháp PON và PoE của camera bãi xe | Tách hai giải pháp. PON ở đây là nguồn đi theo cáp mạng nối tầng, không phải cáp quang. PoE: mã có đuôi `-POE` |
| Cho LED dùng PoE | LED dùng 100-240 VAC. PoE chỉ cho camera PoE |
| Vẽ camera cắm vào đầu ghi không có cổng PoE | Mã có cổng PoE thì camera cắm thẳng. Mã không có thì camera qua switch |
| Bỏ sót cổng (USB mặt trước), bỏ sót chức năng chân (P, CTRL) | Đếm cổng theo bảng thông số. Tên chân lạ thì tra **sổ tay**, đừng dừng ở tờ thông số |
| Bốn chân T+ T− R+ R− ghi RS-485 cho cả dòng, trong khi 6 mã EI2 hãng ghi RS-422 | Tra mục cổng nối tiếp của **từng mã** rồi mới đặt tên chuẩn |
| Rơ-le chỉ ghi "tải" và "đầu còn lại"; đầu báo 4 dây thiếu dây C về GND | Vẽ thành vòng kín: nguồn (+) vào C, NO ra tải, tải (−) về nguồn (−). Đầu báo có tiếp điểm riêng thì đủ 4 dây |
| Nhầm mát tín hiệu với tiếp địa PE | Ghi rõ GND là mát tín hiệu, PE là tiếp địa nguồn |
| Đưa hình thi công (khoan trần, bắt vít) vào phần đấu dây | Không vẽ thao tác hiện trường. Phần lắp đặt chỉ gồm kích thước gá, lỗ bắt vít, tai rack, khoảng hở |
| Dây kéo xéo, hở đầu, đi xuyên chữ | Dây đi ngang và dọc, chạm đúng chân hai đầu, không cắt qua chữ |
| Camera một cổng RJ45 mà vẽ cả switch và đầu ghi cắm vào camera, thành hai cổng | Đầu ghi nối vào switch. Camera chỉ có đúng số cổng máy thật |

## 3. Chữ, kích thước, bố cục
| Đã sai | Lần sau |
|---|---|
| Chữ chồng chữ, nét cắt qua chữ, chữ tràn khung | Chạy bộ tự kiểm chữ. Báo 0 lỗi vẫn phải mở ảnh xem |
| Mũi chỉ dừng lơ lửng dưới cổng | Đầu mũi chỉ chạm đúng cổng. Hai cổng thì hai mũi |
| Hình phóng to tách một hàng chân thành hai hàng mà không ghi | Ghi rõ trên tiêu đề và ghi chú nửa trái, nửa phải |
| Chép điểm mũi chỉ từ bản vẽ hãng rồi để máy tự dò cổng gần nhất. Bộ kiểm chữ báo 0 lỗi nhưng nhãn báo động lại chỉ vào USB | In mặt sau lên lưới 10 mm, đọc tọa độ từng cổng, ghi thành bảng. Mỗi kiểu mặt sau mở ảnh dò đủ từng mũi |
| Chỗ trống lớn, hình trên tờ rời rạc | Hai cột cao gần bằng nhau, khoảng cách đều |
| Ghi đè chữ lên đường kích thước, số ghi khác số đo | 1:1, mm, tối đa một số lẻ. Số đo trên DXF bằng số ghi |

## 4. Số liệu
| Đã sai | Lần sau |
|---|---|
| Suy thông số từ mã khác cùng dòng | Mỗi mã đọc đúng tài liệu của mã đó. Không có thì ghi "hãng không ghi" |
| Suy cỡ U từ bề rộng máy, 15 mã 1.5U bị ghi 2U | Lấy cỡ U ở mục thông tin đặt hàng của tờ thông số |
| Ghi "minh hoạ, cần đối chiếu" để né việc tra | Tra tới cùng: trang mã, tờ thông số, sổ tay, hướng dẫn nhanh. Vẫn thiếu thì báo rõ thiếu gì |
| Hai tài liệu của hãng khác nhau mà lặng lẽ chọn một | Dựng theo bản vẽ kích thước, ghi cả hai số trong ghi chú |
| Tin bài của AI khác vì nó báo "đã kiểm" | AI khác kiểm chéo độc lập, không cho xem đáp án trước |
| Bóc thông số xong chỉ đối chiếu các mục đã có sẵn trong mẫu, sót mục lạ | Người soát tự tách số từ tờ hãng, không dùng file số liệu của người vẽ |

## 5. Cách làm việc
| Đã sai | Lần sau |
|---|---|
| Quên chia việc, một AI ôm hết | Chia ngay lượt đầu. Codex: dựng hình, đọc nhãn trên bản vẽ. Antigravity: bóc thông số, viết mô tả, soát chữ, kiểm chéo. Claude: gom đủ tài liệu, ra đề, soát từng tờ, đưa lên CAD |
| Chỉ xem ảnh ghép thu nhỏ rồi trình duyệt | Mở **từng tờ** ở cỡ đọc được trước khi trình |
| Làm số lượng lớn rồi mới phát hiện sai cả loạt | Vẽ mẫu 3 đến 5 mã khác kiểu, soát kỹ, sửa xong mới chạy cả loạt |
| Chủ dự án chê một mã, chỉ sửa đúng mã đó | Rà hết các mã cùng kiểu lỗi |
| Sửa xong không nhìn lại chỗ khác bị ảnh hưởng | Sửa bộ vẽ chung thì vẽ lại và soát lại mọi mã dùng nó |
| Sửa bộ vẽ xong chạy cả loạt ngay, hỏng hàng loạt | Thử lại đủ mỗi kiểu máy một mã rồi mới chạy cả loạt |
| Giao Antigravity chạy lệnh nên bị chặn, ra bài rỗng | Dán tài liệu vào đề, ghi rõ không dùng công cụ |
| Nạp block mới vào thư viện và ribbon mà quên khai `DOIDOI`, người dùng bấm vào block thì lệnh không nhận | Nạp xong phải khai `dd:bang`, `dd:pk-ma` trong `doidoi.lsp`, rồi kiểm mọi file hình đều được lệnh nhận ra |
| Chạy thử lệnh có hỏi đáp ngay trên CAD người dùng đang mở, lệnh treo chờ nhập, CAD giật | Báo trước khi thử. Thử bằng gọi hàm trực tiếp, không để lệnh đứng chờ nhập |
| Lệnh chuyển cửa sổ CAD bị từ chối mà đoạn thử gửi kèm vẫn chạy, rơi vào cửa sổ của người dùng | Chuyển cửa sổ xong, đọc kết quả rồi mới gửi lệnh tiếp. Mã thử luôn tự kiểm tên bản vẽ ở dòng đầu |
| Ghép tên với thiết bị bằng khoảng cách từ tâm chữ, nhãn dài nằm sát block vẫn bị coi là lạc | Đo từ mép khung chữ tới mép khung block; ca thử phải có nhãn dài và nhãn xoay |
| Kiểm bảng TABLE bằng cách đọc giá trị ô, báo đúng hết, nhưng chữ dính vạch và vỡ dấu tiếng Việt | Bảng, chữ tạo bằng mã phải chụp ảnh xem. Lề ô đặt bằng `HorizontalCellMargin`, không đặt qua `Borders.Margin` |

## 6. Tự kiểm trước khi nộp (ghi kết quả vào báo cáo)
Mục nào đề không cấp file hay ảnh thì ghi "chưa có file để kiểm", không đánh dấu đạt.
1. Kích thước đo trên DXF bằng số hãng ghi, đủ ba chiều.
2. Đủ mặt mà hãng có công bố. Mặt hãng không có thì ghi chú.
3. Số chân và số cổng trên hình bằng số trong bảng thông số.
4. Mỗi dây có hai đầu, tên dây, tên chân đúng chữ in trên máy.
5. Không có logo, chữ chồng, nét cắt chữ, mũi chỉ lơ lửng.
6. Đã mở ảnh cả tờ và ảnh phóng to từng hình.
7. Không có giá, mã đã đổi, tên khách hàng, tên dự án, đường dẫn máy.
8. Chỗ chưa chắc ghi dưới mục `HỎI CLAUDE`, không đoán.

## 7. Cách ghi thêm
Chủ dự án chê hoặc AI soát ra lỗi: Claude thêm một dòng vào đúng bảng **trong ngày**, viết ngắn, có cách tránh. Lỗi trùng thì sửa dòng cũ. Không ghi giá, tên dự án, tên người.
