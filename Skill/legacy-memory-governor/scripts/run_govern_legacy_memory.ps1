param(
    [ValidateSet('memory', 'governance-history', 'post-governance')]
    [string]$Mode = 'memory',

    [string]$MemoryFile,

    [string]$GovernanceDir,

    [string[]]$GovernanceFile = @(),

    [string]$DbPath,

    [int]$MaxBytes = 32768,

    [int]$MemoryMaxBytes = 16384,

    [int]$MemoryMaxLines = 500,

    [int]$RetainEntries = 24,

    [int]$DigestChars = 220,

    [string]$PythonPath,

    [string]$CondaEnvName = '',

    [int]$MaxConvergencePasses = 3,

    [switch]$Apply
)

$ErrorActionPreference = 'Stop'

function Resolve-PythonCommand {
    if ($PythonPath -and (Test-Path $PythonPath)) {
        return @{
            Kind = 'python'
            Command = (Resolve-Path $PythonPath).Path
        }
    }

    $python = Get-Command python -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue
    if ($python) {
        return @{
            Kind = 'python'
            Command = $python
        }
    }

    $conda = Get-Command conda -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue
    if ($conda -and -not [string]::IsNullOrWhiteSpace($CondaEnvName)) {
        return @{
            Kind = 'conda'
            Command = $conda
        }
    }

    throw "No usable Python interpreter was found. Set -PythonPath explicitly, make 'python' available on PATH, or provide -CondaEnvName when 'conda' is available."
}

if ($Mode -eq 'memory' -and [string]::IsNullOrWhiteSpace($MemoryFile)) {
    throw "Mode=memory requires -MemoryFile."
}

if (($Mode -eq 'governance-history' -or $Mode -eq 'post-governance') -and [string]::IsNullOrWhiteSpace($GovernanceDir)) {
    throw "Mode=$Mode requires -GovernanceDir."
}

if ($Mode -eq 'post-governance' -and $MaxConvergencePasses -lt 1) {
    throw "Mode=post-governance requires -MaxConvergencePasses >= 1."
}

$pythonCommand = Resolve-PythonCommand
$scriptPath = Join-Path $PSScriptRoot 'govern_legacy_memory.py'

if (-not (Test-Path $scriptPath)) {
    throw "Missing core script: $scriptPath"
}

$resolvedDbPath = if ($DbPath) { $DbPath } else { '' }
$governanceProtectedNames = @(
    'Archived Governance History Index.md',
    'GOVERNANCE_MANIFEST.md',
    'ENVIRONMENT.md',
    'Environment.md',
    'Version-Manifest.md',
    'DEFERRED_ISSUES.md',
    'ARCH_STATE.md',
    'CHANGE_BRIEF.md',
    'COMPATIBILITY_CHECK.md',
    'TASK_SPLIT_STRATEGY.md',
    'TASK_TREE.md'
)
$residualHistoricalPatterns = @(
    [regex]'(?i)_v\d+(?:\.\d+)*(?:_|$)',
    [regex]'(?i)_TASK-[^_]+',
    [regex]'(?i)_SCOPE-[^_]+',
    [regex]'(?i)_R\d+(?:_|$)',
    [regex]'20\d{2}-\d{2}-\d{2}',
    [regex]'(?i)^REPORT[_ -]',
    [regex]'(?i)^FEEDBACK[_ -]',
    [regex]'(?i)^GOVERNANCE[_ -]REFLECTION[_ -]REPORT(?:_| |-|$)',
    [regex]'(?i)^INITIAL[_ -]RECON[_ -]REQUEST(?:_| |-|$)',
    [regex]'(?i)^SKILL[_ -]BUG[_ -]REPORT(?:_| |-|$)'
)

function Invoke-CoreJson {
    param(
        [ValidateSet('memory', 'governance-history')]
        [string]$InnerMode,

        [string]$InnerMemoryFile = '',

        [string[]]$InnerGovernanceFiles = @(),

        [switch]$InnerApply
    )

    $invokeArgs = @(
        $scriptPath,
        '--mode', $InnerMode,
        '--max-bytes', $MaxBytes,
        '--memory-max-bytes', $MemoryMaxBytes,
        '--memory-max-lines', $MemoryMaxLines,
        '--retain-entries', $RetainEntries,
        '--digest-chars', $DigestChars
    )

    if ($InnerMode -eq 'memory') {
        $invokeArgs += @('--memory-file', $InnerMemoryFile)
    }

    if ($InnerMode -eq 'governance-history') {
        $invokeArgs += @('--governance-dir', $GovernanceDir)
        foreach ($file in $InnerGovernanceFiles) {
            if (-not [string]::IsNullOrWhiteSpace($file)) {
                $invokeArgs += @('--governance-file', $file)
            }
        }
    }

    if ($resolvedDbPath) {
        $invokeArgs += @('--db-path', $resolvedDbPath)
    }

    if ($InnerApply) {
        $invokeArgs += '--apply'
    }

    if ($pythonCommand.Kind -eq 'python') {
        $output = & $pythonCommand.Command @invokeArgs
    }
    else {
        $output = & $pythonCommand.Command run --no-capture-output -n $CondaEnvName python @invokeArgs
    }

    $exitCode = $LASTEXITCODE
    $raw = (($output | ForEach-Object { $_.ToString() }) -join [Environment]::NewLine).Trim()

    if ($exitCode -ne 0) {
        throw "Core command failed for mode=$InnerMode. Output: $raw"
    }
    if ([string]::IsNullOrWhiteSpace($raw)) {
        throw "Core command produced no JSON output for mode=$InnerMode."
    }

    try {
        return $raw | ConvertFrom-Json -Depth 100
    }
    catch {
        throw "Core command returned non-JSON output for mode=$InnerMode. Output: $raw"
    }
}

function Get-RoleMemoryMaintenanceTargets {
    param(
        [string]$GovernanceRoot
    )

    $roleOrder = @{
        'L1' = 1
        'L2' = 2
        'L3' = 3
    }

    Get-ChildItem -Path $GovernanceRoot -File -Filter '*_WORKING_MEMORY.memory.md' |
        Sort-Object `
            @{ Expression = {
                    $rolePrefix = $_.BaseName.Split('_')[0].ToUpperInvariant()
                    if ($roleOrder.ContainsKey($rolePrefix)) { $roleOrder[$rolePrefix] } else { 99 }
                }
            }, `
            @{ Expression = { $_.Name } }
}

function Get-JsonIntOrZero {
    param(
        [object]$Object,
        [string]$PropertyName
    )

    if ($null -eq $Object) {
        return 0
    }
    if ($Object.PSObject.Properties.Name -contains $PropertyName) {
        return [int]$Object.$PropertyName
    }
    return 0
}

function Get-ManifestCurrentRound {
    param(
        [string]$GovernanceRoot
    )

    $manifestPath = Join-Path $GovernanceRoot 'GOVERNANCE_MANIFEST.md'
    if (-not (Test-Path $manifestPath)) {
        return ''
    }

    $manifestText = Get-Content -Raw $manifestPath
    $currentRoundMatch = [regex]::Match($manifestText, '(?m)^-\s*`?CURRENT_ROUND:\s*(R\d+)`?\s*$')
    if ($currentRoundMatch.Success) {
        return $currentRoundMatch.Groups[1].Value.ToUpperInvariant()
    }
    return ''
}

function Get-ActiveGovernanceArtifactResolvedPaths {
    param(
        [string]$GovernanceRoot
    )

    $paths = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::OrdinalIgnoreCase)
    $manifestPath = Join-Path $GovernanceRoot 'GOVERNANCE_MANIFEST.md'
    if (-not (Test-Path $manifestPath)) {
        return ,$paths
    }

    $manifestText = Get-Content -Raw $manifestPath
    $sectionMatch = [regex]::Match(
        $manifestText + [Environment]::NewLine + '## END_SECTION',
        '(?ms)^## ACTIVE_ARTIFACTS\s*(.*?)^\s*##\s+'
    )
    if (-not $sectionMatch.Success) {
        return ,$paths
    }

    $matches = [regex]::Matches($sectionMatch.Groups[1].Value, '(?m)^-\s*`?[^:`\r\n]+:\s*([^`\r\n]+?\.md)`?\s*$')
    foreach ($match in $matches) {
        $relativeText = $match.Groups[1].Value.Trim()
        if ([string]::IsNullOrWhiteSpace($relativeText)) {
            continue
        }
        if ($relativeText.ToUpperInvariant() -eq 'NONE') {
            continue
        }
        if ($relativeText -match '^(?i:Governance)[\\/]') {
            $relativeText = $relativeText -replace '^(?i:Governance)[\\/]', ''
        }
        $relativePath = $relativeText -replace '/', '\'
        $fullPath = Join-Path $GovernanceRoot $relativePath
        if (Test-Path $fullPath) {
            $null = $paths.Add((Resolve-Path $fullPath).Path)
        }
    }

    return ,$paths
}

function Test-IsResidualHistoricalGovernanceTarget {
    param(
        [System.IO.FileInfo]$FileInfo,
        [System.Collections.Generic.HashSet[string]]$ActiveArtifactPaths,
        [string]$CurrentRound
    )

    if ($FileInfo.Extension -ne '.md') {
        return $false
    }
    if ($FileInfo.Name.EndsWith('.memory.md', [System.StringComparison]::OrdinalIgnoreCase)) {
        return $false
    }
    if ($governanceProtectedNames -contains $FileInfo.Name) {
        return $false
    }

    $resolvedPath = (Resolve-Path $FileInfo.FullName).Path
    if ($ActiveArtifactPaths.Contains($resolvedPath)) {
        return $false
    }
    if (-not [string]::IsNullOrWhiteSpace($CurrentRound)) {
        $fileRoundMatch = [regex]::Match($FileInfo.BaseName, '(?i)(?:^|_)(R\d+)(?:_|$)')
        if ($fileRoundMatch.Success -and $fileRoundMatch.Groups[1].Value.ToUpperInvariant() -eq $CurrentRound) {
            return $false
        }
    }

    $relativeParent = [System.IO.Path]::GetRelativePath($GovernanceDir, $FileInfo.DirectoryName)
    if ($relativeParent -match '^(?i:Artifacts)(\\|$)') {
        return $false
    }
    if ($relativeParent -match '^(?i:\.lancedb-legacy-memory)(\\|$)') {
        return $false
    }

    foreach ($pattern in $residualHistoricalPatterns) {
        if ($pattern.IsMatch($FileInfo.BaseName)) {
            return $true
        }
    }
    return $false
}

function Get-ResidualHistoricalGovernanceTargets {
    param(
        [string]$GovernanceRoot
    )

    $activeArtifactPaths = Get-ActiveGovernanceArtifactResolvedPaths -GovernanceRoot $GovernanceRoot
    $currentRound = Get-ManifestCurrentRound -GovernanceRoot $GovernanceRoot

    Get-ChildItem -Path $GovernanceRoot -Recurse -File -Filter '*.md' |
        Where-Object { Test-IsResidualHistoricalGovernanceTarget -FileInfo $_ -ActiveArtifactPaths $activeArtifactPaths -CurrentRound $currentRound } |
        Sort-Object FullName
}

if ($Mode -eq 'post-governance') {
    $passResults = @()

    for ($pass = 1; $pass -le $MaxConvergencePasses; $pass++) {
        $governanceHistoryResult = Invoke-CoreJson -InnerMode 'governance-history' -InnerApply:$Apply

        $memoryResults = @()
        foreach ($memoryTarget in Get-RoleMemoryMaintenanceTargets -GovernanceRoot $GovernanceDir) {
            $memoryResults += Invoke-CoreJson -InnerMode 'memory' -InnerMemoryFile $memoryTarget.FullName -InnerApply:$Apply
        }

        $initialConvergenceCheck = Invoke-CoreJson -InnerMode 'governance-history'
        $operatorResidualTargets = @(Get-ResidualHistoricalGovernanceTargets -GovernanceRoot $GovernanceDir)
        $operatorResidualTargetPaths = @($operatorResidualTargets | ForEach-Object { $_.FullName })
        $operatorResidualTargetNames = @($operatorResidualTargets | ForEach-Object { $_.Name })
        $operatorResidualArchiveResult = $null

        $convergenceCheck = $initialConvergenceCheck
        if ($Apply -and $operatorResidualTargetPaths.Count -gt 0) {
            $operatorResidualArchiveResult = Invoke-CoreJson -InnerMode 'governance-history' -InnerGovernanceFiles $operatorResidualTargetPaths -InnerApply
            $convergenceCheck = Invoke-CoreJson -InnerMode 'governance-history'
        }

        $residualCandidateDocs = Get-JsonIntOrZero -Object $convergenceCheck -PropertyName 'candidate_docs'
        $residualKeptDocs = Get-JsonIntOrZero -Object $convergenceCheck -PropertyName 'kept_docs'
        $residualArchivedDocs = Get-JsonIntOrZero -Object $convergenceCheck -PropertyName 'archived_docs'
        $operatorResidualCount = $operatorResidualTargetPaths.Count
        $automaticSurfaceConverged =
            (
                $residualCandidateDocs -eq 0 -and
                $residualKeptDocs -eq 0 -and
                $residualArchivedDocs -eq 0 -and
                [string]$convergenceCheck.reason -eq 'no-historical-governance-candidates'
            ) -or
            (
                $residualArchivedDocs -eq 0 -and
                $residualCandidateDocs -eq $residualKeptDocs -and
                [string]$convergenceCheck.reason -eq 'nothing-to-archive-after-latest-retention'
            )

        $converged = ($automaticSurfaceConverged -and $operatorResidualCount -eq 0)

        $passResults += [pscustomobject]@{
            pass = $pass
            governance_history = $governanceHistoryResult
            memory_passes = $memoryResults
            residual_surface_review = [pscustomobject]@{
                candidate_count = $operatorResidualCount
                candidate_files = $operatorResidualTargetNames
                archive_result = $operatorResidualArchiveResult
            }
            initial_convergence_check = $initialConvergenceCheck
            convergence_check = $convergenceCheck
            converged = $converged
        }

        if (-not $Apply -or $converged) {
            break
        }
    }

    $finalPass = $passResults[-1]
    $finalCheck = $finalPass.convergence_check
    $finalResult = [pscustomobject]@{
        status = $(if (-not $Apply) { 'dry-run' } elseif ($finalPass.converged) { 'applied' } else { 'applied-needs-followup' })
        mode = 'post-governance'
        governance_dir = (Resolve-Path $GovernanceDir).Path
        db_file = [string]$finalCheck.db_file
        apply = [bool]$Apply
        max_convergence_passes = $MaxConvergencePasses
        executed_passes = $passResults.Count
        converged = [bool]$finalPass.converged
        final_reason = $(if (-not $Apply -and $finalPass.residual_surface_review.candidate_count -gt 0) { 'residual-surface-candidates-detected' } elseif ($Apply -and -not $finalPass.converged -and $finalPass.residual_surface_review.candidate_count -gt 0) { 'residual-surface-candidates-remain' } else { [string]$finalCheck.reason })
        residual_candidate_docs = Get-JsonIntOrZero -Object $finalCheck -PropertyName 'candidate_docs'
        residual_kept_docs = Get-JsonIntOrZero -Object $finalCheck -PropertyName 'kept_docs'
        residual_archived_docs = Get-JsonIntOrZero -Object $finalCheck -PropertyName 'archived_docs'
        residual_surface_candidate_count = [int]$finalPass.residual_surface_review.candidate_count
        residual_surface_candidate_files = @($finalPass.residual_surface_review.candidate_files)
        passes = $passResults
    }

    $finalResult | ConvertTo-Json -Depth 100
    exit 0
}

$singleResult = if ($Mode -eq 'memory') {
    Invoke-CoreJson -InnerMode 'memory' -InnerMemoryFile $MemoryFile -InnerApply:$Apply
}
else {
    Invoke-CoreJson -InnerMode 'governance-history' -InnerGovernanceFiles $GovernanceFile -InnerApply:$Apply
}

$singleResult | ConvertTo-Json -Depth 100
exit 0
