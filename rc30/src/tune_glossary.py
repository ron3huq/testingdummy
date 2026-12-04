"""RC30.59: short Vietnamese meaning for every field of rc30_tune_all.json (tab "Tất cả thông số").

Curated text for the fields that matter most; every other name is translated word by word from the engine's own
camelCase name (English head-last -> Vietnamese head-first, so the word order is reversed) plus a unit/effect hint.
Writes table['info'] = {offset: text} into the json.   usage: tune_glossary.py PATH/rc30_tune_all.json
"""
import json, re, sys

W = {
    'gage': 'thanh lực', 'ball': 'bóng', 'max': 'tối đa', 'min': 'tối thiểu', 'mid': 'giữa', 'adjust': 'chỉnh',
    'rate': 'hệ số', 'shoot': 'sút', 'dist': 'khoảng cách', 'coef': 'hệ số', 'speed': 'tốc độ', 'df': 'hậu vệ',
    'reaction': 'phản ứng', 'angle': 'góc', 'trap': 'khống chế', 'frame': 'khung hình', 'manual': 'chỉnh tay',
    'move': 'di chuyển', 'z': 'ngang sân', 'x': 'dọc sân', 'y': 'độ cao', 'control': 'kiểm soát', 'force': 'ép',
    'search': 'tìm mục tiêu', 'pass': 'chuyền', 'blend': 'trộn', 'width': 'độ rộng', 'line': 'hàng', 'base': 'gốc',
    'normal': 'thường', 'direct': 'trực tiếp', 'powerfull': 'sút mạnh', 'para': 'chỉ số', 'side': 'biên',
    'height': 'độ cao', 'run': 'chạy', 'kick': 'đá bóng', 'defence': 'phòng ngự', 'defense': 'phòng ngự',
    'target': 'mục tiêu', 'time': 'thời gian', 'start': 'bắt đầu', 'dash': 'chạy nước rút', 'pos': 'vị trí',
    'offset': 'lệch', 'point': 'điểm', 'cancel': 'hủy động tác', 'air': 'bổng', 'passget': 'nhận bóng',
    'check': 'kiểm tra', 'fly': 'bổng', 'input': 'nút bấm', 'mf': 'tiền vệ', 'add': 'cộng thêm', 'receive': 'nhận',
    'recieve': 'nhận', 'after': 'sau', 'enemy': 'đối thủ', 'attack': 'tấn công', 'test': 'thử nghiệm', 'auto': 'tự động',
    'free': 'tự do', 'close': 'áp sát', 'use': 'dùng', 'sub': 'chênh', 'back': 'phía sau', 'front': 'phía trước',
    'sec': 'giây', 'hit': 'chạm', 'idle': 'đứng yên', 'limit': 'giới hạn', 'enable': 'bật', 'eneble': 'bật',
    'position': 'vị trí', 'length': 'chiều dài', 'dribble': 'rê bóng', 'lob': 'lốp bóng', 'value': 'giá trị',
    'bound': 'nảy', 'other': 'khác', 'ground': 'sệt', 'graund': 'sệt', 'grnd': 'sệt', 'fw': 'tiền đạo',
    'margin': 'biên độ', 'gks': 'thủ môn (bóng ở xa)', 'gkl': 'thủ môn (bóng ở gần)', 'gk': 'thủ môn', 'on': '',
    'goal': 'bàn thắng', 'range': 'phạm vi', 'debug': 'gỡ lỗi', 'loop': 'vòng cung', 'snatch': 'cướp bóng',
    'snatched': 'bị cướp', 'up': 'lên', 'xz': 'mặt sân', 'stop': 'dừng', 'own': 'đội nhà', 'slide': 'xoạc',
    'cover': 'bọc lót', 'offence': 'tấn công', 'offencive': 'tấn công', 'diff': 'chênh lệch', 'to': '', 'strong': 'mạnh',
    'weak': 'yếu', 'get': 'nhận', 'allow': 'cho phép', 'minus': 'giảm', 'plus': 'tăng', 'natural': 'tự nhiên',
    'anime': 'hoạt ảnh', 'defensive': 'phòng ngự', 'player': 'cầu thủ', 'down': 'xuống', 'high': 'cao', 'group': 'nhóm',
    'slow': 'chậm', 'through': 'chọc khe', 'touch': 'chạm bóng', 'advance': 'nâng cao', 'dy': 'độ cao bóng',
    'disp': 'hiển thị', 'out': 'ra ngoài', 'think': 'suy nghĩ', 'follow': 'theo', 'setting': 'thiết lập', 'busy': 'vội',
    'stratagy': 'chiến thuật', 'strategy': 'chiến thuật', 'throwin': 'ném biên', 'return': 'quay về', 'open': 'mở',
    'continue': 'tiếp tục', 'push': 'dâng', 'assist': 'kiến tạo', 'r': '', 'neutral': 'không bấm hướng',
    'nutral': 'không bấm hướng', 'foot': 'chân', 'collision': 'va chạm', 'over': 'trên', 'rating': 'điểm',
    'support': 'hỗ trợ', 'of': '', 'retreat': 'lùi về', 'compact': 'co cụm', 'from': 'từ', 'one': 'một',
    'level': 'mức', 'change': 'đổi', 'freekick': 'đá phạt', 'is': '', 'play': 'chơi', 'team': 'đội',
    'transition': 'chuyển trạng thái', 'custom': 'tùy chỉnh', 'calc': 'tính', 'axis': 'trục', 'wall': 'tường',
    'centering': 'tạt', 'low': 'thấp', 'pressure': 'áp lực', 'no': 'không', 'burst': 'bứt tốc', 'reach': 'với chân',
    'many': 'nhiều', 'setplay': 'bóng chết', 'space': 'khoảng trống', 'cut': 'cắt', 'corner': 'phạt góc',
    'cornerkick': 'phạt góc', 'user': 'người chơi điều khiển', 'restart': 'đá lại', 'score': 'điểm', 'keep': 'giữ',
    'wide': 'dàn rộng', 'zposi': 'vị trí ngang', 'xposi': 'vị trí dọc', 'count': 'đếm', 'intercept': 'cắt bóng',
    'interpolate': 'nội suy', 'skill': 'kỹ năng', 'late': 'trễ', 'stick': 'cần analog', 'curve': 'độ cong',
    'mode': 'chế độ', 'basis': 'gốc', 'cb': 'trung vệ', 'gap': 'khe hở', 'concept': 'ý đồ', 'awareness': 'ý thức',
    'number': 'số người', 'situation': 'tình huống', 'formation': 'đội hình', 'len': 'chiều dài', 'center': 'giữa',
    'end': 'kết thúc', 'jog': 'chạy chậm', 'walk': 'đi bộ', 'sb': 'hậu vệ cánh', 'beside': 'bên cạnh',
    'connection': 'liên kết', 'param': 'thông số', 'parameter': 'thông số', 'prediction': 'dự đoán', 'match': 'trận',
    'press': 'pressing', 'set': 'đặt', 'inplay': 'bóng sống', 'judge': 'quyết định', 'kind': 'kiểu',
    'arrival': 'bóng tới', 'my': 'đội mình', 'variation': 'dao động', 'cross': 'tạt bóng', 'near': 'gần', 'two': 'hai',
    'dec': 'giảm', 'blendthreshold': 'ngưỡng trộn', 'zero': 'không', 'far': 'xa', 'fast': 'nhanh', 'motion': 'động tác',
    'stronger': 'chân thuận', 'default': 'mặc định', 'sector': 'quạt', 'ratio': 'tỉ lệ', 'in': 'vào', 'turn': 'xoay người',
    'short': 'ngắn', 'loss': 'mất bóng', 'arrow': 'mũi tên', 'fore': 'trước', 'levelup': 'tăng mức', 'div': 'chia',
    'action': 'hành động', 'offside': 'việt vị', 'penetrate': 'xâm nhập', 'type': 'kiểu', 'average': 'trung bình',
    'num': 'số', 'half': 'giữa sân', 'penalty': 'vòng cấm', 'adverse': 'bất lợi', 'kickoff': 'giao bóng', 'last': 'cuối',
    'super': 'rất sâu', 'lower': 'dưới', 'wait': 'chờ', 'numerical': 'quân số', 'relation': 'tương quan',
    'course': 'đường chuyền', 'decline': 'giảm', 'priority': 'ưu tiên', 'smooth': 'mượt', 'upper': 'trên',
    'battle': 'tranh chấp', 'border': 'vạch', 'sho': 'sút', 'eary': 'sớm', 'feint': 'động tác giả', 'and': '',
    'lush': 'đua tốc', 'middle': 'xa', 'off': '', 'sidetrap': 'bẫy việt vị', 'sliding': 'xoạc', 'tackle': 'tắc bóng',
    'mate': 'đồng đội', 'moving': 'di chuyển', 'route': 'đường đi', 'injection': 'phóng bóng', 'sin': 'sin',
    'reverse': 'ngược', 'grounder': 'sệt', 'valid': 'hợp lệ', 'circle': 'vòng tròn', 'delay': 'trễ', 'avoid': 'né',
    'command': 'lệnh', 'via': 'qua', 'freedom': 'tự do', 'next': 'tiếp theo', 'body': 'thân người', 'filter': 'lọc',
    'until': 'đến khi', 'step': 'bước', 'kph': 'km/h', 'reg': 'chân', 'thigh': 'đùi', 'future': 'sắp tới',
    'week': 'chân không thuận', 'spin': 'xoáy', 'before': 'trước', 'jump': 'nhảy', 'vec': 'hướng', 'ik': 'IK',
    'stagger': 'loạng choạng', 'chapeu': 'chapeu (lật bóng)', 'only': 'chỉ', 'king': 'vua phá lưới', 'or': 'hoặc',
    'lost': 'thủng', 'save': 'cứu thua', 'median': 'trung vị', 'percent': '%', 'game': 'game', 'oneTouch': 'một chạm',
    'of_': '', 'for': '', 'dir': 'hướng', 'para_': '', 'reachout': 'với chân', 'keeper': 'thủ môn', 'aim': 'ngắm',
    'cornerkickdefence': 'phòng ngự phạt góc', 'baseline': 'đường biên ngang', 'jogmf': '', 'restartx': '',
}
STRUCT = {  # struct prefixes (first part of a dotted name) -> short context
    'advanceLoop': 'Sút vòng cung nâng cao', 'loop': 'Sút vòng cung', 'control_dy': 'Sút kiểm soát: độ cao',
    'normal_dy': 'Sút thường: độ cao', 'angleY': 'Góc bổng', 'calcRecieveSpeed': 'Tốc độ bóng tới người nhận',
    'debug': 'Gỡ lỗi (không dùng khi chơi)', 'lob': 'Chuyền lốp', 'manual': 'Chuyền chỉnh tay', 'search': 'Tìm người nhận',
    'height': 'Độ cao bóng bổng', 'autoFrontMove': 'Tự chạy lên đón bóng', 'ballFollow': 'Chạy theo bóng',
    'ballFollowNeutral': 'Theo bóng khi không bấm hướng', 'defence': 'Nhận bóng khi bị áp sát',
    'inputMoveAir': 'Bấm hướng đón bóng bổng', 'inputMovePosition': 'Bấm hướng chọn chỗ nhận',
    'naturalPassget': 'Nhận bóng tự nhiên', 'afterCollision': 'Sau va chạm bóng', 'animeBlend': 'Trộn hoạt ảnh',
    'animeCancelFrame': 'Hủy hoạt ảnh', 'autoR2': 'Tự dừng bóng (R2)', 'ballForceDirect': 'Đẩy bóng theo hướng chạy',
    'ballInAngle': 'Góc bóng tới', 'busyTrapControl': 'Khống chế vội', 'cancel': 'Hủy động tác',
    'defenseTrap': 'Khống chế bóng phòng ngự', 'hitAfterCancel': 'Hủy sau khi chạm bóng', 'kickAdjust': 'Chỉnh cú đá',
    'reachOut': 'Với chân chạm bóng', 'reactionTrapBall': 'Phản ứng khi đón bóng', 'stopTrap': 'Dừng bóng',
    'touchAfterSec': 'Chạm tiếp sau khi khống chế', 'trapCutFrame': 'Cắt khung hình khống chế', 'addPoint': 'Điểm thưởng/phạt',
}
SUFFIX = {  # _xxx suffix after the main name -> condition
    'FreeKick': 'khi đá phạt', 'Throwin': 'khi ném biên', 'GoalKick': 'khi phát bóng', 'Corner': 'khi phạt góc',
    'stratagy_defensive': 'khi chiến thuật phòng ngự', 'strategy_defensive': 'khi chiến thuật phòng ngự',
    'strategy_levelup': 'khi tăng mức tấn công', 'ForeCheck': 'khi pressing tầm cao', 'Retreat': 'khi lùi về',
    'SuperRetreat': 'khi lùi rất sâu', 'concept_side': 'khi chơi tấn công biên', 'cover': 'khi bọc lót',
    'goalKick': 'khi phát bóng', 'CB': 'cho trung vệ', 'MF': 'cho tiền vệ', 'FW': 'cho tiền đạo', 'DF': 'cho hậu vệ',
    'DF_FW': 'giữa hàng thủ và hàng công', 'FW_MF': 'cho tiền đạo/tiền vệ', 'MF_adjustX': 'tiền vệ theo chiều dọc',
    'SB': 'cho hậu vệ cánh', 'df': 'khi phòng ngự', 'high': 'bóng cao', 'fly': 'bóng bổng', 'offencive': 'khi tấn công',
    'restartX': '', 'End': 'kết thúc', 'Start': 'bắt đầu', 'adjustMax': 'tối đa',
}

# curated: the fields people ask about (exact name -> text)
C = {
    # team AI / positioning
    'pressRate': 'Mức pressing: AI lao vào người cầm bóng sớm và quyết liệt hơn khi tăng.',
    'matchUpContinueRate': 'Thời gian bám một người trước khi bỏ kèm. Tăng = bám dai hơn.',
    'matchUpContinueRate_FW_MF': 'Như trên, cho tiền đạo/tiền vệ khi bám người.',
    'dfUserPositionAdjustEnable': 'Bật kéo cầu thủ bạn điều khiển về vị trí khi phòng ngự (1 bật, 0 tắt). Bản SINGLEFIX tắt cái này.',
    'dfUserPositionAdjustRate': 'Lực kéo cầu thủ bạn điều khiển về vị trí khi phòng ngự.',
    'dfUserPositionAdjustTime': 'Số khung hình không bấm thì game kéo cầu thủ bạn về vị trí (30 = 1 giây).',
    'dfLine': 'Độ cao hàng thủ. Tăng = hàng thủ dâng cao.',
    'dfLineRate': 'Hàng thủ dâng/lùi theo bóng mạnh hay nhẹ.',
    'dfLineBack': 'Khoảng hàng thủ lùi lại khi bị tấn công (mét).',
    'dfLineCloseRate': 'Hàng thủ khép lại gần nhau bao nhiêu.',
    'dfLineWidth_3': 'Độ rộng hàng thủ 3 người (mét).', 'dfLineWidth_4': 'Độ rộng hàng thủ 4 người (mét).',
    'dfLineWidth_5': 'Độ rộng hàng thủ 5 người (mét).', 'dfLineWidth_Corner': 'Độ rộng hàng thủ khi phạt góc (mét).',
    'defenceCompact': 'Độ co cụm khi phòng ngự. Tăng = đứng sát nhau hơn.',
    'adjustZCompact': 'Các cầu thủ khép vào giữa theo chiều ngang khi phòng ngự (mét).',
    'adjustZMinCompact': 'Khoảng co cụm ngang tối thiểu (mét).',
    'attackLevel': 'Mức dâng tấn công của cả đội. Tăng = dâng nhiều người hơn.',
    'attackLevelAdjustX': 'Khoảng dâng lên theo mức tấn công (mét).',
    'mfPushUpRate': 'Tiền vệ dâng lên khi đội có bóng (%).', 'mfPushUpRate_offencive': 'Tiền vệ dâng lên khi chơi tấn công (%).',
    'sideBackPushUpRate': 'Hậu vệ cánh dâng lên tấn công. Tăng = dâng cao hơn.',
    'offenceWideLength': 'Độ dàn rộng đội hình khi tấn công (mét).',
    'offenceWideLength_concept_side': 'Độ dàn rộng khi chơi tấn công biên (mét).',
    'wideRate': 'Mức dàn rộng sang hai biên khi tấn công.',
    'sideCloseRate': 'Mức dồn người về phía có bóng.', 'sideClose': 'Bật dồn người về phía có bóng (1/0).',
    'closeSideZRate': 'Dồn về biên có bóng theo chiều ngang.',
    'adjustFwLine': 'Tiền đạo lùi về khi phòng ngự (âm = lùi, mét).',
    'adjustXCompactFW': 'Tiền đạo khép gần hàng tiền vệ khi phòng ngự.',
    'closeRate_DF_FW': 'Khoảng cách hàng thủ - hàng công khép lại (%).',
    'closeRate_DF_FW_Retreat': 'Như trên khi đội lùi về (%).',
    'lengthDf': 'Độ dài đội hình (từ hàng thủ tới hàng công) khi phòng ngự (mét).',
    'lengthDf_Retreat': 'Độ dài đội hình khi lùi về (mét).', 'lengthDf_SuperRetreat': 'Độ dài đội hình khi lùi rất sâu (mét).',
    'lengthOf': 'Độ dài đội hình khi tấn công (mét).',
    'minWidth': 'Khoảng cách ngang tối thiểu giữa các cầu thủ (mét).',
    'minDistMF_DF': 'Khoảng cách tối thiểu tiền vệ - hậu vệ (mét).', 'minDistMF_FW': 'Khoảng cách tối thiểu tiền vệ - tiền đạo (mét).',
    'spaceCoverRate': 'Mức bọc lót khoảng trống.', 'adjustSpaceCoverRate': 'Chỉnh thêm mức bọc lót khoảng trống.',
    'slide': 'Hàng thủ trượt ngang theo bóng (1 bật, 0 tắt).', 'slideKind': 'Kiểu trượt ngang của hàng thủ.',
    'slideDistMax': 'Khoảng trượt ngang tối đa (mét).', 'slideDistMin': 'Khoảng trượt ngang tối thiểu (mét).',
    'backOffsideLine': 'Hậu vệ giữ đường việt vị (1/0).', 'lineControl': 'Hàng thủ điều khiển đường việt vị (1/0).',
    'forceDashDistDefence': 'Cách vị trí bao xa thì cầu thủ chạy nước rút về khi phòng ngự (mét).',
    'forceDashDistOffence': 'Cách vị trí bao xa thì chạy nước rút khi tấn công (mét).',
    'forceJogDist': 'Cách vị trí bao xa thì chạy chậm (mét).', 'forceWalkDist': 'Cách vị trí bao xa thì đi bộ (mét).',
    'speedUpRunDist': 'Khoảng cách bắt đầu tăng tốc chạy chỗ (mét).', 'speedDownRunDist': 'Khoảng cách bắt đầu giảm tốc (mét).',
    'transitionSec': 'Thời gian chuyển trạng thái công ↔ thủ (giây).',
    'cornerKickOffencePlayerNumber': 'Số người lên tham gia phạt góc tấn công.',
    'freekickAttackAddNum': 'Số người thêm vào vòng cấm khi đá phạt.',
    'gklBaseX': 'Thủ môn đứng cách khung thành bao xa khi bóng ở gần (mét).',
    'gksBaseX': 'Thủ môn đứng cách khung thành bao xa khi bóng ở xa (mét). Tăng = thủ môn đứng cao (kiểu quét).',
    'gklBaseZRate': 'Thủ môn dịch ngang theo bóng khi bóng gần.', 'gksBaseZRate': 'Thủ môn dịch ngang theo bóng khi bóng xa.',
    'gklWidthZ': 'Phạm vi dịch ngang của thủ môn khi bóng gần (mét).', 'gksWidthZ': 'Phạm vi dịch ngang của thủ môn khi bóng xa (mét).',
    'gklDefenceBackRate': 'Thủ môn lùi về khung thành khi bóng gần (%).', 'gksDefenceBackRate': 'Thủ môn lùi về khung thành khi bóng xa (%).',
    'gklSupportRate': 'Thủ môn dâng hỗ trợ hàng thủ khi bóng gần (%).',
    'gksHalfLineRateX_SB': 'Thủ môn dâng theo bóng ở giữa sân/biên (%).',
    'gksPenaltyLineRateX_DF': 'Thủ môn đứng theo hàng thủ tới vạch vòng cấm (%).',
    'gksSideLineRateZ_SB': 'Thủ môn dịch theo bóng ở biên.',
    'kickoffDfLineX': 'Vị trí hàng thủ khi giao bóng (mét, âm = sân nhà).',
    # AI action table
    'airBattle': 'Tranh chấp bóng bổng', 'border': 'Đi bóng sát vạch', 'controlSho': 'Sút kiểm soát (sút vòng cung)',
    'cross': 'Tạt bóng', 'dribble': 'Rê bóng', 'earyCross': 'Tạt sớm', 'feint': 'Động tác giả (skill)',
    'flyThrough': 'Chọc khe bổng', 'grndThrough': 'Chọc khe sệt', 'intercept': 'Cắt đường chuyền',
    'kickAndLush': 'Đẩy bóng dài rồi đua tốc', 'middleShoot': 'Sút xa', 'nearControl': 'Giữ bóng sát chân',
    'offSidetrap': 'Bẫy việt vị', 'oneTouchPlay': 'Chơi một chạm', 'oneTwo': 'Phối hợp 1-2',
    'setPlayGoal': 'Ghi bàn từ bóng chết', 'sideChange': 'Chuyển cánh', 'sliding': 'Xoạc bóng', 'tackle': 'Tắc bóng',
    'teamMateMoving': 'Đồng đội chạy chỗ',
    # shooting / passing / trap / rating highlights
    'passAssistLevel': 'Mức hỗ trợ chuyền tự động. Tăng = game tự chỉnh hướng/lực nhiều hơn.',
    'ballControlRate': 'Độ dính bóng khi khống chế. Tăng = khống chế gọn hơn.',
    'ballControlWeekFootDownLimit': 'Mức giảm khống chế bằng chân không thuận.',
    'trapLoss': 'Bật khống chế hỏng/bật bóng ra (1/0).', 'trapLossDashOnly': 'Chỉ khống chế hỏng khi đang chạy nước rút (1/0).',
    'staggerTrapHeight': 'Độ cao bóng làm cầu thủ loạng choạng khi khống chế (mét).',
    'trapChapeuAuto': 'Tự lật bóng qua đầu (chapeu) khi khống chế (1/0).',
    'manualPassGetRate': 'Mức nhận bóng theo hướng bạn bấm.', 'openBodyMaxValue': 'Mức mở người khi nhận bóng.',
    'ratingMax': 'Điểm trận tối đa.', 'ratingMin': 'Điểm trận tối thiểu.', 'baseRatingMax': 'Điểm gốc tối đa.',
    'baseRatingMin': 'Điểm gốc tối thiểu.', 'baseRatingMedian': 'Điểm gốc trung bình (đá bình thường).',
}
ARR = {  # array names -> what the index means
    'controlShootGage': 'Sút kiểm soát', 'normalShootGage': 'Sút thường', 'powerfullShootGage': 'Sút mạnh (sút căng)',
    'coef_': 'Hệ số chấm điểm',
}
TABLE_CTX = {'shoot': 'Sút', 'ground': 'Chuyền sệt', 'fly': 'Chuyền bổng', 'through': 'Chọc khe', 'cross': 'Tạt bóng',
             'passget': 'Nhận bóng', 'trap': 'Khống chế', 'rating': 'Chấm điểm', 'team': '', 'act': ''}


def toks(s):
    return [t for t in re.findall(r'[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+', s)]


def tr(words):
    out = []
    for w in words:
        lw = w.lower()
        if lw.isdigit():
            out.append(lw); continue
        v = W.get(lw)
        if v is None:
            v = w
        if v and (not out or out[-1] != v):
            out.append(v)
    return out


def phrase(core):
    """camelCase core name -> Vietnamese, head-first; Max/Min/number kept at the end"""
    ws = [w for w in toks(core) if w.lower() != 'adjust']; tail = []; axis = []
    for w in list(ws):
        if w.lower() in ('x', 'z', 'y', 'xz'):
            ws.remove(w); axis.append(W[w.lower()])
    while ws and (ws[-1].lower() in ('max', 'min', 'mid', 'base') or ws[-1].isdigit()):
        tail.insert(0, ws.pop())
    body = tr(list(reversed(ws))); tail = tr(tail)
    out = ' '.join(body + tail).strip() or 'giá trị'
    return out + (' (%s)' % ', '.join(dict.fromkeys(axis)) if axis else '')


def unit(name, t, v):
    n = name.lower()
    if 'debug' in n or 'test' in n:
        return 'Dùng để thử/gỡ lỗi, thường không có tác dụng khi chơi.'
    if t == 'b' or re.search(r'enable|eneble|\.use$|^use|^is[A-Z]|valid|^is', name) and (v in (0, 1, None)):
        return '1 = bật, 0 = tắt.'
    if 'debug' in n or 'test' in n:
        return 'Dùng để thử/gỡ lỗi, thường không có tác dụng khi chơi.'
    if 'frame' in n:
        return 'Khung hình (30 = 1 giây). Tăng = lâu hơn.'
    if re.search(r'sec($|[A-Z_.])|time', name):
        return 'Thời gian. Tăng = lâu hơn.'
    if re.search(r'(rate|coef|ratio)(\[\d+\])?$', n):
        return 'Hệ số. Tăng = mạnh/nhiều hơn.'
    if 'angle' in n:
        return 'Góc (độ).'
    if 'speed' in n:
        return 'Tăng = nhanh hơn.'
    if re.search(r'dist|width|length|height|range|margin', n):
        return 'Mét. Tăng = xa/rộng hơn.'
    if re.search(r'rate|coef|ratio|percent', n):
        return 'Hệ số. Tăng = mạnh/nhiều hơn.'
    if re.search(r'kind|type|mode', n):
        return 'Kiểu (số thứ tự), chỉ đổi khi biết rõ.'
    return ''


def describe(table, name, t, v):
    if table == 'act':
        return (C.get(name, phrase(name)) + ': tần suất AI chọn hành động này. Tăng = AI làm nhiều hơn.')
    if name in C:
        return C[name]
    m = re.match(r'^(\w+?)(Max|Mid|Min)(40|99)\[(\d)\]$', name)
    if m and m.group(1).endswith('ShootGage'):
        kind = ARR.get(m.group(1), m.group(1))
        lvl = {'Max': 'thanh lực đầy', 'Mid': 'thanh lực giữa', 'Min': 'thanh lực thấp'}[m.group(2)]
        return '%s, %s, cầu thủ chỉ số %s: giá trị %s của bảng lực sút. Tăng = bóng đi mạnh/cao hơn.' % (
            kind, lvl, m.group(3), int(m.group(4)) + 1)
    m = re.match(r'^manualBlendManualRateGage(Strong|Weak|Max)\[(\d)\]$', name)
    if m:
        lv = {'Strong': 'lực mạnh', 'Weak': 'lực nhẹ', 'Max': 'lực đầy'}[m.group(1)]
        return '%s: tỉ lệ chỉnh tay khi %s (mức %d). Tăng = bóng đi theo hướng bạn bấm nhiều hơn, ít tự động.' % (
            TABLE_CTX[table], lv, int(m.group(2)) + 1)
    m = re.match(r'^coef_(\w+?)\[(\d)\]$', name)
    if m:
        what = {'gk': 'thủ môn', 'pass': 'chuyền', 'shoot': 'sút', 'dribble': 'rê bóng', 'run': 'chạy chỗ',
                'receive': 'nhận bóng', 'df_base': 'phòng ngự (gốc)', 'df_1on1': 'phòng ngự 1 đối 1',
                'df_other': 'phòng ngự khác', 'df_snatch': 'cướp bóng'}.get(m.group(1), m.group(1))
        return 'Điểm trận: hệ số %s, mức %s/10. Tăng = hành động này được cộng điểm nhiều hơn.' % (what, int(m.group(2)) + 1)
    m = re.match(r'^subValue(\d+)percent$', name)
    if m:
        return 'Điểm trận: trừ điểm khi chỉ đá %s%% thời gian trận.' % m.group(1)
    parts = name.split('.'); ctx = []
    for p in parts[:-1]:
        ctx.append(STRUCT.get(p, phrase(p)))
    leaf = parts[-1]; idx = ''
    mi = re.match(r'^(.*)\[(\d+)\]$', leaf)
    if mi:
        leaf, idx = mi.group(1), ' (mức %d)' % (int(mi.group(2)) + 1)
    core, _, suf = leaf.partition('_')
    cond = SUFFIX.get(suf, phrase(suf) if suf else '')
    txt = phrase(core) + idx
    if cond:
        txt += ', ' + cond
    if ctx:
        txt = ' · '.join(c for c in ctx if c) + ': ' + txt
    elif TABLE_CTX.get(table):
        txt = TABLE_CTX[table] + ': ' + txt
    txt = txt[:1].upper() + txt[1:]
    u = unit(name, t, v)
    return (txt + '. ' + u).strip()


def main(path):
    d = json.load(open(path, encoding='utf-8'))
    for tb in d:
        tb['info'] = {str(f[0]): describe(tb['key'], f[1], f[2], f[3] if len(f) > 3 else None) for f in tb['fields']}
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


if __name__ == '__main__':
    main(sys.argv[1])
