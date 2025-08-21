# Simple test to check if sites are blocked via DNS
Write-Host "Testing Focus Net blocking via DNS resolution..." -ForegroundColor Green

# Test sites to check
$testSites = @("facebook.com", "twitter.com", "youtube.com", "google.com")

foreach ($site in $testSites) {
    Write-Host "`nTesting $site..." -ForegroundColor Yellow
    
    try {
        # Try to resolve the domain
        $dnsResult = Resolve-DnsName -Name $site -ErrorAction Stop
        
        # Check if it resolves to localhost (blocked)
        $isBlocked = $false
        foreach ($ip in $dnsResult.IPAddress) {
            if ($ip -eq "127.0.0.1" -or $ip -eq "::1") {
                $isBlocked = $true
                break
            }
        }
        
        if ($isBlocked) {
            Write-Host "  DNS Resolution: BLOCKED - IP: $($dnsResult.IPAddress)" -ForegroundColor Green
            Write-Host "  Site is BLOCKED" -ForegroundColor Green
        } else {
            Write-Host "  DNS Resolution: NOT BLOCKED - IP: $($dnsResult.IPAddress)" -ForegroundColor Red
            Write-Host "  Site is NOT blocked" -ForegroundColor Red
        }
        
    } catch {
        Write-Host "  DNS Resolution: FAILED - $($_.Exception.Message)" -ForegroundColor Red
    }
}

Write-Host "`nTest completed!" -ForegroundColor Green
Write-Host "Press any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
