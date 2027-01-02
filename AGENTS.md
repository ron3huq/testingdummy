# 73eFootball Android · hướng dẫn làm việc

Đọc HANDOVER.md trước khi làm

Đây là nguồn quy tắc duy nhất cho phần Android. HANDOVER.md ghi trạng thái và bằng chứng từng phiên.
Người chơi dùng MT Manager để áp mod lên V19.1 với Resource v9, chỉnh cầu thủ, My League và gameplay trong launcher.
Đích bàn giao là ZIP đầy đủ và ZIP cập nhật từ RC30, có kiểm tra toàn vẹn, vào được trận và giữ mùa đang chơi.

## RC35.2 · nhánh codex/rc35

Đọc rc35/README.md để cài, xem đội và thử launcher. Các phần RC34, RC33, RC32 bên dưới ghi quy trình của những bản cũ. Bản mới dùng rc33/package.py và .github/workflows/rc33.yml trên nhánh codex/rc35. Dùng hướng dẫn RC34 tới bước giải nén V19.1, sau đó chạy các lệnh dưới đây trong cùng thư mục và môi trường.

```bash
for part in 1 2; do
  curl -fsSL --retry 4 "$release/73efootball-recourse-V9%2B.part${part}.rar" -o "$work/v9.part${part}.rar"
done
(cd "$work" && unrar e -y v9.part1.rar '*.apk')
unzip -p "$work/73efootball-recourse-V9+.apk" assets/resource-bootstrap/resources.zip > "$work/resources.zip"
python3 -Bu rc33/package.py "$work/FULL8-RC32.7-Gameplay.zip" "$work/out352" "$work/73efootball-V19.1.apk" "$work/resources.zip"
(cd "$work/out352" && sha256sum -c SHA256SUMS)
for tool in preview controls flight; do
  python3 -B "test/rc35_$tool.py" "$work/out352/payload/assets/launcher"
done
python3 -B test/rc35_overlay.py "$work/out352/FULL8-RC35.2.zip" "$work/out352"/RC35.2-over-*.zip "$work/FULL8-RC32.7-Gameplay.zip"
python3 -B test/rc35_gateway.py "$work/73efootball-V19.1.apk" "$work/out352/payload" "$work/FULL8-RC32.7-Gameplay.zip"
```

- rc35/national.py đọc ba tệp gốc trong rc35/kits và chuyển từng mảnh sang ảnh 1024 × 1024. rc33/squads.json giữ số thư mục cố định cho ảnh. Hàm routes gán mã đội thật khi chèn dữ liệu vào myleague_worlds.RETRO của 18 tuyển còn lại. Giữ lựa chọn đã lưu của người dùng. Ví dụ Brazil 45 dùng 737280 và 737281. Bồ Đào Nha dùng 5160 × 16384 = 84541440 và 84541441. Đừng đổi số thư mục để sửa mã trong trận.
- rc35/printing.py tạo lớp in cho bộ tùy chỉnh. rc33/uniforms.py giải mã lại sau đóng gói. Đối chiếu bài thử ở rc33/check.py và ảnh trong textures/index.html. Với ảnh menu dạng _f, ghi rõ mô hình 3D chỉ là ước lượng. Không gán bộ của câu lạc bộ theo tên texture tìm được trong bin.
- rc35/mesh.py đọc lưới và khớp, rc35/view.js vẽ WebGL, rc35/loader.js nạp chuyển động khi chọn, rc35/qa.py kiểm tra gói và dựng ảnh so sánh. Nếu thay lưới, kiểm tra vùng cổ, hai bên tay, đường ráp quần, bắp chân và nhãn in trước sau.
- rc35/mesh.py → Rig.action_groups gom các tham chiếu của 27 nhóm. ID cầu thủ đi qua bảng tra trong rc34/motion.py. Kiểm tra Goal 212 → 0460 và Special 14 → 0401. Không dùng ID clip thay các trường 51–58. Các đoạn 3D là tham khảo khi sửa dáng.
- rc35/view.js chiếu chữ và số lưng trước chuyển động. Trên lưới gốc, printY(z) = (152 − z) × 512 / 48. Tâm tên tại z = 143,75 cho y = 88. Vị trí lớp chữ trong game do rc35/printing.py xử lý riêng theo giới hạn từng ô. Đối chiếu ảnh đứng, chạy và xoay vai khi sửa.
- Các bài thử test/rc35_*.py chạy sau khi dựng. preview kiểm tra một khung mỗi đoạn, controls kiểm tra thao tác trên thẻ thử, flight kiểm tra lưu hệ số, overlay so từng tệp cài đặt khi áp ZIP nhỏ và gateway đọc ghi trên thư mục tạm dùng dữ liệu V19.1.
- rc35/flight.js ghép vào rc30-tune.js khi dựng. Kiểm tra cả rc33/tune_check.py và rc33/ui_check.py qua lệnh đóng gói. Tách kết quả lưu mô phỏng với hiệu quả vật lý trong trận.
- Mốc máy dựng gồm kiểm tra dữ liệu, giao diện, gateway, mã kit chọn mặc định và ZIP. Mốc Android cần ảnh hoặc video thật từ thiết bị, gồm vào trận, bảng thành tích hai đội, tỷ lệ in và mở lại mùa.

## RC34 · nhánh codex/rc34

Đọc rc34/README.md khi cài hoặc thử trên Android. Gói nhỏ RC34 dùng cho RC33 Preview hoặc RC32.7 Gameplay sạch. Gói đầy đủ dùng cho V19.1 với Resource v9. Phần RC33 và RC32 bên dưới ghi quy trình ở các nhánh cũ. Trên nhánh này rc33/package.py và .github/workflows/rc33.yml đã chuyển sang RC34.

- Cần môi trường như phần RC33, thêm unrar và hai phần V19.1 ở Release releasee. Dùng thư mục tạm có đủ chỗ cho các bản sao APK và dữ liệu giải nén. Chạy từ gốc kho.
- Trình dựng áp rc33/changes.patch trước, rc34/changes.patch sau, rồi điền rc34/studio.js và rc34/celebrate.js vào rc30-squad.js. Đối chiếu patch thứ hai với bản RC33 đã dựng. Chỉ sửa nguồn bên trong kho.
- kitbuilder/kitbuild.py và rc30_kitexport.py đồng bộ dt870 ở livedata, bản ui74 và custom-resources/legends-v10. Cả ba phải trùng byte và khớp kits_bundle.json cùng hai manifest. Chạy rc34/runtime_check.py khi thay luồng khởi động.
- rc34/motion.py đọc bảng trong dt220 và khớp của nhân vật chính trong pc0010 của chính APK. Với Goal dùng chỉ số ID trong bảng tra. Với Special khác 0 dùng 342 + ID, ví dụ 342 + 14 = 356. Chỉ số hàng trả về tính từ 1. Mã 0 để mặc định. Không gán cảnh theo tên người hoặc số trùng. Ghi rõ nếu hai mục dùng chung cảnh hoặc thiếu chuyển động.
- rc34/ui_check.py kiểm tra trình xem và hai đường lưu với thẻ mẫu. Mốc hoàn thành trên máy dựng là cả gateway, bộ kiểm tra RC33, kiểm tra RC34 và các ZIP đạt. Mốc trên thiết bị cần vào trận và mở lại save thật trên bản sao. Đối chiếu Goal 212 với docs/rc34/goal212.gif.

```bash
set -eu
work=$(mktemp -d)
python3 -m venv "$work/venv"
source "$work/venv/bin/activate"
python3 -m pip install -r rc33/requirements.txt
if test -x /usr/bin/chromium; then export CHROMIUM=/usr/bin/chromium; else python3 -m playwright install chromium; fi
release=https://github.com/ron3huq/testingdummy/releases/download/releasee
for file in FULL8-RC32.7-Gameplay.zip 73efootball-V19.1.part1.rar 73efootball-V19.1.part2.rar; do
  curl -fsSL --retry 5 "$release/$file" -o "$work/$file"
done
(cd "$work" && unrar e -y 73efootball-V19.1.part1.rar '*.apk')
python3 -Bu rc33/package.py "$work/FULL8-RC32.7-Gameplay.zip" "$work/out" "$work/73efootball-V19.1.apk"
(cd "$work/out" && sha256sum -c SHA256SUMS)
```

## RC33 Preview · nhánh codex/rc33-preview

Phần này áp dụng cho RC33. Các lệnh dựng từ RC26 và RC30 bên dưới dành riêng cho RC32 cũ. RC33 dùng bản FULL8 RC32.7 do chủ dự án tải lên Release. Gói nhỏ của RC33 chỉ cho nền RC32.7 sạch.

- Đọc rc33/README.md trước khi cài. Mã dựng nằm trong rc33/package.py và .github/workflows/rc33.yml. rc33/changes.patch là phần chênh Python và JS so với RC32.7. Bản hoàn chỉnh sau dựng nằm trong out/payload/.
- rc33/squads.json lưu thẻ, đội hình, người thiếu và số bộ áo. rc33/kits.py vẽ atlas và rc33/uniforms.py gọi kitbuilder/kitbuild.py. Thứ tự designs cố định theo số bộ áo. Huy hiệu lấy từ assets/cup-crests/crests.bin của nền. rc33/gallery.py và gallery.html tạo trang xem áo và đội hình tại textures/index.html.
- rc33/check.py thử lịch, thẻ, kết quả và SQLite. rc33/tune_check.py thử ghi và phục hồi trong bộ nhớ mô phỏng. rc33/ui_check.py thử chạm bằng Chromium. rc31/check.py vẫn được chạy để kiểm tra hồi quy.
- Cần Python 3.12 như trên Actions, phông DejaVu Sans Bold, Node.js, GNU patch và curl. Dựng từ thư mục gốc kho trên Linux. Với môi trường đã có thư viện, bỏ bước tạo môi trường ảo và cài gói.

```bash
set -eu
work=$(mktemp -d)
python3 -m venv "$work/venv"
source "$work/venv/bin/activate"
python3 -m pip install -r rc33/requirements.txt
if test -x /usr/bin/chromium; then export CHROMIUM=/usr/bin/chromium; else python3 -m playwright install chromium; fi
curl -fsSL --retry 5 -o "$work/base.zip" https://github.com/ron3huq/testingdummy/releases/download/releasee/FULL8-RC32.7-Gameplay.zip
python3 -B rc33/package.py "$work/base.zip" "$work/out"
(cd "$work/out" && sha256sum -c SHA256SUMS)
echo "$work/out"
```

Khi cập nhật patch, so với tệp gốc trong base.zip, giữ biến RETRO = __RC33_SQUADS__ để trình dựng điền dữ liệu. Không đưa tệp sinh khi chạy vào patch. Công thức tốc độ mới là giá trị gốc × (1 + phần trăm / 100), làm tròn 4 chữ số thập phân. Ví dụ 120 × 1,05 = 126, không nhân chồng. Kiểm tra đủ 6 mẫu mỗi mốc 40 và 99, giữ mốc nhẹ và nửa lực. Lịch mới World Cup 2018 có 2 × 19 vòng, Y17 có 3 × 19 vòng. Không thay lịch của mùa đang chơi.

## Tìm đúng nguồn RC32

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
