# Sao lưu vĩnh viễn: V19.1, resource v9, FULL8 RC30

Mục tiêu: dù mất repo, mất tài khoản GitHub hay không còn Claude, bạn vẫn tải được 3 thứ này.

**Lưu file hướng dẫn này ra ngoài GitHub** (gửi email cho chính mình, Google Keep, Notes…). Nếu mất repo, bản trong repo cũng mất.

---

## 1. Nên để ở đâu: Internet Archive (archive.org)

- Thư viện số phi lợi nhuận, hoạt động từ năm 1996. Lưu miễn phí, **không xóa file vì lâu không ai tải**.
- Link công khai: ai cũng tải được, không cần đăng nhập.
- Mất tài khoản archive.org thì file vẫn còn và link vẫn chạy.
- Không phụ thuộc GitHub hay Claude.
- Tài khoản: chỉ cần một email.

Tôi không tự tạo tài khoản thay bạn được. Phiên làm việc của tôi cũng bị chặn mạng tới archive.org, nên bạn tự tải lên theo các bước dưới (khoảng 10 phút thao tác, còn lại là chờ upload).

## 2. Tải 3 thứ về máy tính TRƯỚC (link GitHub hiện vẫn chạy)

| Thứ | File | Kích thước | SHA-256 |
|---|---|---|---|
| V19.1 | `73efootball-V19.1.part1.rar` | 1,99 GB | `20e22d678a453cfca5318ca1f43487290c3fe2be7407ac44c179b4061c813d59` |
| V19.1 | `73efootball-V19.1.part2.rar` | 0,28 GB | `6c0d1334d41efb4a7f489b566703498c7a69b011b05efc7f0ea15118a52e0c5d` |
| Resource v9 | `73efootball-recourse-V9+.part1.rar` | 1,99 GB | `166cba355bbe2b5c0ac7486cf2265a425873a5460de1cf981b635b836b16eeb8` |
| Resource v9 | `73efootball-recourse-V9+.part2.rar` | 1,01 GB | `ea3bf1fb08de3adacfbcfe6740df5a237e2c23041cae9d10d0ae849ff7496eb8` |
| FULL8 RC30 (bản mới nhất) | `FULL8-RC30-SINGLEFIX-LITE.zip` | ~0,46 GB | xem ghi chú ở mục 6 |

Link tải (còn chạy khi repo còn):

- https://github.com/ron3huq/testingdummy/releases/download/releasee/73efootball-V19.1.part1.rar
- https://github.com/ron3huq/testingdummy/releases/download/releasee/73efootball-V19.1.part2.rar
- https://github.com/ron3huq/testingdummy/releases/download/releasee/73efootball-recourse-V9%2B.part1.rar
- https://github.com/ron3huq/testingdummy/releases/download/releasee/73efootball-recourse-V9%2B.part2.rar
- https://github.com/ron3huq/testingdummy/releases/download/releasee/FULL8-RC30-SINGLEFIX-LITE.zip

Kiểm tra file tải về có nguyên vẹn không (không bắt buộc): trên Windows mở PowerShell, gõ `Get-FileHash tên-file` rồi so với cột SHA-256.

## 3. Tạo tài khoản archive.org

1. Vào https://archive.org/account/signup
2. Nhập email, mật khẩu, tên hiển thị, rồi xác nhận email.

## 4. Tải lên

Nên dùng máy tính: file lớn, upload trên điện thoại dễ đứt.

1. Vào https://archive.org/upload
2. Kéo thả **cả 5 file** vào một lần (một "item").
3. Điền thông tin:
   - **Page URL / Identifier**: một tên không dấu, không khoảng trắng, ví dụ `my-backup-2026-files`. **Ghi tên này lại**: nó chính là link của bạn.
   - **Title**: tên tùy ý.
   - **Description**: có thể dán bảng SHA-256 ở mục 2.
   - **Collection**: để mặc định (Community texts/software).
   - **License**: để trống.
4. Bấm **Upload and Create Your Item** và chờ đến khi xong. Đừng đóng trình duyệt giữa chừng; khoảng 7 GB, tùy mạng có thể mất vài giờ.
5. Upload xong, archive.org còn xử lý thêm khoảng 30 phút đến vài giờ thì link mới tải được.

## 5. Link vĩnh viễn của bạn

Thay `IDENTIFIER` bằng tên đã đặt ở bước 4:

- Trang chứa cả 3 thứ: `https://archive.org/details/IDENTIFIER`
- Tải từng file: `https://archive.org/download/IDENTIFIER/73efootball-V19.1.part1.rar` (đổi tên file tương ứng)

Lưu 2 link này cùng chỗ với file hướng dẫn (email cho chính mình là chắc nhất).

## 6. FULL8 RC30

- `FULL8-RC30-SINGLEFIX-LITE.zip` là bản đã ghép sẵn: thư mục `assets/` + `classes5.dex` + README.
- Link GitHub ở mục 2 luôn trỏ tới **bản mới nhất**: mỗi lần tôi build bản mới, file được thay ở cùng link. Bên trong có `README-RC30-VI.md`, phần cuối ghi số phiên bản.
- Vì vậy, sau mỗi bản mới bạn muốn giữ, hãy tải về và upload thêm lên archive.org (cùng item, hoặc đổi tên file, ví dụ `FULL8-RC30.82.zip`).
- Cách dùng như mọi lần: chép đè vào APK V19.1, ký bằng khóa cũ, cài đè (không xóa data).

## 7. Thêm một bản dự phòng (khuyên làm)

- Chép 5 file vào USB hoặc ổ cứng ngoài.
- Archive.org là bản online lâu dài, USB là bản offline. Có cả hai thì gần như không thể mất.

## 8. Giải nén

- Cần WinRAR hoặc 7-Zip (Windows), ZArchiver (Android).
- Để các phần `part1` + `part2` cùng một thư mục, rồi chỉ mở `part1`.
