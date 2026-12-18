#!/usr/bin/env python3
"""Python runner and input validator for ads-meta-creative-fatigue-doctor."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "128",
  "slug": "ads-meta-creative-fatigue-doctor",
  "title": "Chẩn đoán Hook Rate, Hold Rate và xử lý bão hòa Creative Fatigue",
  "description": "Phân tích dữ liệu video/ảnh quảng cáo Meta bằng các chỉ số Custom Metrics (Hook Rate, Hold Rate, CTR Link, Frequency) để phát hiện sớm Creative Fatigue và đề xuất phương án làm mới nội dung chính xác.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dữ liệu Ads Manager theo từng Ad",
      "detail": "Impressions, Reach, Frequency, CPM, 3-Second Video Plays, ThruPlays (15s), Link Clicks, CTR (Link), Purchases/Leads."
    },
    {
      "field": "Ngành hàng & Thời lượng video",
      "detail": "Loại sản phẩm (FMCG, Mỹ phẩm, Thời trang, B2B/Dịch vụ) và độ dài video gốc (15s, 30s, 60s)."
    },
    {
      "field": "Ngưỡng KPI chuẩn của tài khoản",
      "detail": "CPA/ROAS mục tiêu và lịch sử hiệu suất của các Ad thắng (Winning Ads) trước đây."
    },
    {
      "field": "Tài nguyên quay dựng hiện có",
      "detail": "File quay gốc (raw footage), B-roll, ảnh tĩnh và khả năng chỉnh sửa hook/voice-over."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết lập Custom Columns đo lường sức khỏe Creative",
      "actions": [
        "Tạo các cột công thức tùy chỉnh trong Meta Ads Manager: Hook Rate (Thumbstop Ratio) = 3-Second Video Plays / Impressions; Hold Rate = ThruPlays / 3-Second Video Plays.",
        "Bổ sung cột CTR (Link Click-Through Rate), CPC (Link), Frequency và Cost per Result theo từng Ad riêng lẻ trong 7 ngày và 3 ngày gần nhất."
      ]
    },
    {
      "stepTitle": "Chẩn đoán điểm nghẽn theo ma trận 4 kịch bản",
      "actions": [
        "Hook Rate < 25%: Lỗi 3 giây đầu (hình ảnh mở đầu nhàm chán, thiếu câu hỏi/vấn đề đánh trúng nỗi đau, text overlay khó đọc).",
        "Hook Rate >= 30% nhưng Hold Rate < 15% (hoặc < 25% với video ngắn): Nội dung thân video dài dòng, thiếu bằng chứng/demo sản phẩm, nhịp cắt chậm."
      ]
    },
    {
      "stepTitle": "Kiểm tra dấu hiệu bão hòa (Creative Fatigue) vs Lỗi Offer/Landing Page",
      "actions": [
        "Kiểm tra Frequency: nếu Frequency ở tệp Cold > 2.8 trong 7 ngày kèm CPM tăng và CTR giảm liên tục 3 ngày -> xác nhận Creative Fatigue.",
        "Nếu Hook Rate cao (>= 30%), Hold Rate tốt, CTR Link cao (>= 1.2%) nhưng không có đơn -> lỗi nằm ở Offer, Giá bán hoặc Landing Page/Inbox, không phải lỗi Creative."
      ]
    },
    {
      "stepTitle": "Thực thi ma trận nâng cấp (Creative Iteration) đúng chỗ hỏng",
      "actions": [
        "Giữ nguyên phần Body/CTA của Winning Ad, chỉ thay 3-5 biến thể Hook 3 giây đầu (visual hook, text hook, âm thanh) để hồi sinh Ad bị Fatigue.",
        "Tạo phiên bản định dạng mới từ Winning Ad (chuyển Video thành Carousel/Static Image quote hoặc cắt ngắn 15s cho Reels/Stories)."
      ]
    },
    {
      "stepTitle": "Thiết lập chu kỳ thay máu Creative (Creative Refresh Cadence)",
      "actions": [
        "Lên lịch đưa vào test 2-4 creative mới mỗi tuần/2 tuần tùy mức chi tiêu để luôn có Ad kế cận thay thế trước khi Ad chính chạm ngưỡng bão hòa.",
        "Lưu trữ kết quả Hook/Hold/CPA vào thư viện Winning Angles để nhân bản cho các sản phẩm khác."
      ]
    }
  ],
  "rules": [
    "Hook Rate (Thumbstop Ratio) = (3-Second Video Plays / Impressions) * 100%. Chuẩn tốt >= 30%, cần sửa nếu < 20%.",
    "Hold Rate = (ThruPlays / 3-Second Video Plays) * 100%. Chuẩn tốt >= 25% (với video <= 30s) hoặc >= 15% (với video > 45s).",
    "Ngưỡng cảnh báo Creative Fatigue: Frequency 7 ngày >= 2.5 (Cold) hoặc >= 5.0 (Retargeting) kèm CTR giảm >= 20% so với tuần đầu."
  ],
  "pitfalls": [
    "Thấy Ad giảm hiệu quả liền xóa sạch làm video mới hoàn toàn từ đầu thay vì chỉ thay Hook 3 giây cho Winning Ad.",
    "Nhầm lẫn giữa CTR (All - tính cả click xem thêm, like, comment) với CTR (Link Click-Through Rate).",
    "Đánh giá Creative khi mẫu số hiển thị quá nhỏ (< 1.500-2.000 Impressions) khiến dữ liệu Hook Rate bị nhiễu."
  ],
  "checklist": [
    "Bảng chẩn đoán sức khỏe từng Ad (Hook Rate, Hold Rate, CTR Link, Frequency, CPA) kèm kết luận điểm nghẽn.",
    "Đề xuất cụ thể 3-5 phương án sửa Hook 3 giây hoặc Body cho các Ad đang yếu.",
    "Lịch trình Creative Refresh theo mức ngân sách hàng tuần/tháng.",
    "Checklist kiểm tra Custom Metrics trước mỗi phiên họp tối ưu Ads."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
