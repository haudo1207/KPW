$ErrorActionPreference = "Stop"
$xlsx = (Resolve-Path "TinhTay_De20.xlsx").Path
$excel = New-Object -ComObject Excel.Application
$excel.Visible = $false
$excel.DisplayAlerts = $false
try {
    $wb = $excel.Workbooks.Open($xlsx)
    $excel.CalculateFullRebuild()
    $ws = $wb.Sheets.Item("Buoc2_Jaccard")
    for ($r=6; $r -le 8; $r++) {
        $a = $ws.Cells.Item($r,1).Text
        $inter = $ws.Cells.Item($r,2).Text
        $union = $ws.Cells.Item($r,3).Text
        $jac = $ws.Cells.Item($r,4).Text
        Write-Output "$a inter=$inter union=$union jaccard=$jac"
    }
    $wb.Save()
    $wb.Close($false)
} finally {
    $excel.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($excel) | Out-Null
}
