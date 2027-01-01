#requires -Version 5.1
[CmdletBinding()]
param(
    [string]$Package,
    [string]$DocsDir,
    [switch]$Launch,
    [switch]$CheckOnly
)
$ErrorActionPreference = 'Stop'
$privateDigest = '41f7352b36d0a871774b690e2b83169b6f6da5aa29151862992a1cf44b81ee5a'
$publicDigest = '063fca059a7f2956681fa86aeb13fa46811cd0448e021dfbc68dae91cb6dee81'
function Get-ChoDigest([string]$Path) {
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash
}
function Assert-ChoClosed {
    if (Get-Process -Name 'hoi4','dowser','Paradox Launcher','Paradox Launcher v2' -ErrorAction SilentlyContinue) {
        throw 'HOI4와 Paradox 런처를 완전히 종료하고 다시 실행하세요.'
    }
}
function Test-ChoPayload([string]$Root) {
    foreach ($item in $hashes.GetEnumerator()) {
        $file = Join-Path $Root $item.Key
        if (-not [IO.File]::Exists($file) -or (Get-ChoDigest $file) -ne $item.Value) {
            throw "파일이 없거나 내용이 다릅니다. $($item.Key)"
        }
    }
}
if (-not $DocsDir) { $DocsDir = [Environment]::GetFolderPath('MyDocuments') }
if (-not $DocsDir) { throw '문서 폴더를 찾지 못했습니다. -DocsDir 로 문서 경로를 지정하세요.' }
$game = [IO.Path]::Combine([IO.Path]::GetFullPath($DocsDir),'Paradox Interactive','Hearts of Iron IV')
$mods = Join-Path $game 'mod'
$token = (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + ([guid]::NewGuid().ToString('N').Substring(0,8))
$stage = Join-Path $game ('.cho-stage-' + $token)
$backup = Join-Path $game ('Cho86-backups\' + $token)
$temp = Join-Path ([IO.Path]::GetTempPath()) ('Cho059-' + $token)
$source = $PSScriptRoot
$createdStage = $false
$createdTemp = $false
try {
    if (-not $Package -and -not [IO.File]::Exists((Join-Path $source 'Cho059.sha256'))) {
        foreach ($zipName in @('Cho_059_Play.zip','Cho_86_Style.zip')) {
            $next = Join-Path $source $zipName
            if ([IO.File]::Exists($next)) { $Package = $next; break }
        }
        if (-not $Package) { throw '설치 ZIP을 이 스크립트와 같은 폴더에 두거나 압축을 풀고 그 안의 설치 파일을 실행하세요.' }
    }
    if ($Package) {
        $archive = Get-Item -LiteralPath $Package
        if ($archive.Extension -ne '.zip') { throw '설치 ZIP 경로를 확인하세요.' }
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        [IO.Directory]::CreateDirectory($temp) | Out-Null
        $createdTemp = $true
        [IO.Compression.ZipFile]::ExtractToDirectory($archive.FullName,$temp)
        $source = $temp
    }
    $manifest = Join-Path $source 'Cho059.sha256'
    $digest = Get-ChoDigest $manifest
    if ($digest -eq $privateDigest) { $edition = '개인용, 엔딩곡 포함' }
    elseif ($digest -eq $publicDigest) { $edition = '공개용, 음원 제외' }
    else { throw '조원진 편 0.59용 파일 목록을 확인할 수 없습니다. ZIP을 다시 확인하세요.' }
    $hashes = @{}
    foreach ($line in [IO.File]::ReadAllLines($manifest)) {
        if ($line -match '^([A-Fa-f0-9]{64})  (Cho86[.]mod|Cho86/[a-zA-Z0-9_./-]+)$') {
            $hashes.Add($Matches[2],$Matches[1])
        } else { throw "파일 목록 오류 $line" }
    }
    Test-ChoPayload $source
    Write-Host "Cho86 0.59 ($edition)  $($hashes.Count)개 파일 검증 완료" -ForegroundColor Green
    Write-Host "설치 위치  $mods"
    $installed = @{}
    if ([IO.Directory]::Exists($mods)) {
        foreach ($mod in (Get-ChildItem -LiteralPath $mods -Filter '*.mod' -File)) {
            $data = [IO.File]::ReadAllText($mod.FullName)
            if ($data -match '(?m)^\s*name\s*=\s*"([^"]+)"') { $installed[$Matches[1]] = $mod.Name }
        }
    }
    foreach ($name in @('The Fire Rises','The Fire Rises: Korea Plus','TFRKP Hong Nak')) {
        if (-not $installed.ContainsKey($name)) { Write-Warning "런처 등록을 확인하세요. $name" }
    }
    if ($CheckOnly) { return }
    Assert-ChoClosed
    [IO.Directory]::CreateDirectory($mods) | Out-Null
    [IO.Directory]::CreateDirectory($stage) | Out-Null
    $createdStage = $true
    foreach ($rel in $hashes.Keys) {
        $target = Join-Path $stage $rel
        [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($target)) | Out-Null
        [IO.File]::Copy((Join-Path $source $rel),$target)
    }
    Test-ChoPayload $stage
    $targets = @('Cho86','Cho86.mod')
    $old = @()
    foreach ($entry in $targets) {
        $path = Join-Path $mods $entry
        if (Test-Path -LiteralPath $path) {
            $info = Get-Item -LiteralPath $path -Force
            if (($info.Attributes -band [IO.FileAttributes]::ReparsePoint) -or ($info.PSIsContainer -ne ($entry -eq 'Cho86'))) {
                throw "특수 경로 또는 형식이 다른 파일이라 중지합니다. $path"
            }
            $old += $entry
        }
    }
    if ($old.Count) {
        [IO.Directory]::CreateDirectory($backup) | Out-Null
        Write-Host "기존 시험판 백업  $backup"
    }
    Assert-ChoClosed
    $saved = @()
    $copied = @()
    try {
        foreach ($entry in $old) {
            Move-Item -LiteralPath (Join-Path $mods $entry) -Destination (Join-Path $backup $entry)
            $saved += $entry
        }
        foreach ($entry in $targets) {
            Move-Item -LiteralPath (Join-Path $stage $entry) -Destination (Join-Path $mods $entry)
            $copied += $entry
        }
        Test-ChoPayload $mods
    } catch {
        $reason = $_.Exception.Message
        foreach ($entry in $copied) {
            Move-Item -LiteralPath (Join-Path $mods $entry) -Destination (Join-Path $stage $entry) -ErrorAction Continue
        }
        foreach ($entry in $saved) {
            $original = Join-Path $mods $entry
            if (-not (Test-Path -LiteralPath $original)) {
                Move-Item -LiteralPath (Join-Path $backup $entry) -Destination $original -ErrorAction Continue
            }
        }
        throw "설치 실패. 기존 파일의 복구 상태를 확인하세요. $backup  $reason"
    }
    Write-Host '조원진 편 설치 완료. 런처에서 다음 순서로 켜세요.' -ForegroundColor Green
    Write-Host 'The Fire Rises > The Fire Rises: Korea Plus > TFRKP Hong Nak > HongNak Cho 86 Test'
    Write-Host '조원진 취임 후 복사한 한국 저장본에서 처음 한 번만 실행하세요. event chogovtest.1 KOR'
    Write-Warning '첫 선택지는 기존 국가중점 기록을 교체합니다. 이미 시험판을 시작했다면 재실행하지 마세요.'
    if ($Launch) {
        try { Start-Process -FilePath 'steam://rungameid/394360' }
        catch { Write-Warning '설치는 끝났습니다. Steam에서 Hearts of Iron IV를 직접 실행하세요.' }
    }
} finally {
    if ($createdStage -and [IO.Directory]::Exists($stage)) { Remove-Item -LiteralPath $stage -Force -Recurse -ErrorAction SilentlyContinue }
    if ($createdTemp -and [IO.Directory]::Exists($temp)) { Remove-Item -LiteralPath $temp -Force -Recurse -ErrorAction SilentlyContinue }
}
