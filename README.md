# Quy trình tiếp nhận bảo hành, đổi trả hàng hóa (RMA) minh bạch

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-warranty-rma-return-sop` | **Giấy phép:** MIT

Chuẩn hóa quy trình tiếp nhận, thẩm định, xử lý bảo hành và đổi trả hàng hóa (RMA - Return Merchandise Authorization) đảm bảo tuân thủ Luật Bảo vệ quyền lợi người tiêu dùng, minh bạch thời gian xử lý và ngăn chặn gian lận đổi trả.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy trình tiếp nhận bảo hành, đổi trả hàng hóa (RMA) minh bạch** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khách hàng phàn nàn quy trình bảo hành, đổi trả rườm rà, mất nhiều tuần chờ đợi không rõ trạng thái.
- Doanh nghiệp bán lẻ/TMĐT/thiết bị gặp tình trạng nhân viên tự ý từ chối hoặc duyệt đổi trả cảm tính, hoặc bị khách lợi dụng chính sách để gian lận.
- Cần xây dựng SOP chuẩn (RMA Workflow) liên thông giữa CSKH, Kho vận, Kỹ thuật và Kế toán hoàn tiền.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-warranty-rma-return-sop` để thực hiện: Quy trình tiếp nhận bảo hành, đổi trả hàng hóa (RMA) minh bạch."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy trình tiếp nhận bảo hành, đổi trả hàng hóa (RMA) minh bạch."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy trình tiếp nhận bảo hành, đổi trả hàng hóa (RMA) minh bạch."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 (quy định về trách nhiệm bảo hành sản phẩm, hàng hóa có khuyết tật, cung cấp sản phẩm thay thế hoặc hoàn tiền khi quá hạn bảo hành).
- Quy định về hóa đơn điều chỉnh/hóa đơn trả lại hàng và hoàn thuế GTGT khi phát sinh trả hàng.
- Quy trình RMA chuẩn: Yêu cầu cấp mã RMA -> Kiểm tra điều kiện & Niêm phong -> Thẩm định kỹ thuật -> Đổi mới/Sửa chữa/Hoàn tiền -> Cập nhật kho.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Danh mục sản phẩm & Chính sách bảo hành** | Thời hạn bảo hành, điều kiện được đổi mới (ví dụ: 7-30 ngày đầu), các trường hợp từ chối bảo hành. |
| **Kênh tiếp nhận yêu cầu** | Website, App, Zalo CSKH, Cửa hàng trực tiếp hoặc qua Sàn TMĐT. |
| **Quy trình logistics hoàn hàng** | Đơn vị vận chuyển thu hồi, bên chịu phí ship hai chiều, tiêu chuẩn quay video mở hộp (Unboxing). |
| **SLA xử lý nội bộ** | Thời gian tối đa kiểm tra hàng hoàn, thời gian sửa chữa bảo hành và thời hạn chuyển khoản hoàn tiền. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Danh mục sản phẩm & Chính sách bảo hành": "<Thời hạn bảo hành, điều kiện được đổi mới (ví dụ>",
  "Kênh tiếp nhận yêu cầu": "<Website, App, Zalo CSKH, Cửa hàng trực tiếp hoặc>",
  "Quy trình logistics hoàn hàng": "<Đơn vị vận chuyển thu hồi, bên chịu phí ship hai>",
  "SLA xử lý nội bộ": "<Thời gian tối đa kiểm tra hàng hoàn, thời gian s>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Công bố chính sách bảo hành/đổi trả minh bạch
  - Quy định rõ điều kiện đổi trả (còn tem/hộp, lỗi nhà sản xuất vs đổi ý cá nhân), thời hạn áp dụng và bên chịu chi phí vận chuyển.
  - Đảm bảo các quy định phù hợp với Luật Bảo vệ quyền lợi người tiêu dùng (không đặt điều khoản tước bỏ quyền lợi hợp pháp của khách).

### Bước 2: Tiếp nhận yêu cầu và cấp mã RMA (Return Merchandise Authorization)
  - CSKH kiểm tra thông tin đơn hàng/số Serial và thu thập bằng chứng ban đầu (ảnh/video mô tả lỗi) qua biểu mẫu chuẩn.
  - Cấp mã theo dõi RMA duy nhất cho khách hàng và hướng dẫn đóng gói gửi trả hoặc đặt bưu tá thu hồi tận nơi.

### Bước 3: Kiểm tra hàng hoàn và thẩm định kỹ thuật (QC Inspection)
  - Bộ phận Kho/Kỹ thuật quay video quá trình mở hộp kiểm tra hàng hoàn đối chiếu với mã RMA để tránh tranh chấp mất phụ kiện/tráo hàng.
  - Phân loại kết quả trong vòng <= 24-48 giờ làm việc kể từ khi nhận hàng: Đủ điều kiện đổi mới, Cần sửa chữa bảo hành, hoặc Từ chối (kèm bằng chứng rõ ràng).

### Bước 4: Thực thi phương án xử lý và hoàn tiền đúng SLA
  - Xuất hàng đổi mới hoặc sửa chữa theo đúng cam kết; nếu thời gian bảo hành kéo dài quá quy định, cung cấp sản phẩm dùng tạm hoặc phương án thay thế thỏa thuận.
  - Thực hiện hoàn tiền (Refund) qua đúng phương thức thanh toán ban đầu trong thời hạn cam kết (ví dụ: 1-3 ngày làm việc) và gửi biên lai xác nhận.

### Bước 5: Đồng bộ kho hàng, kế toán và phân tích tỷ lệ lỗi
  - Cập nhật trạng thái hàng hoàn (hàng tốt nhập lại kho bán, hàng lỗi chuyển kho chờ sửa/hủy) và xử lý điều chỉnh hóa đơn/công nợ.
  - Thống kê Tỷ lệ đổi trả (Return Rate) theo từng SKU và nhà cung cấp để loại bỏ lô hàng kém chất lượng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tỷ lệ đổi trả (Return Rate) = (Số đơn/sản phẩm bị trả lại / Tổng số đơn/sản phẩm đã bán) x 100%.
- Nguyên tắc Quay video đồng kiểm: 100% kiện hàng hoàn về kho phải được mở dưới camera giám sát có đọc rõ mã RMA và mã vận đơn.
- SLA Hoàn tiền chuẩn: <= 3 ngày làm việc sau khi hàng hoàn được xác nhận đạt điều kiện kiểm tra.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đổ toàn bộ gánh nặng chứng minh lên khách hàng hoặc giữ hàng bảo hành cả tháng trời không cập nhật tiến độ.
- [!] Hoàn tiền chậm trễ 15-30 ngày khiến khách hàng mất kiên nhẫn và bóc phốt trên mạng xã hội.
- [!] Không quay video mở hộp hàng hoàn tại kho nên không có bằng chứng khi gặp trường hợp khách gửi trả gạch đá hoặc hàng cũ tráo đổi.

### Checklist đầu ra bắt buộc
- [ ] Tài liệu Chính sách Bảo hành & Đổi trả công khai (dễ hiểu, tuân thủ Luật BVQLNTD).
- [ ] Lưu đồ quy trình RMA 5 bước liên thông CSKH - Kho - Kỹ thuật - Kế toán.
- [ ] Mẫu Biểu mẫu tiếp nhận RMA và Bộ thông báo cập nhật trạng thái tự động cho khách.
- [ ] Checklist kiểm tra hàng hoàn tại kho (QC) và Báo cáo tỷ lệ lỗi theo SKU.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-warranty-rma-return-sop.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-warranty-rma-return-sop` (Windows) hoặc `~/.gemini/config/plugins/sls-warranty-rma-return-sop` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-warranty-rma-return-sop/` vào `.agents/skills/sls-warranty-rma-return-sop` hoặc `.claude/skills/sls-warranty-rma-return-sop`.

### Cấu trúc tệp trong Repository
```text
sls-warranty-rma-return-sop/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-warranty-rma-return-sop/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
