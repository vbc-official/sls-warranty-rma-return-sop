#!/usr/bin/env python3
"""Python runner and input validator for sls-warranty-rma-return-sop."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "198",
  "slug": "sls-warranty-rma-return-sop",
  "title": "Quy trình tiếp nhận bảo hành, đổi trả hàng hóa (RMA) minh bạch",
  "description": "Chuẩn hóa quy trình tiếp nhận, thẩm định, xử lý bảo hành và đổi trả hàng hóa (RMA - Return Merchandise Authorization) đảm bảo tuân thủ Luật Bảo vệ quyền lợi người tiêu dùng, minh bạch thời gian xử lý và ngăn chặn gian lận đổi trả.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Danh mục sản phẩm & Chính sách bảo hành",
      "detail": "Thời hạn bảo hành, điều kiện được đổi mới (ví dụ: 7-30 ngày đầu), các trường hợp từ chối bảo hành."
    },
    {
      "field": "Kênh tiếp nhận yêu cầu",
      "detail": "Website, App, Zalo CSKH, Cửa hàng trực tiếp hoặc qua Sàn TMĐT."
    },
    {
      "field": "Quy trình logistics hoàn hàng",
      "detail": "Đơn vị vận chuyển thu hồi, bên chịu phí ship hai chiều, tiêu chuẩn quay video mở hộp (Unboxing)."
    },
    {
      "field": "SLA xử lý nội bộ",
      "detail": "Thời gian tối đa kiểm tra hàng hoàn, thời gian sửa chữa bảo hành và thời hạn chuyển khoản hoàn tiền."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Công bố chính sách bảo hành/đổi trả minh bạch",
      "actions": [
        "Quy định rõ điều kiện đổi trả (còn tem/hộp, lỗi nhà sản xuất vs đổi ý cá nhân), thời hạn áp dụng và bên chịu chi phí vận chuyển.",
        "Đảm bảo các quy định phù hợp với Luật Bảo vệ quyền lợi người tiêu dùng (không đặt điều khoản tước bỏ quyền lợi hợp pháp của khách)."
      ]
    },
    {
      "stepTitle": "Tiếp nhận yêu cầu và cấp mã RMA (Return Merchandise Authorization)",
      "actions": [
        "CSKH kiểm tra thông tin đơn hàng/số Serial và thu thập bằng chứng ban đầu (ảnh/video mô tả lỗi) qua biểu mẫu chuẩn.",
        "Cấp mã theo dõi RMA duy nhất cho khách hàng và hướng dẫn đóng gói gửi trả hoặc đặt bưu tá thu hồi tận nơi."
      ]
    },
    {
      "stepTitle": "Kiểm tra hàng hoàn và thẩm định kỹ thuật (QC Inspection)",
      "actions": [
        "Bộ phận Kho/Kỹ thuật quay video quá trình mở hộp kiểm tra hàng hoàn đối chiếu với mã RMA để tránh tranh chấp mất phụ kiện/tráo hàng.",
        "Phân loại kết quả trong vòng <= 24-48 giờ làm việc kể từ khi nhận hàng: Đủ điều kiện đổi mới, Cần sửa chữa bảo hành, hoặc Từ chối (kèm bằng chứng rõ ràng)."
      ]
    },
    {
      "stepTitle": "Thực thi phương án xử lý và hoàn tiền đúng SLA",
      "actions": [
        "Xuất hàng đổi mới hoặc sửa chữa theo đúng cam kết; nếu thời gian bảo hành kéo dài quá quy định, cung cấp sản phẩm dùng tạm hoặc phương án thay thế thỏa thuận.",
        "Thực hiện hoàn tiền (Refund) qua đúng phương thức thanh toán ban đầu trong thời hạn cam kết (ví dụ: 1-3 ngày làm việc) và gửi biên lai xác nhận."
      ]
    },
    {
      "stepTitle": "Đồng bộ kho hàng, kế toán và phân tích tỷ lệ lỗi",
      "actions": [
        "Cập nhật trạng thái hàng hoàn (hàng tốt nhập lại kho bán, hàng lỗi chuyển kho chờ sửa/hủy) và xử lý điều chỉnh hóa đơn/công nợ.",
        "Thống kê Tỷ lệ đổi trả (Return Rate) theo từng SKU và nhà cung cấp để loại bỏ lô hàng kém chất lượng."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ đổi trả (Return Rate) = (Số đơn/sản phẩm bị trả lại / Tổng số đơn/sản phẩm đã bán) x 100%.",
    "Nguyên tắc Quay video đồng kiểm: 100% kiện hàng hoàn về kho phải được mở dưới camera giám sát có đọc rõ mã RMA và mã vận đơn.",
    "SLA Hoàn tiền chuẩn: <= 3 ngày làm việc sau khi hàng hoàn được xác nhận đạt điều kiện kiểm tra."
  ],
  "pitfalls": [
    "Đổ toàn bộ gánh nặng chứng minh lên khách hàng hoặc giữ hàng bảo hành cả tháng trời không cập nhật tiến độ.",
    "Hoàn tiền chậm trễ 15-30 ngày khiến khách hàng mất kiên nhẫn và bóc phốt trên mạng xã hội.",
    "Không quay video mở hộp hàng hoàn tại kho nên không có bằng chứng khi gặp trường hợp khách gửi trả gạch đá hoặc hàng cũ tráo đổi."
  ],
  "checklist": [
    "Tài liệu Chính sách Bảo hành & Đổi trả công khai (dễ hiểu, tuân thủ Luật BVQLNTD).",
    "Lưu đồ quy trình RMA 5 bước liên thông CSKH - Kho - Kỹ thuật - Kế toán.",
    "Mẫu Biểu mẫu tiếp nhận RMA và Bộ thông báo cập nhật trạng thái tự động cho khách.",
    "Checklist kiểm tra hàng hoàn tại kho (QC) và Báo cáo tỷ lệ lỗi theo SKU."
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
