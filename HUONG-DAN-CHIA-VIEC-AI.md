# Chia việc cho Claude, Codex và Anty

Cách dùng: chép file này vào thư mục gốc của repo mới. Thêm vào `CLAUDE.md` và `AGENTS.md` một dòng:

> Đọc `HUONG-DAN-CHIA-VIEC-AI.md` trước khi nhận việc.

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
