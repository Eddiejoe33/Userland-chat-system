#!/bin/bash
# Direct Chromium wrapper to avoid snap issues

# Try to find actual chromium binary
POSSIBLE_PATHS=(
    "/usr/lib/chromium-browser/chromium-browser"
    "/usr/lib/chromium-browser/chromium"
    "/usr/lib/chromium-browser/chrome"
    "/usr/bin/chromium-browser"
)

for path in "${POSSIBLE_PATHS[@]}"; do
    if [ -f "$path" ] && [ -x "$path" ]; then
        echo "Using chromium at: $path"
        # Check if it's a script or binary
        if head -1 "$path" | grep -q "^#!"; then
            echo "It's a script, checking content..."
            head -5 "$path"
        else
            echo "It's a binary executable"
        fi
        break
    fi
done

# Alternative: Use the debian package's actual binary
echo "Checking package contents..."
dpkg -L chromium-browser | grep -E "bin/|chrome|chromium" | head -10
