// Focus Net Helper - Content Script
// Detects blocked sites and shows friendly messages

// Check if current page is blocked
function checkIfBlocked() {
    const domain = window.location.hostname;
    
    chrome.runtime.sendMessage({action: 'checkBlocked', domain: domain}, function(response) {
        if (response && response.blocked) {
            showBlockedMessage();
        }
    });
}

// Show friendly blocked message
function showBlockedMessage() {
    // Remove existing content
    document.body.innerHTML = '';
    
    // Create blocked message
    const message = `
        <div style="
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
        ">
            <div style="
                text-align: center;
                background: rgba(255, 255, 255, 0.1);
                padding: 3rem;
                border-radius: 20px;
                backdrop-filter: blur(10px);
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                max-width: 500px;
                margin: 20px;
            ">
                <div style="font-size: 4rem; margin-bottom: 1rem;">🔒</div>
                <h1 style="margin: 0 0 1rem 0; font-size: 2.5rem; font-weight: 300;">Site Blocked</h1>
                <p style="margin: 0 0 2rem 0; font-size: 1.2rem; opacity: 0.9; line-height: 1.6;">
                    This site has been blocked by Focus Net to help you stay focused and productive.
                </p>
                
                <div style="
                    background: rgba(255, 255, 255, 0.2);
                    padding: 1rem;
                    border-radius: 10px;
                    margin: 1rem 0;
                    font-family: monospace;
                    font-size: 0.9rem;
                ">
                    <strong>Blocked Domain:</strong> ${window.location.hostname}<br>
                    <strong>Time:</strong> ${new Date().toLocaleString()}<br>
                    <strong>Status:</strong> Focus Mode Active
                </div>
                
                <p style="margin: 0 0 2rem 0; font-size: 1.2rem; opacity: 0.9; line-height: 1.6;">
                    To unblock sites, use the Focus Net tray icon or run: <code>python focus_net.py</code>
                </p>
                
                <div style="margin-top: 2rem; font-size: 0.9rem; opacity: 0.7;">
                    Focus Net - Stay focused, stay productive
                </div>
            </div>
        </div>
    `;
    
    document.body.innerHTML = message;
}

// Run check when page loads
checkIfBlocked();

