# RC32 Preview cho 73eFootball V19.1 + Resource v9

Nền RC30 c855d53. Chưa thử trên thiết bị Android. Giữ bản RC30 và sao lưu dữ liệu trước khi thử. Không gỡ game hoặc xóa dữ liệu. Dùng đúng một cách sau.

- FULL8 thay cho bước áp RC30. Trong MT Manager, chép đè assets/ và classes5.dex vào APK V19.1 như trước, giữ phương thức nén của bản cũ, ký bằng khóa cũ, cập nhật đè. Giữ Resource v9.
- Bản nhỏ over-RC30 chỉ dùng trên bản đã áp RC30 c855d53. Chép đè assets/ rồi ký và cập nhật như trên. Không chép thư mục ZIP bọc ngoài.
- Nếu gặp lỗi, quay lại APK RC30 đã giữ, cùng chữ ký. Chưa xác nhận khả năng hạ phiên bản trên máy của bạn.

## Kiểm tra trên máy

1. Mở launcher, vào game, mở lại My League và kiểm tra lịch cũ. Trong Teams chọn giải và CLB rồi mở Schedule. Chọn thời tiết vòng chưa chuẩn bị, mở lại tab, vào trận và so sánh. Tự động xóa lựa chọn riêng. Lịch Y17 mới giữ các cặp đấu, thử 64 thứ tự vòng để giảm chuỗi sân nhà hoặc sân khách dài. Mùa đã lưu giữ nguyên.
2. Trong Lineup, bật Swap một lần để đổi nhiều cặp. Chạm lại cùng người để bỏ chọn. Bấm nút Swap lần nữa để kết thúc. Đã bỏ đường tắt Transfer cũ. Vẫn chuyển nhượng được từ ghế dự bị.
3. Trong Players, mở Foot & positions, kiểm tra vị trí chính và độ thành thạo từng hàng. Lưu rồi mở lại. Vị trí chính luôn Full. Bản cũ ghi sai ô nên cần kiểm tra lại cầu thủ từng sửa. Không tự đoán và đảo lịch sử chỉnh sửa cũ.
4. Chọn Undershirt hoặc High neck. Bật Custom undershirt colour để chọn màu hoặc bỏ chọn để dùng màu mặc định. Bấm Save accessories. Kiểm tra cả sân nhà và sân khách.
5. Chỉ số cá nhân và hàng loạt cho phép 127. Không nhập 128. Thử cùng cầu thủ, thể lực, HLV, đối thủ, độ khó và góc camera ở 80, 99, 127. Đo thời gian rê qua cùng một đoạn sân và số lần mất bóng. Chỉ số lưu được chưa chứng minh hiệu quả trên sân. HLV đã chỉnh trực tiếp được ưu tiên hơn chemistry của CLB cho cùng chiến thuật.
6. Card art tách phần sao chép và khôi phục. Trong công cụ GLB chọn NR17 hoặc R9D2 cho ba thẻ cố định 89138556572074, 106781745353130, 106734785925546. Đây là lựa chọn khuôn mặt. Giới hạn tệp từ 32 lên 64 MiB, vẫn 5 ô tự nhập. Tệp lớn có thể gây thiếu RAM.
7. Chế độ Cool và Battery saver kiểm tra lại tuning mỗi 12 và 20 giây. Có thể mất lâu hơn để áp lại thay đổi. Chưa đo nhiệt, FPS hoặc bộ nhớ trên thiết bị.

## Thay đổi RC32

- Gameplay Tuning có 11 nhóm. Tìm theo tên mục hoặc tên trường. Chỉnh trực tiếp từng giá trị, bấm Save để lưu. Restore this tab cần Save. Reset all gameplay values xóa toàn bộ chỉnh gameplay sau khi xác nhận. Hệ số Quick từ bản trước không còn áp dụng. Các mục Data chỉ để tra cứu.
- Match Settings bỏ Snow và Blitz Curler toàn đội. +1.25, +1.5 và +1.75 là các mức nội suy thử nghiệm. Hãy so thời gian thực của cùng một đoạn trận giữa +1 và +2 trước khi dùng cho cả mùa.
- My League chỉ bổ sung bàn và kiến tạo của đối phương nếu có sự kiện nhận diện được cầu thủ. Không tự sửa lịch sử trận thiếu dữ liệu. Bayern UCL ưu tiên đội hình đã lưu. Nếu không có và dữ liệu lấy từ trận bị thiếu hoặc nhầm đội, dùng danh sách gốc. Sơ đồ dự phòng 4-2-3-1 và số áo theo thứ tự danh sách cần kiểm tra.
- APPLIED chỉ cho biết bộ điều chỉnh đọc lại được giá trị. Chưa đo tác động lên trận đấu. Nếu giao diện báo PARTIAL hoặc SEARCHING, chưa xác nhận đủ bảng. Không có công tắc ép hiệu ứng đặc biệt, trọng tài hoặc animation.
