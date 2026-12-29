# 73eFootball Android · hướng dẫn làm việc

Đọc HANDOVER.md trước khi làm

Đây là nguồn quy tắc duy nhất cho phần Android. HANDOVER.md ghi trạng thái và bằng chứng từng phiên.
Người chơi dùng MT Manager để áp mod lên V19.1 với Resource v9, chỉnh cầu thủ, My League và gameplay trong launcher.
Đích bàn giao là ZIP đầy đủ và ZIP cập nhật từ RC30, có kiểm tra toàn vẹn, vào được trận và giữ mùa đang chơi.

## Tìm đúng nguồn

- README.md gốc, ios/ và Makefile thuộc luồng khác. Bản Android mới nhất của phiên là RC32 Preview trong rc31/, dù tên tệp vẫn có RC30 hoặc RC31.
- rc30/SAO-LUU-VINH-VIEN.md dùng khi cần tìm bản nền. rc30/README-VI.md mô tả cách áp bản cũ.
- .github/workflows/rc31.yml dựng hai ZIP và SHA256SUMS. rc31/package.py áp rc31/changes.patch, cập nhật manifest, kiểm tra và xuất ZIP nhỏ.
- rc31/changes.patch là nguồn thay đổi tích lũy. Một tệp có thể xuất hiện nhiều lần. Xem kết quả sau khi áp đủ các đoạn theo thứ tự.
- Trong payload/assets/launcher/ có index.html, rc30-tune.js (Gameplay Tuning và Match Settings), rc30-tactics.js (đội và lịch), rc30-squad.js (cầu thủ).
- Trong payload/assets/gateway-release/work/tools/ có rc30_editor.py (cầu nối), rc25_settings.py (cài đặt trận), rc30_tune.py (giá trị), myleague_73.py (kết quả), transfer_editor.py (đội hình), rc30_tactics.py (lịch), myleague_editor_runtime.py (dữ liệu thẻ).
- Đọc rc31/ANALYSIS-VI.md trước khi nghiên cứu engine, kể cả phần RC32 ở cuối. Đọc rc31/README.md trước khi cài trên máy.

## Dựng và kiểm tra từ gốc kho

Linux, Bash, Python 3, Node.js, curl, patch, unzip, zip và GNU coreutils. Kiểm thử UI cần Playwright Python và Chromium ở /usr/bin/chromium.
Ví dụ chuẩn bị trên Debian có quyền cài gói, chưa xác minh trên mọi bản phân phối.

```bash
sudo apt-get install python3 python3-venv nodejs curl patch unzip zip chromium
python3 -m venv /tmp/rc32-env
source /tmp/rc32-env/bin/activate
python3 -m pip install playwright
```

Chạy trong cùng phiên Bash, từ gốc kho. Mỗi lần dựng dùng thư mục tạm mới.

```bash
set -eu
git status --short --branch
git log -1 --oneline
work=$(mktemp -d)
echo "$work"
p="$work/payload"
curl -fL --retry 5 -o "$work/RC26.zip" https://github.com/ron3huq/testingdummy/releases/download/releasee/FULL8-RC26-TRANSFER-RESTORE.zip
echo "9873772a203064b1043f6973153d41e0bc147d74bb1f1e5e893a18bef120245f  $work/RC26.zip" | sha256sum -c
unzip -q "$work/RC26.zip" 'assets/*' classes5.dex -d "$p"
unzip -oq rc30/RC30-DELTA.zip -d "$p"
unzip -oq rc30/RC30-DELTA-2.zip -d "$p"
(cd "$p" && sha256sum --quiet -c "$OLDPWD/rc30/delta.sha256")
python3 -B rc31/package.py "$p"
python3 -B rc31/ui_check.py "$p/assets/launcher"
unzip -tq "$work/RC32-preview-over-RC30.zip"
```

package.py chạy check.py và tune_check.py. ui_check.py chạy riêng. Để đối chiếu sau khi sửa, dùng lại thư mục đã dựng.

```bash
t="$p/assets/gateway-release/work/tools"
python3 -B rc31/check.py "$t"
python3 -B rc31/tune_check.py "$t"
node --check "$p/assets/launcher/rc30-tune.js"
```

Nếu artifact hết hạn, có thể tạo ZIP đầy đủ sau các bước trên. Dùng bản sao riêng để lọc tệp, giữ nguyên payload cho kiểm thử. Hai ZIP và SHA256SUMS nằm trong thư mục in ra bởi echo "$work".

```bash
root="$PWD"
mkdir "$work/full"
cp -a "$p/." "$work/full/"
cp rc31/README.md "$work/full/README-RC32-VI.md"
cp rc30/README-VI.md "$work/full/README-RC30-VI.md"
(cd "$work/full" && xargs -a "$root/rc30/drop.txt" rm -f -- && zip -qr -4 ../FULL8-RC32-preview.zip .)
(cd "$work" && unzip -tq FULL8-RC32-preview.zip && sha256sum FULL8-RC32-preview.zip RC32-preview-over-RC30.zip > SHA256SUMS)
```

## Quy trình thay đổi

1. Đối chiếu commit ở HANDOVER.md. Tái hiện lỗi trên bản dựng sạch, ghi giải, đội, sân nhà/khách, trạng thái save và kết quả mong đợi.
2. Lần theo giao diện → yêu cầu → hàm xử lý → dữ liệu đã lưu → kết quả khi mở lại. Viết ca kiểm thử mô phỏng lỗi.
3. Thử trên bản sao payload. Chuyển thay đổi về rc31/changes.patch bằng diff thống nhất với đường dẫn a/assets/... và b/assets/... để patch -p1 áp được. Dựng lại từ đầu để kiểm tra cả manifest.
4. Khi cần phát hành, dùng .github/workflows/rc31.yml. Bước lọc rc30/drop.txt chỉ áp dụng trong payload sau package.py. ZIP nhỏ chỉ dành cho RC30 c855d53. ZIP FULL8 chứa assets/ và classes5.dex để áp lên V19.1.
5. Sao lưu trước khi thử Android. Theo rc31/README.md, kiểm tra mở launcher, vào trận, kết thúc, xem Goals và mở lại mùa. Ghi phiên bản, thiết bị và kết quả vào HANDOVER.md.

## Quy tắc nghiệp vụ và quyết định

- Launcher dùng tiếng Anh, phần giải thích dưới mục Gameplay Tuning dùng tiếng Việt. Giữ chỉnh trực tiếp, bỏ Quick để tránh hai hệ số chồng nhau. Match Settings bỏ Snow và Blitz Curler toàn đội theo yêu cầu.
- Game Speed giữ chỉ số lưu cũ. Mức mới dùng round((27 + 3 × mức) × 16). Ví dụ +1.5 cho 504 ở chỉ số 9. Đây là mã giá trị, tốc độ thực chưa xác minh.
- Chỉ số cầu thủ cho nhập tới 127. Hiệu quả trên sân ở 127 so với 99 chưa xác minh. Giữ riêng 10 kỹ năng gốc và 10 bổ sung.
- recover_opponent tính phần thiếu theo từng ID hợp lệ bằng max(0, số sự kiện − số đã ghi). Ví dụ đội ghi 2, cùng một người có 2 sự kiện và đã ghi 1 thì bổ sung 1. Bỏ qua nếu tổng vượt tỷ số. Không đoán người ghi bàn.
- Lịch Y17 mới thử 64 thứ tự vòng để giảm chuỗi sân nhà hoặc khách. Giữ lịch mùa đã lưu. Thời tiết áp cho cả vòng.
- Không suy từ tên engine ra công tắc. Chỉ mở chỉnh khi xác định được trường, khoảng giá trị, cách khôi phục và kiểm chứng tác động.

## Giới hạn và lộ trình

- Giữ nguyên hai ZIP delta RC30, delta.sha256 và bản nền khi làm RC32. Không sửa tay manifest sinh tự động, đưa khóa ký hay dữ liệu người chơi vào kho.
- Hỏi trước khi xóa save, đổi khóa ký, thay bản nền, ghi đè bản phát hành hoặc đẩy đè lịch sử Git.
- Giai đoạn 1 kết thúc khi dựng sạch, hai bộ kiểm tra Python, UI và kiểm tra ZIP đều đạt.
- Giai đoạn 2 kết thúc khi có bằng chứng Android cho vào trận, giữ save, tỷ số, đội hình và hiệu quả tốc độ.
- Giai đoạn 3 xét từng cơ chế nâng cao. Hoàn tất từng mục khi thử được mặc định, thay đổi, hoàn tác và không gây lỗi ở trận kế tiếp.
