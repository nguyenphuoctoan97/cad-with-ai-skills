# Chia việc cho Claude, Codex và Anty

**Bắt đầu dự án nào cũng đọc hết file này trước, rồi mới nhận việc.**

Câu dán cho AI khi mở dự án mới:

> Đọc `<đường dẫn tới file này>` trước, làm theo đúng cách chia việc trong đó.

Muốn AI tự đọc mỗi lần, thêm câu trên vào `CLAUDE.md` và `AGENTS.md` ở thư mục gốc của dự án.

Claude Code chạy lệnh trong Git Bash trên Windows. Máy phải cài và đăng nhập sẵn hai công cụ `codex` và `agy`.

## 1. Ai làm gì

| Vai | Việc nên giao | Không giao |
|---|---|---|
| **Chủ dự án** | Ra yêu cầu, duyệt kết quả | |
| **Claude** (quản lý) | Đọc hiểu yêu cầu, lên kế hoạch, viết đề, chạy thử thật, nghiệm thu, báo cáo | Viết mã dài, đọc tài liệu dài |
| **Codex** (viết mã) | Viết và sửa mã trong một thư mục riêng, tự biên dịch, tự kiểm | Việc chỉ cần đọc hoặc viết chữ |
| **Anty** (đọc và soát) | Soát mã, soạn ca thử, đối chiếu tài liệu, viết hướng dẫn, viết đoạn mã ngắn | Việc cần chạy lệnh hoặc mở nhiều file |

Thứ tự ưu tiên khi giao để đỡ tốn token: **Anty > Codex > Claude**.
Claude chỉ tự sửa lỗi một, hai dòng. Lỗi lớn hơn thì viết đề trả lại Codex.

## 2. Quy trình một việc

1. Claude đọc yêu cầu, chia thành các phần **không đụng chung file**.
2. Mỗi phần một thư mục, trong đó có `de.md` và bản sao các file cần dùng.
3. Giao ngay Codex và Anty chạy nền, song song.
4. Trong lúc chờ, Claude chuẩn bị dữ liệu thử và soát phần nộp trước.
5. Claude **chạy thử thật** từng phần. Báo cáo "đạt" của Codex hay Anty chưa phải bằng chứng.
6. Có lỗi thì viết đề vá, ghi rõ: làm gì, ra gì, đúng phải ra gì.
7. Đạt hết mới sao lưu bản cũ, cài bản mới, rồi báo cáo.

Ví dụ thư mục:

```
tam/ten-viec/
  a/     de.md, file nguồn, BAO-CAO.md    (Codex 1)
  b/     de.md, file nguồn, BAO-CAO.md    (Codex 2)
  anty/  de.md, ket-qua.md                (Anty)
  thu/   dữ liệu chạy thử                 (Claude)
```

## 3. Gọi Codex

Đứng trong thư mục của phần việc:

```bash
cd tam/ten-viec/a
(nohup codex exec --skip-git-repo-check -s workspace-write -C "$(pwd -W)" - < de.md > codex.log 2>&1 &)
```

- `-s workspace-write`: Codex chỉ ghi được trong thư mục đó.
- `-C "$(pwd -W)"`: thư mục làm việc, dạng đường dẫn Windows.
- `- < de.md`: đọc đề từ file, khỏi lo dấu nháy.

Chờ xong, chạy lệnh này ở chế độ nền:

```bash
for i in $(seq 1 180); do [ -s BAO-CAO.md ] && break; sleep 10; done
[ -s BAO-CAO.md ] && cat BAO-CAO.md || { echo "CHUA XONG SAU 30 PHUT"; tail -20 codex.log; }
```

Trong đề phải dặn Codex ghi `BAO-CAO.md` **sau cùng**, vì file này là dấu hiệu đã xong. Khi vá lại trong thư mục cũ thì đổi tên báo cáo cũ trước, không thì vòng chờ tưởng đã xong.

## 4. Gọi Anty

```bash
cd tam/ten-viec/anty
(nohup agy -p "$(cat de.md)" > ket-qua.md 2> log &)
```

- Chạy kiểu này Anty không xin phép được nên **không chạy lệnh và không đọc được file ngoài thư mục**. Dán thẳng mã hoặc tài liệu cần đọc vào đề.
- Trong đề ghi rõ: "Không dùng công cụ. Trả lời thẳng bằng văn bản."
- Đề tối đa khoảng 32.000 ký tự, do giới hạn dòng lệnh của Windows. Dài hơn thì chia làm nhiều đề.
- Thường mất 5 đến 10 phút. Nếu `ket-qua.md` trống thì xem `log`, rút gọn đề rồi giao lại.
- Không dùng `--dangerously-skip-permissions`.

## 5. Mẫu đề cho Codex

```markdown
# Đề A: <tên việc>

## Bối cảnh
<Phần mềm, phiên bản, ngôn ngữ. File nào là mẫu, file nào chỉ đọc.>

## Cần làm
1. <Hàm hoặc file>: <đầu vào>, <kết quả>, <trường hợp đặc biệt>.
2. ...

## Không được
- Sửa file ngoài thư mục này.
- <Điều cấm riêng của dự án.>

## Tự kiểm
- <Lệnh biên dịch hoặc kiểm tra>, phải đạt.

## Nộp
Ghi BAO-CAO.md sau cùng, ngắn gọn: đã làm gì, đã kiểm gì, CHƯA kiểm gì, mục HỎI CLAUDE.
```

## 6. Mẫu đề cho Anty

```markdown
Không dùng công cụ. Trả lời thẳng bằng văn bản, tiếng Việt.

Soát đoạn mã dưới đây, tìm lỗi thật. Mỗi lỗi ghi: vị trí, dữ liệu gây lỗi,
kết quả sai, kết quả đúng, cách sửa. Không chắc thì ghi "chưa chắc".
Không khen, không góp ý về phong cách.

Sau đó soạn 3 ca thử cho mỗi hàm, có số liệu cụ thể và kết quả mong đợi.

--- MÃ ---
<dán mã vào đây>
```

## 7. Quy tắc giữ an toàn

- Một file chỉ một AI sửa tại một thời điểm.
- Codex và Anty không làm trên bản gốc. Claude chép kết quả vào sau khi đã thử.
- Sao lưu trước khi ghi đè. Thử trên bản sao, không thử trên file dự án.
- Tối đa 2 đến 3 phiên Codex cùng lúc, chạy nhiều hơn tụt hạn mức rất nhanh.
- Codex còn khoảng 5% hạn mức thì dừng, chuyển việc cho Anty.
- Không đưa mật khẩu, giá, tên khách hàng vào đề.
- Anty có thể nói sai. Điểm nào quan trọng thì chạy thử để biết.
- Lỗi đã gặp thì ghi vào một file sổ kinh nghiệm và dán phần liên quan vào đề lần sau.

## 8. Báo cáo cho chủ dự án

Ngắn, dễ hiểu, gồm:

1. Xong chưa, chủ dự án cần làm gì tiếp.
2. Bảng ai làm gì, đạt hay phải sửa.
3. Cái gì **chưa thử** hoặc chưa chắc.

## 9. Các điều chủ dự án đã dặn

- **Phân cấp:** chủ dự án là sếp, ra lệnh và duyệt. Claude là quản lý. Codex là nhân viên cấp 1. Anty là nhân viên cấp 2.
- **Giao ngay từ đầu.** Nhận lệnh là chia và giao liền, kể cả phần việc còn lại, không đợi nhắc. Claude không ôm việc.
- **Không ai ngồi không.** Ai xong trước thì nhận bớt phần chưa làm, hoặc làm trước khâu sau. Cắt phạm vi rõ trước khi nhận để không làm trùng.
- **Canh token từng bạn.** Lệnh gọn, ít in ra màn hình. Claude gần hết thì dừng gọn ở chỗ dễ làm tiếp, đợi hồi rồi làm cho xong.
- **Không đoán.** Codex, Anty chỗ nào chưa hiểu thì ghi vào mục `HỎI CLAUDE`. Claude phải trả lời hết các câu đó. Chỉ hỏi chủ dự án khi thật sự cần họ quyết.
- **Claude hỗ trợ các bạn.** Đưa đủ dữ liệu vào đề. Bạn nào kẹt thì gỡ rồi giao lại, nói rõ chỗ phải sửa.
- **Claude chịu trách nhiệm kết quả cuối** và là người duy nhất báo cáo.
- **Làm đúng và đủ, không làm ẩu.** Không tin câu "đã kiểm đạt", phải tự xem kết quả thật: chạy thử, xem ảnh, so số.
- **Lệnh mới nhất thay lệnh cũ** khi hai lệnh khác nhau.
- **Báo cáo** bằng tiếng Việt, ngắn, từ dễ hiểu, có bảng ai làm gì.
- **Ghi sổ kinh nghiệm:** lỗi bị chê hoặc soát ra thì ghi ngay trong ngày vào `SO-KINH-NGHIEM.md` của dự án, lần giao sau dán kèm vào đề.

## 10. Giao tiếp cho phiên Codex cũ

Khi cần đổi phạm vi hoặc vá tiếp mà vẫn giữ ngữ cảnh, vào đúng thư mục phần việc rồi chạy:

```bash
codex exec resume <mã phiên> - < de-va.md
```

Mã phiên nằm ở đầu `codex.log`. Việc mới hẳn thì mở phiên mới cho nhẹ token.

## 11. Bản gốc và bản sao lưu

- **Bản gốc:** file này trong repo CAD WITH AI. Chỉ sửa ở đây.
- **Bản sao lưu:** thư mục dùng chung trên máy chủ dự án, để dạy các repo khác. Repo khác chỉ đọc, không sửa.

Khi chủ dự án nói "lưu" hay "update" về cách dạy, cách chia việc cho các AI:

1. Sửa bản gốc, thêm một dòng vào nhật ký bên dưới.
2. Chép đè sang bản sao lưu, kèm một bản có ngày giờ trong thư mục con `sao-luu`. Không xóa bản cũ.
3. So hai bản phải giống hệt nhau.
4. Báo lại đã thêm gì.

Đang ở repo khác mà có quy tắc mới thì ghi lại và báo chủ dự án, để cập nhật vào bản gốc.

| Ngày | Thay đổi |
|---|---|
| 2027-01-02 | Tạo file; thêm điều chủ dự án dặn, cách giao tiếp phiên Codex, quy tắc bản gốc và sao lưu |
