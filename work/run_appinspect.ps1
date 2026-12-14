param([string]$Package, [switch]$Offline)
$ErrorActionPreference='Stop'
$projectRoot=Split-Path -Parent $PSScriptRoot
$validator=Join-Path $projectRoot '.venv/Scripts/splunk-appinspect.exe'
if(-not(Test-Path -LiteralPath $validator)){throw 'Install splunk-appinspect in the project .venv before running this script.'}
$python=Join-Path $projectRoot '.venv/Scripts/python.exe'
$version=(& $python -c "import configparser,sys; c=configparser.ConfigParser(); c.read(sys.argv[1],encoding='utf-8-sig'); print(c['launcher']['version'])" (Join-Path $projectRoot 'soc_login_review/default/app.conf')).Trim()
if(-not $Package){$Package=Join-Path $projectRoot "dist/soc_login_review-$version.tar.gz"}
# Native libmagic cannot load its database from some Unicode Windows paths.
# Stage the installed, unmodified package in an ASCII temporary directory.
$supportPath=Join-Path $env:TEMP 'login-review-appinspect-support'
# Case-sensitive: under Turkish culture a case-insensitive match folds 'I' to dotless 'ı'.
if($supportPath -cmatch '[^\x00-\x7F]'){throw 'AppInspect requires an ASCII temporary path for libmagic.'}
New-Item -ItemType Directory -Path $supportPath -Force | Out-Null
Copy-Item -LiteralPath (Join-Path $projectRoot '.venv/Lib/site-packages/magic') -Destination $supportPath -Recurse -Force
$oldPythonPath=$env:PYTHONPATH
$env:PYTHONPATH=$supportPath
& $python -c "import magic; print(magic.from_buffer(b'plain text sample'))"
if($LASTEXITCODE -ne 0){$env:PYTHONPATH=$oldPythonPath; throw 'libmagic smoke check failed.'}
$report=Join-Path $projectRoot 'dist/appinspect-local.json'
$inspectArgs=@('inspect',$Package,'--mode','test','--output-file',$report,'--data-format','json')
if($Offline){$inspectArgs+='--skip-trusted-libraries-update'}
try { & $validator @inspectArgs; $validatorExit=$LASTEXITCODE }
finally { $env:PYTHONPATH=$oldPythonPath }
if(Test-Path -LiteralPath $report){
    & (Join-Path $projectRoot '.venv/Scripts/python.exe') (Join-Path $PSScriptRoot 'check_appinspect_report.py') $report
    if($LASTEXITCODE -ne 0){exit $LASTEXITCODE}
}
if($validatorExit -ne 0){exit $validatorExit}
if(-not(Test-Path -LiteralPath $report)){throw 'Validator did not create its report.'}
