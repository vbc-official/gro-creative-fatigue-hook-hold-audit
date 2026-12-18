<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-creative-fatigue-hook-hold-audit.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-creative-fatigue-hook-hold-audit'
)

$ErrorActionPreference = 'Stop'
$SkillId = '332'
$SkillSlug = 'gro-creative-fatigue-hook-hold-audit'
$RepoUrl = 'https://github.com/vbc-official/gro-creative-fatigue-hook-hold-audit.git'

$RequiredInputs = @(
    @{ Field = 'Ad-Level Time Series (14-30d)'; Detail = 'Daily or weekly Impressions, Spend, Frequency, CPM, CTR (all & outbound), 3s Video Plays, ThruPlays, and CPA.' },
    @{ Field = 'Platform & Placement Mix'; Detail = 'Breakdown across Reels/TikTok, Feed, and Stories to spot placement-specific decay.' },
    @{ Field = 'Active Creative Assets'; Detail = 'Links or IDs to the video/static creatives currently receiving > 10% of spend.' },
    @{ Field = 'Landing Page Conversion Rate'; Detail = 'Post-click CVR and bounce rate per ad URL to isolate creative fatigue from landing-page decay.' }
)
$Checklist = @(
    'Ad-level diagnostic table with Hook Rate, Hold Rate, Outbound CTR, Frequency, and Fatigue Status.',
    'Week-over-week decay chart for top 5 spenders.',
    'Actionable creative iteration brief (Hook Swap vs. Body Rewrite vs. Full Retirement).',
    'Weekly creative health alert thresholds configured in reporting.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Auditing Hook Rate, Hold Rate, and Frequency to Fix Creative Fatigue'
            Category = 'Growth, Paid Ads & CRO'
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
