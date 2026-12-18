<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-meta-creative-fatigue-doctor.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-meta-creative-fatigue-doctor'
)

$ErrorActionPreference = 'Stop'
$SkillId = '128'
$SkillSlug = 'ads-meta-creative-fatigue-doctor'
$RepoUrl = 'https://github.com/vbc-official/ads-meta-creative-fatigue-doctor.git'

$RequiredInputs = @(
    @{ Field = 'Dữ liệu Ads Manager theo từng Ad'; Detail = 'Impressions, Reach, Frequency, CPM, 3-Second Video Plays, ThruPlays (15s), Link Clicks, CTR (Link), Purchases/Leads.' },
    @{ Field = 'Ngành hàng & Thời lượng video'; Detail = 'Loại sản phẩm (FMCG, Mỹ phẩm, Thời trang, B2B/Dịch vụ) và độ dài video gốc (15s, 30s, 60s).' },
    @{ Field = 'Ngưỡng KPI chuẩn của tài khoản'; Detail = 'CPA/ROAS mục tiêu và lịch sử hiệu suất của các Ad thắng (Winning Ads) trước đây.' },
    @{ Field = 'Tài nguyên quay dựng hiện có'; Detail = 'File quay gốc (raw footage), B-roll, ảnh tĩnh và khả năng chỉnh sửa hook/voice-over.' }
)
$Checklist = @(
    'Bảng chẩn đoán sức khỏe từng Ad (Hook Rate, Hold Rate, CTR Link, Frequency, CPA) kèm kết luận điểm nghẽn.',
    'Đề xuất cụ thể 3-5 phương án sửa Hook 3 giây hoặc Body cho các Ad đang yếu.',
    'Lịch trình Creative Refresh theo mức ngân sách hàng tuần/tháng.',
    'Checklist kiểm tra Custom Metrics trước mỗi phiên họp tối ưu Ads.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chẩn đoán Hook Rate, Hold Rate và xử lý bão hòa Creative Fatigue'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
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
