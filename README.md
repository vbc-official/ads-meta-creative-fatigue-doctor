# Chẩn đoán Hook Rate, Hold Rate và xử lý bão hòa Creative Fatigue

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Kho độc lập:** `vbc-official/ads-meta-creative-fatigue-doctor` | **Giấy phép:** MIT

Phân tích dữ liệu video/ảnh quảng cáo Meta bằng các chỉ số Custom Metrics (Hook Rate, Hold Rate, CTR Link, Frequency) để phát hiện sớm Creative Fatigue và đề xuất phương án làm mới nội dung chính xác.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Chẩn đoán Hook Rate, Hold Rate và xử lý bão hòa Creative Fatigue** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Chiến dịch Meta Ads đang chạy ổn định bỗng nhiên CPA tăng vọt 30%-50% và ROAS giảm dù không thay đổi targeting hay ngân sách.
- Cần đánh giá chất lượng từng video quảng cáo để biết lỗi nằm ở 3 giây đầu (Hook), phần thân giữ chân (Hold) hay lời kêu gọi (CTA/Offer).
- Đội ngũ Creative cần quy trình sản xuất biến thể định kỳ dựa trên dữ liệu thay vì làm mới cảm tính.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ads-meta-creative-fatigue-doctor` để thực hiện: Chẩn đoán Hook Rate, Hold Rate và xử lý bão hòa Creative Fatigue."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Chẩn đoán Hook Rate, Hold Rate và xử lý bão hòa Creative Fatigue."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Chẩn đoán Hook Rate, Hold Rate và xử lý bão hòa Creative Fatigue."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Hệ thống chỉ số chẩn đoán Creative trên Meta Ads Manager: 3-Second Video Plays, ThruPlays, Video Plays at 25%/50%/75%/95%/100%, Frequency.
- Cơ chế Fatigue Detection của Meta: Frequency tăng cao (> 2.5-3.0 ở nhóm Cold Prospecting) làm giảm Estimated Action Rate và đẩy CPM tăng.
- Quy trình Iteration dựa trên dữ liệu (Data-Driven Creative Iteration): cô lập biến số Hook, Body, CTA.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Dữ liệu Ads Manager theo từng Ad** | Impressions, Reach, Frequency, CPM, 3-Second Video Plays, ThruPlays (15s), Link Clicks, CTR (Link), Purchases/Leads. |
| **Ngành hàng & Thời lượng video** | Loại sản phẩm (FMCG, Mỹ phẩm, Thời trang, B2B/Dịch vụ) và độ dài video gốc (15s, 30s, 60s). |
| **Ngưỡng KPI chuẩn của tài khoản** | CPA/ROAS mục tiêu và lịch sử hiệu suất của các Ad thắng (Winning Ads) trước đây. |
| **Tài nguyên quay dựng hiện có** | File quay gốc (raw footage), B-roll, ảnh tĩnh và khả năng chỉnh sửa hook/voice-over. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Dữ liệu Ads Manager theo từng Ad": "<Impressions, Reach, Frequency, CPM, 3-Second Vid>",
  "Ngành hàng & Thời lượng video": "<Loại sản phẩm (FMCG, Mỹ phẩm, Thời trang, B2B/Dị>",
  "Ngưỡng KPI chuẩn của tài khoản": "<CPA/ROAS mục tiêu và lịch sử hiệu suất của các A>",
  "Tài nguyên quay dựng hiện có": "<File quay gốc (raw footage), B-roll, ảnh tĩnh và>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thiết lập Custom Columns đo lường sức khỏe Creative
  - Tạo các cột công thức tùy chỉnh trong Meta Ads Manager: Hook Rate (Thumbstop Ratio) = 3-Second Video Plays / Impressions; Hold Rate = ThruPlays / 3-Second Video Plays.
  - Bổ sung cột CTR (Link Click-Through Rate), CPC (Link), Frequency và Cost per Result theo từng Ad riêng lẻ trong 7 ngày và 3 ngày gần nhất.

### Bước 2: Chẩn đoán điểm nghẽn theo ma trận 4 kịch bản
  - Hook Rate < 25%: Lỗi 3 giây đầu (hình ảnh mở đầu nhàm chán, thiếu câu hỏi/vấn đề đánh trúng nỗi đau, text overlay khó đọc).
  - Hook Rate >= 30% nhưng Hold Rate < 15% (hoặc < 25% với video ngắn): Nội dung thân video dài dòng, thiếu bằng chứng/demo sản phẩm, nhịp cắt chậm.

### Bước 3: Kiểm tra dấu hiệu bão hòa (Creative Fatigue) vs Lỗi Offer/Landing Page
  - Kiểm tra Frequency: nếu Frequency ở tệp Cold > 2.8 trong 7 ngày kèm CPM tăng và CTR giảm liên tục 3 ngày -> xác nhận Creative Fatigue.
  - Nếu Hook Rate cao (>= 30%), Hold Rate tốt, CTR Link cao (>= 1.2%) nhưng không có đơn -> lỗi nằm ở Offer, Giá bán hoặc Landing Page/Inbox, không phải lỗi Creative.

### Bước 4: Thực thi ma trận nâng cấp (Creative Iteration) đúng chỗ hỏng
  - Giữ nguyên phần Body/CTA của Winning Ad, chỉ thay 3-5 biến thể Hook 3 giây đầu (visual hook, text hook, âm thanh) để hồi sinh Ad bị Fatigue.
  - Tạo phiên bản định dạng mới từ Winning Ad (chuyển Video thành Carousel/Static Image quote hoặc cắt ngắn 15s cho Reels/Stories).

### Bước 5: Thiết lập chu kỳ thay máu Creative (Creative Refresh Cadence)
  - Lên lịch đưa vào test 2-4 creative mới mỗi tuần/2 tuần tùy mức chi tiêu để luôn có Ad kế cận thay thế trước khi Ad chính chạm ngưỡng bão hòa.
  - Lưu trữ kết quả Hook/Hold/CPA vào thư viện Winning Angles để nhân bản cho các sản phẩm khác.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Hook Rate (Thumbstop Ratio) = (3-Second Video Plays / Impressions) * 100%. Chuẩn tốt >= 30%, cần sửa nếu < 20%.
- Hold Rate = (ThruPlays / 3-Second Video Plays) * 100%. Chuẩn tốt >= 25% (với video <= 30s) hoặc >= 15% (với video > 45s).
- Ngưỡng cảnh báo Creative Fatigue: Frequency 7 ngày >= 2.5 (Cold) hoặc >= 5.0 (Retargeting) kèm CTR giảm >= 20% so với tuần đầu.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Thấy Ad giảm hiệu quả liền xóa sạch làm video mới hoàn toàn từ đầu thay vì chỉ thay Hook 3 giây cho Winning Ad.
- [!] Nhầm lẫn giữa CTR (All - tính cả click xem thêm, like, comment) với CTR (Link Click-Through Rate).
- [!] Đánh giá Creative khi mẫu số hiển thị quá nhỏ (< 1.500-2.000 Impressions) khiến dữ liệu Hook Rate bị nhiễu.

### Checklist đầu ra bắt buộc
- [ ] Bảng chẩn đoán sức khỏe từng Ad (Hook Rate, Hold Rate, CTR Link, Frequency, CPA) kèm kết luận điểm nghẽn.
- [ ] Đề xuất cụ thể 3-5 phương án sửa Hook 3 giây hoặc Body cho các Ad đang yếu.
- [ ] Lịch trình Creative Refresh theo mức ngân sách hàng tuần/tháng.
- [ ] Checklist kiểm tra Custom Metrics trước mỗi phiên họp tối ưu Ads.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ads-meta-creative-fatigue-doctor.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ads-meta-creative-fatigue-doctor` (Windows) hoặc `~/.gemini/config/plugins/ads-meta-creative-fatigue-doctor` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ads-meta-creative-fatigue-doctor/` vào `.agents/skills/ads-meta-creative-fatigue-doctor` hoặc `.claude/skills/ads-meta-creative-fatigue-doctor`.

### Cấu trúc tệp trong Repository
```text
ads-meta-creative-fatigue-doctor/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ads-meta-creative-fatigue-doctor/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
