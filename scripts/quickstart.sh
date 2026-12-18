#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="128"
SKILL_SLUG="ads-meta-creative-fatigue-doctor"
REPO_URL="https://github.com/vbc-official/ads-meta-creative-fatigue-doctor.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Dữ liệu Ads Manager theo từng Ad" "Impressions, Reach, Frequency, CPM, 3-Second Video Plays, ThruPlays (15s), Link Clicks, CTR (Link), Purchases/Leads."
  printf '  - %s: %s\n' "Ngành hàng & Thời lượng video" "Loại sản phẩm (FMCG, Mỹ phẩm, Thời trang, B2B/Dịch vụ) và độ dài video gốc (15s, 30s, 60s)."
  printf '  - %s: %s\n' "Ngưỡng KPI chuẩn của tài khoản" "CPA/ROAS mục tiêu và lịch sử hiệu suất của các Ad thắng (Winning Ads) trước đây."
  printf '  - %s: %s\n' "Tài nguyên quay dựng hiện có" "File quay gốc (raw footage), B-roll, ảnh tĩnh và khả năng chỉnh sửa hook/voice-over."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng chẩn đoán sức khỏe từng Ad (Hook Rate, Hold Rate, CTR Link, Frequency, CPA) kèm kết luận điểm nghẽn."
  printf '%s\n' "2. [ ] Đề xuất cụ thể 3-5 phương án sửa Hook 3 giây hoặc Body cho các Ad đang yếu."
  printf '%s\n' "3. [ ] Lịch trình Creative Refresh theo mức ngân sách hàng tuần/tháng."
  printf '%s\n' "4. [ ] Checklist kiểm tra Custom Metrics trước mỗi phiên họp tối ưu Ads."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
