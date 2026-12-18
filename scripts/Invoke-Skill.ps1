<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-warranty-rma-return-sop.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-warranty-rma-return-sop'
)

$ErrorActionPreference = 'Stop'
$SkillId = '198'
$SkillSlug = 'sls-warranty-rma-return-sop'
$RepoUrl = 'https://github.com/vbc-official/sls-warranty-rma-return-sop.git'

$RequiredInputs = @(
    @{ Field = 'Danh mục sản phẩm & Chính sách bảo hành'; Detail = 'Thời hạn bảo hành, điều kiện được đổi mới (ví dụ: 7-30 ngày đầu), các trường hợp từ chối bảo hành.' },
    @{ Field = 'Kênh tiếp nhận yêu cầu'; Detail = 'Website, App, Zalo CSKH, Cửa hàng trực tiếp hoặc qua Sàn TMĐT.' },
    @{ Field = 'Quy trình logistics hoàn hàng'; Detail = 'Đơn vị vận chuyển thu hồi, bên chịu phí ship hai chiều, tiêu chuẩn quay video mở hộp (Unboxing).' },
    @{ Field = 'SLA xử lý nội bộ'; Detail = 'Thời gian tối đa kiểm tra hàng hoàn, thời gian sửa chữa bảo hành và thời hạn chuyển khoản hoàn tiền.' }
)
$Checklist = @(
    'Tài liệu Chính sách Bảo hành & Đổi trả công khai (dễ hiểu, tuân thủ Luật BVQLNTD).',
    'Lưu đồ quy trình RMA 5 bước liên thông CSKH - Kho - Kỹ thuật - Kế toán.',
    'Mẫu Biểu mẫu tiếp nhận RMA và Bộ thông báo cập nhật trạng thái tự động cho khách.',
    'Checklist kiểm tra hàng hoàn tại kho (QC) và Báo cáo tỷ lệ lỗi theo SKU.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quy trình tiếp nhận bảo hành, đổi trả hàng hóa (RMA) minh bạch'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
