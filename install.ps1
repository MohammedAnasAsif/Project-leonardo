$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
$runtime=Split-Path (Split-Path (Split-Path (Get-Command node).Source))
$python=Join-Path $runtime 'python/pythonw.exe'
if (!(Test-Path $python)) { throw 'Codex Python runtime missing' }
$name='Project-Leonardo-Worker'
$target=Join-Path $PSScriptRoot '.local/runner'
New-Item -ItemType Directory -Force -Path $target | Out-Null
Copy-Item worker.py,discovery.py,release.py,editor.py,creative.py,studio.py -Destination $target
@{git=(Get-Command git).Source;ffmpeg=(Get-ChildItem lib/imageio_ffmpeg/binaries/*.exe | Select-Object -First 1).FullName} | ConvertTo-Json | Set-Content .local/config.json -Encoding utf8
$action=New-ScheduledTaskAction -Execute $python -Argument ('-I "' + $target + '\worker.py"') -WorkingDirectory $PSScriptRoot
$trigger=New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(15) -RepetitionInterval (New-TimeSpan -Minutes 15)
$options=New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 12)
$user=New-ScheduledTaskPrincipal -UserId ([System.Security.Principal.WindowsIdentity]::GetCurrent().Name) -LogonType Interactive -RunLevel Limited
$existing=Get-ScheduledTask -TaskName $name -ErrorAction SilentlyContinue
if ($existing -and $existing.Actions.WorkingDirectory -ne $PSScriptRoot){throw 'Task name belongs to another workspace'}
Register-ScheduledTask -TaskName $name -Principal $user -Action $action -Trigger $trigger -Settings $options -Force
Start-ScheduledTask -TaskName $name
