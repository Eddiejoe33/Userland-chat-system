#!/bin/bash
echo "=== FINAL Geckodriver Fix for ARM ==="
cd /tmp

# Clean previous attempts
rm -f geckodriver* *.tar.gz *.deb 2>/dev/null

echo "1. Attempting to download latest ARM geckodriver..."

# Method 1: Try latest release
echo "   Trying latest release..."
wget -q https://github.com/mozilla/geckodriver/releases/latest/download/geckodriver-linux-armv7l.tar.gz 2>/dev/null

if [ ! -f geckodriver-linux-armv7l.tar.gz ]; then
    echo "   Latest failed, trying specific versions..."
    
    # Method 2: Try specific versions that exist
    for version in "0.35.0" "0.34.0" "0.33.0" "0.32.2"; do
        echo "   Trying v$version..."
        wget -q "https://github.com/mozilla/geckodriver/releases/download/v${version}/geckodriver-v${version}-linux-armv7l.tar.gz" 2>/dev/null
        if [ -f geckodriver-v${version}-linux-armv7l.tar.gz ]; then
            mv geckodriver-v${version}-linux-armv7l.tar.gz geckodriver.tar.gz
            echo "   ✓ Downloaded v$version"
            break
        fi
    done
fi

# If still no file, use alternative source
if [ ! -f geckodriver.tar.gz ] && [ ! -f geckodriver-linux-armv7l.tar.gz ]; then
    echo "   All GitHub downloads failed, using alternative..."
    
    # Download from Ubuntu repo
    wget -q http://ports.ubuntu.com/pool/universe/g/geckodriver/geckodriver_0.35.0-1_armhf.deb 2>/dev/null
    if [ -f geckodriver_*.deb ]; then
        echo "   Downloaded .deb package"
        sudo dpkg -i geckodriver_*.deb 2>/dev/null
        echo "   Installed from .deb"
        
        # Test
        if geckodriver --version 2>/dev/null; then
            echo "✓ Geckodriver installed from .deb"
            exit 0
        fi
    fi
fi

# Extract and install if we have a tar.gz
if [ -f geckodriver.tar.gz ] || [ -f geckodriver-linux-armv7l.tar.gz ]; then
    echo "2. Extracting..."
    
    if [ -f geckodriver.tar.gz ]; then
        tar -xzf geckodriver.tar.gz
    else
        tar -xzf geckodriver-linux-armv7l.tar.gz
    fi
    
    chmod +x geckodriver
    
    echo "3. Installing..."
    sudo mv geckodriver /usr/local/bin/ 2>/dev/null || \
    sudo cp geckodriver /usr/local/bin/ 2>/dev/null || \
    { sudo mkdir -p /usr/local/bin && sudo cp geckodriver /usr/local/bin/; }
    
    echo "4. Verifying..."
    if geckodriver --version 2>/dev/null; then
        echo "   ✓ Geckodriver installed successfully"
        echo "   Version: $(geckodriver --version 2>/dev/null | head -1)"
        
        # Check architecture
        echo "   Architecture:"
        file /usr/local/bin/geckodriver
    else
        echo "   ✗ Geckodriver not working"
        echo "   Try: sudo apt install libgtk-3-0 libdbus-glib-1-2"
    fi
else
    echo "❌ Could not download geckodriver"
    echo "   Manual download required:"
    echo "   1. Visit: https://github.com/mozilla/geckodriver/releases"
    echo "   2. Look for file with 'linux-armv7l' in name"
    echo "   3. Download and extract manually"
fi

echo "=== Script complete ==="
