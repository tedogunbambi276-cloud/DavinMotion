#!/bin/sh
set -eu
SOURCE="$(dirname "$(readlink -f "$0")")"
: "${HOME:?HOME is not set}"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
TARGET="$HOME/.local/opt/davinmotion"
BIN="$HOME/.local/bin"
DESKTOP="$DATA/applications/davinmotion.desktop"
ICON="$DATA/icons/hicolor/256x256/apps/davinmotion.png"
MIME="$DATA/mime/packages/davinmotion.xml"

refresh() {
    if command -v update-desktop-database >/dev/null 2>&1; then update-desktop-database -q "$DATA/applications" 2>/dev/null || true; fi
    if command -v update-mime-database >/dev/null 2>&1; then update-mime-database "$DATA/mime" >/dev/null 2>&1 || true; fi
    if command -v gtk-update-icon-cache >/dev/null 2>&1; then gtk-update-icon-cache -q -t "$DATA/icons/hicolor" >/dev/null 2>&1 || true; fi
}

case "${1:-}" in
    --uninstall)
        rm -rf "$TARGET" "${XDG_CACHE_HOME:-$HOME/.cache}/davinmotion"
        rm -f "$DESKTOP" "$ICON" "$MIME"
        if [ -L "$BIN/davinmotion" ]; then rm -f "$BIN/davinmotion"; fi
        refresh
        echo "DavinMotion was removed. Your projects stay in ${XDG_DATA_HOME:-$HOME/.local/share}/davinmotion."
        exit 0
        ;;
    "") ;;
    *)
        echo "usage: $0 [--uninstall]" >&2
        exit 2
        ;;
esac

if [ ! -x "$SOURCE/bin/DavinMotion" ]; then
    echo "Run install.sh from the unpacked DavinMotion folder." >&2
    exit 1
fi
case "$TARGET" in
    *[\"\`\$\\%]*)
        echo "Your home folder path has a character a menu entry cannot hold. Start DavinMotion with $SOURCE/bin/davinmotion.sh instead." >&2
        exit 1
        ;;
esac

if [ "$SOURCE" != "$TARGET" ]; then
    mkdir -p "$(dirname "$TARGET")"
    rm -rf "$TARGET.new"
    cp -a "$SOURCE" "$TARGET.new"
    rm -rf "$TARGET"
    mv "$TARGET.new" "$TARGET"
fi
chmod 755 "$TARGET/bin/DavinMotion" "$TARGET/bin/davinmotion.sh" "$TARGET/install.sh"

mkdir -p "$(dirname "$DESKTOP")" "$(dirname "$ICON")" "$(dirname "$MIME")" "$BIN"
cp "$TARGET/lib/DavinMotion.png" "$ICON"
cat > "$DESKTOP" <<EOF
[Desktop Entry]
Type=Application
Name=DavinMotion
Comment=Video and motion graphics editor
Exec="$TARGET/bin/davinmotion.sh" %F
Icon=$ICON
Categories=AudioVideo;Video;
MimeType=application/x-davinmotion-project;
StartupWMClass=app-absentmotion-pc-MainKt
Terminal=false
EOF
cat > "$MIME" <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/x-davinmotion-project">
    <comment>DavinMotion project</comment>
    <glob pattern="*.absproj"/>
    <glob pattern="*.amproj"/>
  </mime-type>
</mime-info>
EOF
ln -sf "$TARGET/bin/davinmotion.sh" "$BIN/davinmotion"
refresh

echo "DavinMotion is installed in $TARGET."
echo "Start it from your app menu, or run: $BIN/davinmotion"
echo "Remove it with: $TARGET/install.sh --uninstall"
