#requires -Version 5.1
[CmdletBinding()]
param([string]$DocsDir,[switch]$CheckOnly)
$ErrorActionPreference = 'Stop'
$source = $PSScriptRoot
$list = Join-Path $source 'files.sha256'
if (-not $DocsDir) { $DocsDir = [Environment]::GetFolderPath('MyDocuments') }
if (-not $DocsDir) { throw '문서 폴더를 찾을 수 없습니다.' }
$game = [IO.Path]::Combine([IO.Path]::GetFullPath($DocsDir),'Paradox Interactive','Hearts of Iron IV')
$mods = Join-Path $game 'mod'
$dst = Join-Path $mods 'tfrkp_hongnak'
$launcher = $dst + '.mod'
$bak = Join-Path $game ('HN-backups\' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + [guid]::NewGuid().ToString('N').Substring(0,6))
$old = @(
    'common/scripted_effects/TFRKPHN_cho_curtain.txt',
    'common/scripted_localisation/TFRKPHN_cho_curtain.txt',
    'common/scripted_triggers/TFRKPHN_cho_curtain.txt',
    'events/TFRKPHN_cho_curtain_events.txt',
    'events/TFRKPHN_cho_promise_events.txt',
    'events/TFRKPHN_cho_succession_events.txt',
    'localisation/korean/TFRKPHN_cho_curtain_l_korean.yml',
    'localisation/korean/TFRKPHN_cho_farewell_l_korean.yml',
    'localisation/korean/TFRKPHN_cho_promise_l_korean.yml',
    'localisation/korean/TFRKPHN_cho_succession_l_korean.yml',
    'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_cho_7172_l_korean.yml',
    'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_cho_7173_l_korean.yml',
    'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_cho_7174_l_korean.yml',
    'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_cho_7285_l_korean.yml',
    'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_cho_7894_l_korean.yml',
    'interface/TFRKPHN_nk.gui',
    'common/scripted_guis/TFRKPHN_nk_scripted_guis.txt',
    'interface/TFRKPHN_bj.gui',
    'common/scripted_guis/TFRKPHN_bj_scripted_guis.txt',
    'common/decisions/categories/TFRKPHN_bj_decision_categories.txt'
)
if (-not [IO.File]::Exists($list)) { throw 'ZIP을 새 폴더에 모두 풀어 주세요.' }
if ((Get-FileHash -LiteralPath $list -Algorithm SHA256).Hash -ne '42a2702f83771495782e9096271c4c9ff070a881f095c7eb7a511c77d3910714') { throw '파일 목록이 바뀌었습니다. ZIP을 다시 풀어 주세요.' }
if (-not $CheckOnly -and (Get-Process -Name 'hoi4','dowser','Paradox Launcher','Paradox Launcher v2' -ErrorAction SilentlyContinue)) { throw 'HOI4와 Paradox 런처를 완전히 종료하세요.' }
$files = [IO.File]::ReadAllLines($list)
$alg = [Security.Cryptography.SHA256]::Create()
function Get-HNHash([string]$file) {
    $stream = [IO.File]::OpenRead($file)
    try { return [BitConverter]::ToString($alg.ComputeHash($stream)).Replace('-','') }
    finally { $stream.Dispose() }
}
$plan = [Collections.Generic.List[object]]::new()
$written = [Collections.Generic.List[object]]::new()
function Add-HNChange([string]$rel,[string]$src,[string]$hash,[string]$op) {
    $target = [IO.Path]::Combine($mods,$rel)
    $prev = [IO.Path]::Combine($bak,$rel)
    $exists = [IO.File]::Exists($target)
    if ($exists -and (([IO.File]::GetAttributes($target) -band [IO.FileAttributes]::ReparsePoint) -ne 0)) { throw "연결 파일을 확인하세요. $target" }
    $plan.Add([pscustomobject]@{Target=$target;Prev=$prev;Exists=$exists;Src=$src;Hash=$hash;Op=$op})
}
try {
    Write-Host "홍낙 final170 + 조원진 0.60 통합판  $dst" -ForegroundColor Cyan
    Write-Host '설치 파일과 기존 파일을 대조합니다.'
    $n = 0
    foreach ($line in $files) {
        $rel = $line.Substring(66)
        $hash = $line.Substring(0,64)
        $src = [IO.Path]::Combine($source,$rel)
        $target = [IO.Path]::Combine($dst,$rel)
        if ((Get-HNHash $src) -ne $hash) { throw "압축 해제 오류  $rel" }
        if (-not $CheckOnly -and ((-not [IO.File]::Exists($target)) -or ((Get-HNHash $target) -ne $hash))) {
            Add-HNChange "tfrkp_hongnak\$rel" $src $hash 'copy'
        }
        $n++
        if (($n % 500) -eq 0) { Write-Host "검사 중  $n / $($files.Length)" }
    }
    if ($CheckOnly) { Write-Host "검사 완료  $n"; return }
    foreach ($rel in $old) {
        if ([IO.File]::Exists([IO.Path]::Combine($dst,$rel))) { Add-HNChange "tfrkp_hongnak\$rel" '' '' 'retire' }
    }
    $body = [IO.File]::ReadAllText((Join-Path $source 'descriptor.mod')).TrimEnd() + [Environment]::NewLine + 'path="' + $dst.Replace('\','/') + '"' + [Environment]::NewLine
    if ((-not [IO.File]::Exists($launcher)) -or ([IO.File]::ReadAllText($launcher).Trim() -ne $body.Trim())) {
        Add-HNChange 'tfrkp_hongnak.mod' '' '' 'register'
    }
    if ($plan.Count -eq 0) { Write-Host '기존 홍낙에 이미 0.60이 설치돼 있습니다.' -ForegroundColor Green; return }
    Write-Host "변경할 파일  $($plan.Count)개"
    [IO.Directory]::CreateDirectory($bak) | Out-Null
    Write-Host "변경 전 백업  $bak"
    foreach ($c in $plan) {
        if ($c.Exists) {
            [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($c.Prev)) | Out-Null
            [IO.File]::Copy($c.Target,$c.Prev,$false)
            if ((Get-HNHash $c.Target) -ne (Get-HNHash $c.Prev)) { throw "백업 검사 실패  $($c.Target)" }
        }
    }
    try {
        foreach ($c in $plan) {
            [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($c.Target)) | Out-Null
            $written.Add($c)
            if ($c.Op -eq 'retire') {
                [IO.File]::Delete($c.Target)
            } elseif ($c.Op -eq 'register') {
                [IO.File]::WriteAllText($c.Target,$body,[Text.UTF8Encoding]::new($false))
                if ([IO.File]::ReadAllText($c.Target) -cne $body) { throw '런처 등록 실패' }
            } else {
                [IO.File]::Copy($c.Src,$c.Target,$c.Exists)
                if ((Get-HNHash $c.Target) -ne $c.Hash) { throw "설치 검사 실패  $($c.Target)" }
            }
            if (($written.Count % 500) -eq 0) { Write-Host "설치 중  $($written.Count) / $($plan.Count)" }
        }
    } catch {
        $reason = $_.Exception.Message
        $failed = 0
        for ($j = $written.Count - 1; $j -ge 0; $j--) {
            $c = $written[$j]
            try {
                if ($c.Exists) {
                    if ((-not [IO.File]::Exists($c.Target)) -or ((Get-HNHash $c.Target) -ne (Get-HNHash $c.Prev))) {
                        [IO.File]::Copy($c.Prev,$c.Target,$true)
                    }
                } elseif ([IO.File]::Exists($c.Target)) { [IO.File]::Delete($c.Target) }
            } catch { $failed++; Write-Warning "복구 확인 필요  $($c.Target)" }
        }
        throw "설치 실패  $reason  복구 실패 $failed 개  백업 $bak"
    }
    Write-Host 'TFRKP Hong Nak 0.60 설치 완료' -ForegroundColor Green
    Write-Host '기존 TFRKP Hong Nak을 켜고 별도 Cho 시험판과 Public 버전은 끄세요.'
} finally { $alg.Dispose() }
