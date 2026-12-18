#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="198"
SKILL_SLUG="sls-warranty-rma-return-sop"
REPO_URL="https://github.com/vbc-official/sls-warranty-rma-return-sop.git"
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
  printf '  - %s: %s\n' "Danh mục sản phẩm & Chính sách bảo hành" "Thời hạn bảo hành, điều kiện được đổi mới (ví dụ: 7-30 ngày đầu), các trường hợp từ chối bảo hành."
  printf '  - %s: %s\n' "Kênh tiếp nhận yêu cầu" "Website, App, Zalo CSKH, Cửa hàng trực tiếp hoặc qua Sàn TMĐT."
  printf '  - %s: %s\n' "Quy trình logistics hoàn hàng" "Đơn vị vận chuyển thu hồi, bên chịu phí ship hai chiều, tiêu chuẩn quay video mở hộp (Unboxing)."
  printf '  - %s: %s\n' "SLA xử lý nội bộ" "Thời gian tối đa kiểm tra hàng hoàn, thời gian sửa chữa bảo hành và thời hạn chuyển khoản hoàn tiền."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tài liệu Chính sách Bảo hành & Đổi trả công khai (dễ hiểu, tuân thủ Luật BVQLNTD)."
  printf '%s\n' "2. [ ] Lưu đồ quy trình RMA 5 bước liên thông CSKH - Kho - Kỹ thuật - Kế toán."
  printf '%s\n' "3. [ ] Mẫu Biểu mẫu tiếp nhận RMA và Bộ thông báo cập nhật trạng thái tự động cho khách."
  printf '%s\n' "4. [ ] Checklist kiểm tra hàng hoàn tại kho (QC) và Báo cáo tỷ lệ lỗi theo SKU."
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
