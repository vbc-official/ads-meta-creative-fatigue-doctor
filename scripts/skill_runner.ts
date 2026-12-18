import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
