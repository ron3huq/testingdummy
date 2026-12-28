# Điều tra RC30 c855d53 và phạm vi RC31 Preview

Dữ liệu đọc từ gói Android sau khi ghép hai delta lên RC26. Các số trong Players.csv là hồ sơ gốc, chưa cộng huấn luyện, booster, thể lực, phong độ hoặc chỉnh riêng của save. Không có bản ghi trận hay dữ liệu máy người chơi. Tất cả nhận xét về diễn biến trận cần thử trên thiết bị.

## Rê bóng, xu hướng AI và chân không thuận

|Thẻ|Rê|Giữ bóng|Xử lý hẹp|Tốc độ|Tăng tốc|Kiểu chơi|Kiểu rê / dáng rê|
|---|---:|---:|---:|---:|---:|---|---|
|Coman 16837662|81|77|72|81|84|Roaming Flank|2 / 5|
|Messi 7511|86|85|85|67|76|Classic No. 10|0 / 4|

Coman của cặp mẫu nhanh hơn 14 điểm và tăng tốc hơn 8 điểm. Điều này có thể giúp tách hậu vệ ở biên dù rê thấp hơn. Hai thẻ có cùng bốn cờ đầu ở nhóm 63–69, khác ở 68. Chưa xác minh ý nghĩa từng cờ hoặc tần suất chọn rê. Không thể suy ra từ đó rằng Coman luôn ham rê. Cần so đúng ID. Ví dụ Coman 52776826629150 có chỉ số rê 90.

Trong stat_editor.py, rê là 17, giữ bóng 18, xử lý hẹp 19, thăng bằng 36 và tăng tốc 38. RC30 chặn 99 ở bảng cá nhân lẫn sửa hàng loạt. Kho lưu nhận 0–127. Những đường cong lực sút trong rc30_tune_all.json có mốc 40 và 99, chưa cho biết cách nội suy trên 99 của engine. myleague_balance.balance có chặn 99 trong bước cân bằng một số trường không ghim. Chưa xác nhận đường đó chạy với thẻ của bạn. Một số thẻ còn được chỉnh theo ID. Vì vậy chưa thể khẳng định chỉ số 127 hoạt động trong trận. Không có bằng chứng tăng riêng rê sẽ tăng số lần AI quyết định rê.

Chân yếu dùng ô 42 cho tần suất, 43 cho chân thuận, 45 cho độ chính xác. Đã thử ghi và đọc trong phép chiếu dữ liệu. Mức Rarely không có tùy chọn cấm hẳn. Cần thử hai góc đối xứng, giữ nguyên lực sút, đà chạy, hướng người và chân thuận. Đếm số lần dùng từng chân riêng với số cú trúng đích bằng chân yếu. Phải ghi lại số mẫu để phân biệt ít sử dụng với thiếu chính xác.

## Cú sút, tạt, kỹ năng và động tác

- Trong myleague_worlds.apply_global, bản cũ bỏ qua cấp Dipping nếu đã có một số cờ, kể cả Blitz. RC31 cấp 103, 119 và 120 cho cầu thủ ngoài sân khi bật Blitz ở đường xử lý này. Không ghi đè danh sách kỹ năng bổ sung. Các cờ cho phép kỹ năng. Việc chọn động tác và mức lực còn do game xử lý. Chưa xác nhận sút thường luôn dipping hoặc tạt thường luôn Edged.
- Tuning.csv liệt kê 1.465 trường ở 19 nhóm. Cột biên áp dụng hàm edit_range trên giá trị trong danh mục, có thể khác khi game đọc dữ liệu thực. Đây là giới hạn nhập ước tính. Không đặt đồng loạt tối đa. Ví dụ ma sát lăn phải dưới 1. Nhóm rating dùng cho chấm điểm, không nên lấy hệ số dribble tại đây để thay đổi kỹ thuật rê.
- Nhóm shoot có normal_dy.gageMin/Max là 3 và 28, control_dy là 3 và 26,5. Không coi đó là mét. RC30 đã đặt control_dy.gageMax thành 14 khi bật Blitz nếu không bị chỉnh riêng. Thay đổi độ cao ban đầu khác thay đổi tốc độ hạ sau đỉnh. Nhóm ball có topSpinChangeSpeed 10, topSpinRiseDecRate và topSpinDownDecRate cùng 1, nonSpinMin/Max 45 và 105. Không giả định chiều tác động chỉ theo tên trường. Thử mỗi lần một trường, quay ngang cùng camera, ghi khung hình tại đỉnh và lúc qua vạch cầu môn. Giữ nguyên nhóm khác khi so sút thường, cứa lòng, knuckle, dipping, rising và bóng bổng. Nhóm cross có adjustAngle, adjustSpeedHigh, centeringCurveBase. Chưa xác nhận trường nào ép Edged.
- player_tuning.project trước đây chỉ cập nhật innate_skills khi khóa đó đã tồn tại. Đã sửa với thẻ có chỉnh kỹ năng, giữ riêng additional_skill_id. Thử dữ liệu 10+10 đạt. Phần hiển thị game và xung đột khi trùng kỹ năng vẫn cần xác nhận.
- motion_defaults.zlib có 46.623 hồ sơ với 273 tổ hợp của 8 trường. Có 4 kiểu rê, 4 dáng rê, 8 dáng chạy, 31 kiểu đá phạt, 3 kiểu penalty và 10 kiểu phạt góc. Hai trường cánh tay mỗi trường chỉ có một giá trị trong tập này. Đây là số mã khác nhau, không phải số clip. Hai thẻ Bale 88036092185256 và 88045755861672 có mã đá phạt 8 và 6, penalty 0 và 1. Chưa tìm được liên kết từ đó tới hiệu ứng tia sét. Không có cơ sở gán hiệu ứng theo tên Bale hoặc Naruto.

## Các cơ chế khác

- rc30_tactics._desired từng ghi chemistry đè lên chỉ số HLV của chiến thuật đang chọn. Đã sửa thứ tự ưu tiên và thử giải mã lại giá trị đóng gói. Chưa xác nhận các hiệu ứng Link-up, booster hoặc hành vi CPU trong trận.
- team_character có tấn công, phòng ngự, cách biệt, xu hướng hòa, sân nhà, trận lớn và ổn định trong mô phỏng CPU. Chưa xác nhận biến riêng cho độ căng thẳng, tính cách cầu thủ, xu hướng sút nhẹ hoặc power trong trận người chơi.
- Ghi chú RC30 phần Phạm lỗi / trọng tài mô tả bảng foul chọn cảnh phim. Không có căn cứ coi đây là ngưỡng phạt. Chưa định vị logic còi, thẻ, bù giờ, bộ điều khiển replay, danh sách cutscene, hiệu ứng sét, giao diện HUD trực tiếp hay điều kiện chọn hoạt ảnh đặc biệt. Thay đổi giao diện lần này chỉ ở launcher. Không can thiệp các phần chưa xác minh này.
- Hướng dẫn cài đặt và danh sách thử trên máy nằm trong README-RC31-VI.md. Nên giữ lại APK RC30 và save trước khi thử.

## Cập nhật RC31.1 sau khi kiểm tra APK gốc

Đã đối chiếu 6 phần RAR theo SHA-256 của GitHub Releases. V19.1 có 8.478 mục ZIP và V32-r2 có 9.073. libUE4.so cùng SHA-256 efd257d9e41b622d6ecb8f51f7b0a8ee8820113fd427c5572025df1c8eecc7b8 và dt270_mobile_all.cpk cùng SHA-256 6544a411746671140ed4cd804e701a2d2776ad5c2e3a2d68515a34b7aa771683. Phần app.imy khác nhau, 62 mục và 183 mục. Không thay cả launcher V19.1 bằng V32. Resource V9+ có 183 mục khớp kích thước và SHA-256 theo manifest, gồm dt870 chứa Player.bin và PlayerAppearance.bin.

Đã đối chiếu 384 giá trị tĩnh với dt270, gồm 220 trường đội hình, 124 trường sút, 21 trường userPlayTendencyTest, 8 trường khống chế, 4 trường bóng, 4 trường tạt và 3 trường động tác giả. Xem verified.csv. Không suy ra 1.081 trường còn lại đều chính xác. Tệp audit_apk.py cho phép chạy lại phép kiểm tra khi có 3 APK. Kiểm thử bộ điều chỉnh dùng bộ đệm giả lập, không đo hiệu quả trong trận.

### AI và chuyển động

Engine có CheckCpuPlayStyle cùng các tên FEINT_STAR, DARTING_RUN, QUICK_STAR, INSIDE_CUTTER, LONG_PASSER, EARLY_CROSSER và MIDDLE_SHOOTER. Nhãn cho 63–69 dựa trên core/srv_part5.inc của dự án và dữ liệu gốc. CPU style là thử nghiệm theo từng giải. Mã 69 gợi ý xu hướng sút xa, chưa nói lên lựa chọn lực nhẹ hay power. Coman 16837662 và Messi 7511 cùng bật 63–66. Messi có thêm 68. Chưa có bằng chứng Coman ham rê do một cờ riêng. Không dùng bảng userPlayTendencyTest để ép hành vi.

dt230 có Dribblemotiondata, Dribblematching, Newdribbleinfo, FootType, Footdata, KickData, Kickinfo và năm bảng dribbleMatching0–4. Chưa xác minh cách chọn chân cho từng tình huống. 46.591 trong 46.623 hồ sơ có dữ liệu motion_defaults khác chuỗi thô 51–58. Không nên chép thẳng chuỗi đó làm dáng chạy, đá phạt hoặc penalty. Bản này chưa sửa bộ chọn animation.

### Replay, trọng tài và bù giờ

dt220 có 13 bảng fixdemo cho ML, thay người, kết thúc, vào sân, phạm lỗi, bàn thắng, chế độ, bóng ngoài cuộc, penalty, kết quả, bóng chết, seamlessGoal và timeup. Đây là nhóm dữ liệu, không phải 13 cảnh duy nhất. dt270 chứa 3 tệp gimmick replay, 24 Path to Glory, 42 hướng dẫn. Engine có ReplayAdvantageYellow, ReplayHighlight, ReplayInjuryOmen, ReplayOutofplay. Các tệp replay mẫu chưa chứng minh có thể thay replay trận trực tiếp.

CheckConditionForFoul, CheckFoulKindDetail và CheckDemoTypeFoulJudgement xuất hiện riêng. Không dùng table_foul để chỉnh độ nghiêm. AddedTimeVariousData và CheckAddedTimeVariousData là dấu vết bù giờ, không xác nhận công thức. Không sửa trọng tài, thời gian, HUD hoặc cắt cảnh.

### Hiệu ứng đặc biệt

Engine có EGimmickSkill cho StrongKnuckleShoot, StrongBlitzCurve, StrongLowShoot, ShootSpeedUp, MoveSpeedUp, ParameterAll120 và PowerTackle. Các tên EMatchEffectType có biến thể Aura và Armor. Chưa xác minh liên kết với ID thẻ Bale, Naruto hoặc điều kiện xuất hiện tia sét. ParameterAll120 không chứng minh trần chỉ số ở mọi chế độ là 120. Không kích hoạt cưỡng bức các trạng thái này.

## RC32 · đối chiếu Resource v9 và launcher

Trong dt220, common/demo/anime/FoxAnim có 3 thư mục. FixDemo có 62 tệp gồm idle.gani và cả dữ liệu khung xương như body_anim_skel.ask. Interface có 205 tệp, một động tác khoanh tay armfolding_01_1 có cả bản mặt, mắt và tay riêng. InterfaceLoad có 15 tệp, gồm edit_idle và edit_idle_foldarms. Không thể cộng số tệp thành số cảnh. Mười ba bảng chọn cảnh thuộc đường dẫn khác là common/demo/fixdemo. Ví dụ table_foul.bin dài 9.857 byte, table_goal.bin dài 511.436 byte, table_seamlessGoal.bin dài 125.797 byte.

Trong dt270 có 34 tệp rep, 34 trep và một erep. Ba tệp gimmick cùng tên gốc gimmick_replay_01. Trong dt230 năm tệp dribbleMatching có tiền tố 78 da giống luồng zlib. Đây không phải bảng số thực để đưa trực tiếp vào thanh chỉnh. Chưa xác định được khóa liên kết giữa sự kiện trận và các tệp này.

Trong libUE4, cả sáu tên kỹ năng được hỏi đều có cặp hậu tố _Aura và _Armor trong EMatchEffectType. EGimmickSkillState có None, Active và Cooling. PowerDribble và SuperBlock cũng có cặp tên hiệu ứng nhưng không có tên tương ứng trong danh sách EGimmickSkill tìm thấy. Ghép ID hiệu ứng và kỹ năng theo thứ tự sẽ thiếu căn cứ. Chưa định vị được nguồn cấp kỹ năng, thời gian hồi hay điều kiện kích hoạt theo chế độ.

UI 360 × 740 hiển thị 279 mục chỉnh và 555 mục tra cứu trong 11 nhóm. Một mục có thể gom nhiều giá trị. 112 điểm biên trong kiểm thử là của API hệ số cũ. Đây không phải số mục hoặc số tác động được đo trên sân.
