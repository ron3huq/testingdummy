# RC30 Kit Builder: tự làm áo CLB từ ảnh texture

Công cụ đóng áo vào game **giống hệt cách đã làm áo Juventus**:

- Texture áo, số áo, tên sau lưng và ảnh menu được thêm vào gói áo `pc9303`.
- Định nghĩa áo của CLB (`uniform/team/<mã>/…realUni.bin`) được ghi vào `dt870`.
- Mọi mã băm liên quan được cập nhật y như bản mod phát hành, nên gateway chấp nhận và không chặn đăng nhập.

Công cụ chạy **ngoài game**: trên điện thoại (Termux), máy tính Windows, Mac hoặc Linux. Không cần mạng, không cần GitHub.

## 1. Cài một lần

### Trên điện thoại (Termux)
1. Cài app **Termux** từ F-Droid (bản trên Google Play đã cũ).
2. Mở Termux, gõ lần lượt từng lệnh:
   ```bash
   pkg update
   ```
   ```bash
   pkg install python python-numpy python-pillow
   ```
   ```bash
   termux-setup-storage
   ```
   Lệnh cuối hiện hộp thoại xin quyền bộ nhớ, bấm **Cho phép**.

### Trên máy tính
Cài Python 3 (python.org), rồi chạy:
```bash
pip install numpy pillow
```

## 2. Chuẩn bị

1. Tải bản mod (FULL8-RC30) như mọi lần và giải nén. Bạn sẽ có thư mục `assets` (thư mục chứa `gateway-release`), ví dụ `Download/RC30/assets`.
2. Chép thư mục `kitbuilder` này vào máy, ví dụ `Download/kitbuilder`.
3. Tạo thư mục `kits`, ví dụ `Download/kits`. Mỗi CLB một thư mục con, đặt tên theo **mã CLB**:
   ```
   kits/
     102/            <- Chelsea
       home.png      <- áo nhà
       away.png      <- áo khách (không có thì dùng áo nhà cho cả hai)
       kit.json      <- tuỳ chọn
     101/            <- Arsenal
       home.png
   ```
   Xem mã CLB bằng lệnh (danh sách cũng được ghi ra `kitbuilder/clubs.txt`):
   ```bash
   python ~/storage/downloads/kitbuilder/kitbuild.py --clubs ~/storage/downloads/RC30/assets
   ```

**Ảnh áo:** PNG hoặc JPG vuông, đúng **bố cục texture áo của game** (giống ảnh texture Juventus bạn đã gửi), nên là 1024×1024. Ảnh to hơn hay không vuông sẽ được tự cắt giữa và thu về 1024×1024. Ảnh chụp áo thật **không** dùng được.

**`kit.json` (tuỳ chọn):**
```json
{"numbers": "#ffffff", "shorts": "#1034a6", "socks": "#1034a6", "names": true}
```
- `numbers`: màu số áo và tên sau lưng (mặc định tự chọn đen hoặc trắng cho dễ đọc).
- `shorts`, `socks`: màu quần và tất dùng cho ảnh menu (mặc định lấy từ texture).
- `names`: `false` để ẩn tên sau lưng.

## 3. Build

Trên Termux:
```bash
python ~/storage/downloads/kitbuilder/kitbuild.py ~/storage/downloads/RC30/assets ~/storage/downloads/kits
```
Trên máy tính, thay đường dẫn tương ứng:
```bash
python kitbuild.py D:\RC30\assets D:\kits
```

Mỗi áo mất khoảng 10–20 giây. Khi xong, công cụ in `done: N club(s)`.

Nếu có gì sai, công cụ **dừng và báo lỗi, không ghi tệp hỏng**. Nó đọc lại từng tệp để kiểm tra: texture đủ, mục áo trỏ đúng, các mục gốc của game không đổi.

## 4. Cài vào game
Cài thư mục `assets` (cùng `classes5.dex`) **như khi cài bản mod**, rồi mở game.

Lần mở đầu game tải lại `dt870` và gói áo. Nếu chưa thấy áo mới thì đóng game và mở lại lần nữa.

## Đổi, thêm hoặc xoá áo
- Sửa ảnh, thêm thư mục CLB mới hoặc xoá thư mục CLB trong `kits`, rồi chạy lại lệnh build và cài lại.
- Lần build đầu tiên, công cụ cất bản gốc vào `assets/gateway-release/livedata/kitbuilder-original/`. Mỗi lần build đều làm lại từ bản gốc này, nên áo cũ không bị chồng.
- Xoá hết thư mục CLB trong `kits` rồi build thì mọi áo trở về như gốc.

## Khi có bản mod mới
Giải nén bản mod mới rồi chạy lại lệnh build với thư mục `kits` cũ. Áo của bạn được đóng lại vào bản mới.

## Ghi chú kỹ thuật
- Mỗi CLB nhận một khóa texture riêng (`u6001`, `u6002`, …) không trùng với khóa nào của game hay của bản mod.
- Định nghĩa áo dựng theo mẫu áo 351 (Real Madrid 2017) của bản mod, đúng như áo Juventus.
- Nén texture ETC2, băm CityHash64 và AES của gói được viết bằng Python thuần (`etcnp.py`, `kb_city.py`, `kb_aes.py`), nên không cần cài thêm gì ngoài numpy và Pillow.
