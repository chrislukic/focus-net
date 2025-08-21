# Test script to check if sites are blocked
Write-Host "Testing Focus Net blocking functionality..." -ForegroundColor Green

# Test sites to check
$testSites = @("facebook.com", "twitter.com", "youtube.com", "google.com")

foreach ($site in $testSites) {
    Write-Host "`nTesting $site..." -ForegroundColor Yellow
    
    try {
        # Try to resolve the domain
        $dnsResult = Resolve-DnsName -Name $site -ErrorAction Stop
        Write-Host "  DNS Resolution: SUCCESS - IP: $($dnsResult.IPAddress)" -ForegroundColor Green
        
        # Try to make a web request
        $response = Invoke-WebRequest -Uri "http://$site" -TimeoutSec 5 -ErrorAction Stop
        Write-Host "  Web Request: SUCCESS - Status: $($response.StatusCode)" -ForegroundColor Green
        Write-Host "  Site is NOT blocked" -ForegroundColor Red
        
    } catch [System.Net.WebException] {
        if ($_.Exception.Message -like "*timeout*" -or $_.Exception.Message -like "*connection refused*") {
            Write-Host "  Web Request: FAILED - Connection refused/timeout" -ForegroundColor Yellow
            Write-Host "  Site appears to be BLOCKED" -ForegroundColor Green
        } else {
            Write-Host "  Web Request: FAILED - $($_.Exception.Message)" -ForegroundColor Red
        }
    } catch {
        Write-Host "  DNS Resolution: FAILED - $($_.Exception.Message)" -ForegroundColor Red
        Write-Host "  Site appears to be BLOCKED" -ForegroundColor Green
    }
}

Write-Host "`nTest completed!" -ForegroundColor Green
Write-Host "Press any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
