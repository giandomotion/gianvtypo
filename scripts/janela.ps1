param([string]$Log,[int]$Total,[string]$Pasta,[string]$Titulo)
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$i=Get-Date
$f=New-Object Windows.Forms.Form -Property @{Text=$Titulo;Width=460;Height=190;TopMost=$true;FormBorderStyle='FixedDialog';MaximizeBox=$false}
$t=New-Object Windows.Forms.Label -Property @{Text=$Titulo;Left=16;Top=12;Width=420;Font=New-Object Drawing.Font('Segoe UI',11,[Drawing.FontStyle]::Bold)}
$b=New-Object Windows.Forms.ProgressBar -Property @{Left=16;Top=44;Width=410;Height=22;Maximum=1000}
$l=New-Object Windows.Forms.Label -Property @{Left=16;Top=74;Width=420;Text='Preparando...';Font=New-Object Drawing.Font('Segoe UI',10)}
$a=New-Object Windows.Forms.Button -Property @{Text='Abrir pasta';Left=16;Top=104;Width=110}
$a.Add_Click({Start-Process explorer.exe $Pasta});$f.Controls.AddRange(@($t,$b,$l,$a))
$q=New-Object Windows.Forms.Timer -Property @{Interval=1500}
$q.Add_Tick({$x=Get-Content $Log -Raw -Encoding UTF8 -ErrorAction SilentlyContinue;if(-not $x){return}
 if($x -match '(?m)^FALHOU'){$l.Text='Falhou. Veja o log.';$q.Stop();return}
 $m=[regex]::Matches($x,"(\d+)/$Total (\d+) ms")
 if($x -match '(?m)^PRONTO'){$b.Value=1000;$l.Text='100%  pronto às '+(Get-Date -Format 'HH:mm');$q.Stop();if($Titulo -notmatch 'final'){$z=New-Object Windows.Forms.Timer -Property @{Interval=20000};$z.Add_Tick({$f.Close()});$z.Start()}}
 elseif($m.Count){$n=[int]$m[$m.Count-1].Groups[1].Value;$ms=[int]$m[$m.Count-1].Groups[2].Value;$p=$n/$Total;$b.Value=[int]($p*960);$fim=(Get-Date).AddMilliseconds(($Total-$n)*$ms+40000);$l.Text=('{0:P0}  termina por volta das {1:HH:mm}' -f ($p*.96),$fim)}})
$q.Start();[void]$f.ShowDialog()
