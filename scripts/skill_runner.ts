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
