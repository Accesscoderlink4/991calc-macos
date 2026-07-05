#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
APP="$ROOT/991Calc for macOS.app"
EXEC="$APP/Contents/MacOS/Calc991Mac"
HTML="$APP/Contents/Resources/index.html"
DIST="$ROOT/dist"

cd "$ROOT"

if [[ ! -d "$APP" ]]; then
  echo "Missing app bundle: $APP" >&2
  exit 1
fi

echo "Syncing standalone HTML..."
cp "$HTML" "$ROOT/991Calc.html"

echo "Running regression tests..."
"$ROOT/scripts/test.sh"

echo "Regenerating icon..."
python3 "$ROOT/NativeApp/make_icon.py" >/dev/null
iconutil -c icns "$APP/Contents/Resources/AppIcon.iconset" -o "$APP/Contents/Resources/AppIcon.icns"

echo "Compiling native launcher..."
clang -arch arm64 -mmacosx-version-min=11.0 -fobjc-arc \
  -framework Cocoa -framework WebKit \
  "$ROOT/NativeApp/main.m" \
  -o "$EXEC"
chmod +x "$EXEC"

echo "Cleaning metadata..."
find "$APP" -name '._*' -type f -delete
rm -rf "$APP/Contents/_CodeSignature"

echo "Signing app..."
codesign --force --deep --sign - "$APP"
codesign --verify --deep --strict --verbose=2 "$APP"

echo "Creating release archive..."
mkdir -p "$DIST"
rm -f "$DIST/991Calc-for-macOS.zip"
ditto -c -k --keepParent "$APP" "$DIST/991Calc-for-macOS.zip"

echo "Done:"
file "$EXEC"
lipo -info "$EXEC"
ls -lh "$DIST/991Calc-for-macOS.zip"
