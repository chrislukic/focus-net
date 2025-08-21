# Focus Net Browser Extension

This browser extension works with Focus Net to show friendly blocking messages instead of browser errors.

## Installation

### Chrome/Edge:
1. Open Chrome and go to `chrome://extensions/`
2. Enable "Developer mode" (toggle in top right)
3. Click "Load unpacked"
4. Select the `browser_extension` folder
5. The extension will appear in your extensions list

### Firefox:
1. Open Firefox and go to `about:debugging`
2. Click "This Firefox"
3. Click "Load Temporary Add-on"
4. Select the `manifest.json` file in the `browser_extension` folder

## Usage

Once installed, the extension will:
- Automatically detect when you visit blocked sites
- Show a friendly "Site Blocked" message instead of browser errors
- Work with both HTTP and HTTPS sites
- No more "connection not private" warnings!

## Configuration

The extension reads blocked domains from your Focus Net configuration. To update the list:
1. Edit `focus_net.toml` to add/remove sites
2. Reload the extension in your browser

## Troubleshooting

- If the extension doesn't work, try reloading it
- Make sure Focus Net is running with the tray application
- Check that sites are actually blocked in your hosts file

