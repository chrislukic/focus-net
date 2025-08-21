// Focus Net Helper - Background Script
// Intercepts blocked sites and shows friendly messages

// List of blocked domains (this would be synced with Focus Net)
let blockedDomains = [
  'facebook.com',
  'twitter.com',
  'instagram.com',
  'tiktok.com',
  'youtube.com',
  'reddit.com'
];

// Check if a domain is blocked
function isBlocked(domain) {
  return blockedDomains.some(blocked => 
    domain.includes(blocked) || domain.endsWith('.' + blocked)
  );
}

// Intercept web requests
chrome.webRequest.onBeforeRequest.addListener(
  function(details) {
    const url = new URL(details.url);
    const domain = url.hostname;
    
    if (isBlocked(domain)) {
      // Redirect to our local server
      return {
        redirectUrl: 'http://localhost:8081/?blocked=' + encodeURIComponent(domain)
      };
    }
  },
  { urls: ["<all_urls>"] },
  ["blocking"]
);

// Listen for messages from content script
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'checkBlocked') {
    const domain = request.domain;
    sendResponse({ blocked: isBlocked(domain) });
  }
});
