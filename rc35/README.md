# FULL8 RC35 · bản xem trước Android

Sao lưu APK đang dùng và dữ liệu lưu trước khi thử. Dùng lại khóa ký cũ trong MT Manager. Chọn một trong hai cách.

- Với V19.1 và Resource v9, giải nén **FULL8-RC35.zip** và áp assets/ cùng classes5.dex theo quy trình FULL8.
- Với RC34, RC33 Preview hoặc RC32.7 Gameplay sạch, áp **RC35-over-RC34-RC33-or-RC32.7.zip** một lần. Chép đủ các tệp trong assets/launcher. Nếu đã thay kit hoặc dữ liệu khác, dùng bản đầy đủ trên bản sao sạch.

## Xem 3D

Trong **Players**, chọn thẻ, mở **Celebrations**, tìm #212, chọn **Goal #212**. Mã này liên kết cảnh 0460 trong bảng V19.1. Mã 0 để game quyết định. Goal #128 trỏ tới cảnh 9500 chưa có chuyển động chính để xem. Không dùng số cảnh làm mã ăn mừng. **Link preview** chỉ lưu tham chiếu cục bộ. **Save celebrations** mới ghi và đọc lại ID. Dùng **Local reference video** nếu muốn đối chiếu video từ máy.

Kéo ngang để xoay, nhấn **Front**, **Rotate**, **Zoom** hoặc **Face**. Nhấn **Pause** rồi dùng **−1f** và **+1f** hoặc thanh thời gian để xem từng khung. Nút **1×** chuyển tốc độ xem. Đầu của thẻ Ronaldo 4522 dùng SK_4522_Face từ Resource v9. Thẻ khác dùng đầu chung nếu không thuộc nhóm Ronaldo được nhận diện. Trang phục minh họa lấy từ bộ chọn đội tuyển. WebView cần WebGL. Khi không có 3D, nhãn báo mô hình khớp giản lược.

**Body preview** đọc 11 tỷ lệ của thẻ. **Motion preview** cho xem cảnh đứng, đi, chạy, rê, đặt bóng, chuẩn bị penalty, phạt góc, thủ môn và đổi hướng. Chọn hành động và bấm **Clip** để đổi biến thể. Các đoạn tham khảo lấy từ V19.1, chưa xác minh ánh xạ ID dáng trong trận. Chọn cảnh và điều chỉnh ID thẻ là hai thao tác độc lập. Thẻ đã sở hữu mới lưu được tỷ lệ và dáng.

Trình xem giữ nhân vật chính ở giữa. Dữ liệu cảnh có 67 khớp. Hệ số hình thể, khớp phụ, ánh sáng, trang phục, giày và camera chỉ gần đúng. Chưa có bạn diễn, vật thể, bóng, hiệu ứng hoặc chuyển động vải trong khung xem. Chưa xác minh Android, trận thật hoặc đối chiếu video trên thiết bị.

## Kiểm tra sau khi cài

Mở **Gameplay tuning**, sau đó thử **Enter Game** trên bản sao. Đóng và mở lại ứng dụng. Nếu gặp lỗi chuẩn bị tài nguyên, giữ nguyên save và ghi lại chẩn đoán. Kiểm tra một trận My League cả sân nhà và sân khách, đối chiếu bàn và kiến tạo của hai đội trước và sau khi mở lại. Không ghi đè mùa chính khi chưa kiểm tra.

## Kit và số áo

Trong **Playback options**, chọn đội và **Home** hoặc **Away** để xem thử. Đây là lựa chọn cục bộ cho khung xem. Thẻ đội tuyển có trong danh sách World Cup dùng số áo tương ứng. Thẻ ngoài danh sách có thể không hiện tên hoặc số. Khi không biết đội, trình xem dùng Bồ Đào Nha cho Ronaldo hoặc Pháp cho đầu chung.

Giải nén **RC35-Kit-Templates.zip** rồi mở **index.html**. Chọn một trong 20 đội tuyển để xem mặt trước và sau trên model. Mở **UV atlas** để xem từng phần của bộ đấu. Ảnh mẫu dùng số đội trưởng trong danh sách, kể cả khi đội trưởng là thủ môn. Cả hai bộ trong ảnh đều là trang phục cầu thủ sân.

Dữ liệu tham khảo gồm [mô tả lịch sử các tuyển](https://github.com/moff05/world-cup-kits/tree/b8bfb4f542cedbf9ed50e65978e7031d81461462/data/countries), bảng đấu và danh sách trong RC33, các tệp Resource v9. Thông tin màu có chỗ mâu thuẫn. Ví dụ mục Bồ Đào Nha ghi quần xanh nhưng bộ sân nhà ở đây chọn quần đỏ và tất xanh. Những bộ này là bản dựng lại. Họa tiết, huy hiệu, kích thước chữ và chi tiết theo năm chưa được đối chiếu đầy đủ bằng ảnh trận đấu.

Mỗi bộ có bốn lớp chữ số riêng. 11 đội dùng dữ liệu chữ số của đội trong V9, có chỉnh số 7 Bồ Đào Nha. Chín đội dùng mẫu thay thế. Colombia và Mexico dùng mẫu Argentina, Hàn Quốc dùng Pháp, Thụy Sĩ dùng Uruguay, Đan Mạch dùng Anh, Úc dùng Brazil, Morocco dùng Tây Ban Nha, Iran dùng Đức và Peru dùng Croatia. Chưa xác minh kiểu chữ đúng năm 2018. Tên ở khung xem được rút gọn, bỏ dấu.

## Chuyển động và gameplay

**Motion preview → Animation library** mở các đoạn nhân vật đã đọc được. Mỗi đoạn hiển thị một người. Số cảnh không phải ID để gán cho các trường chạy hay sút phạt. Trong **Celebrations**, chọn ID ngay phía trên model để tự phát. **Scene details** chứa các cảnh phụ và liên kết cá nhân.

**Gameplay tuning → Full-power shots → Edit speed samples** có hai mốc 40 và 99, mỗi mốc 6 mẫu, mỗi mẫu 3 giá trị theo mức lực. Trong Normal và Finesse, mục Launch height điều khiển hai mốc bổng và hệ số trung gian. Các ngưỡng bóng lắc và các pha bóng chúi nằm trong Shared ball physics. Tác dụng khi chơi cần được đo lại trong trận. Đổi hệ số không đảm bảo mọi cú sút mạnh đều kích hoạt kỹ năng.
