#requires -Version 5.1
[CmdletBinding()]
param([string]$DocsDir, [switch]$CheckOnly)
$ErrorActionPreference = 'Stop'
$folder = 'HongNak170_Cho060'
$source = Join-Path $PSScriptRoot $folder
$list = Join-Path $PSScriptRoot 'files.sha256'
if (-not [IO.File]::Exists($list) -or -not [IO.Directory]::Exists($source)) { throw 'ZIP을 전부 푼 후 install.bat을 실행하세요.' }
if ((Get-FileHash -LiteralPath $list -Algorithm SHA256).Hash -ne '8bcb53a5eedde4b702e92a8f40f5855b919aa8c6d1990f52a05a9409a72fae33') { throw '파일 목록 오류. ZIP을 다시 풀어 주세요.' }
if (-not $DocsDir) { $DocsDir = [Environment]::GetFolderPath('MyDocuments') }
if (-not $DocsDir) { throw '문서 폴더를 찾을 수 없습니다.' }
$mods = [IO.Path]::Combine([IO.Path]::GetFullPath($DocsDir),'Paradox Interactive','Hearts of Iron IV','mod')
$dst = Join-Path $mods 'HongNak170_Cho060_Public'
$launcher = $dst + '.mod'
$stage = Join-Path $mods ('.HN-' + [guid]::NewGuid().ToString('N').Substring(0,9))
$files = [IO.File]::ReadAllLines($list)
function Check-Tree([string]$root) {
    $alg = [Security.Cryptography.SHA256]::Create()
    try {
        foreach ($line in $files) {
            $file = [IO.Path]::Combine($root,$line.Substring(66))
            $stream = [IO.File]::OpenRead($file)
            try { $hash = [BitConverter]::ToString($alg.ComputeHash($stream)).Replace('-','') }
            finally { $stream.Dispose() }
            if ($hash -ne $line.Substring(0,64)) { throw "파일 검증 실패  $file" }
        }
    } finally { $alg.Dispose() }
}
if ($CheckOnly) { Check-Tree $source; Write-Host '검사 완료'; return }
if (Get-Process -Name 'hoi4','dowser','Paradox Launcher','Paradox Launcher v2' -ErrorAction SilentlyContinue) { throw 'HOI4와 Paradox 런처를 종료하세요.' }
[IO.Directory]::CreateDirectory($mods) | Out-Null
if ([IO.Directory]::Exists($dst)) {
    Write-Host '동일 버전 설치 확인 중...'
    Check-Tree $dst
} else {
    Write-Host '홍낙 170 + 조원진 0.60 설치 중...'
    [IO.Directory]::CreateDirectory($stage) | Out-Null
    try {
        $i = 0
        foreach ($line in $files) {
            $rel = $line.Substring(66)
            $target = [IO.Path]::Combine($stage,$rel)
            [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($target)) | Out-Null
            [IO.File]::Copy([IO.Path]::Combine($source,$rel),$target,$false)
            $i++
            if (($i % 1000) -eq 0) { Write-Host "$i / $($files.Length)" }
        }
        Write-Host '파일 검사 중...'
        Check-Tree $stage
        [IO.Directory]::Move($stage,$dst)
    } finally {
        if ([IO.Directory]::Exists($stage)) { [IO.Directory]::Delete($stage,$true) }
    }
}
$body = [IO.File]::ReadAllText((Join-Path $dst 'descriptor.mod')).TrimEnd() + "`r`n" + 'path="' + $dst.Replace('\','/') + '"' + "`r`n"
if ([IO.File]::Exists($launcher)) {
    if ([IO.File]::ReadAllText($launcher).Trim() -ne $body.Trim()) { throw "다른 등록 파일이 있습니다. 기존 파일은 유지했습니다. $launcher" }
} else {
    [IO.File]::WriteAllText($launcher,$body,[Text.UTF8Encoding]::new($false))
}
Write-Host "설치 완료  $dst" -ForegroundColor Green
Write-Host '플레이세트에서 이전 홍낙 모드를 모두 끄세요.' -ForegroundColor Yellow
Write-Host 'The Fire Rises > The Fire Rises: Korea Plus > HongNak 170 - Cho 0.60 Public' -ForegroundColor Cyan
Write-Host '기존 저장 게임은 복사본으로 열고 하루 진행하세요. 새 게임에서는 조원진 당선 시 자동 전환됩니다.'
