#!/bin/bash
# Records one terminal-demo GIF for a single agent.
# Usage: record_demo.sh <agent-slug> <command-text> <excerpt-md-path> <footer-text> <out-gif-path>
set -euo pipefail
export PATH="$PATH:/root/.cargo/bin:/root/go/bin"

SLUG="$1"
CMD="$2"
EXCERPT="$3"
FOOTER="$4"
OUT="$5"

COLS=100
LINES_IN_EXCERPT=$(wc -l < "$EXCERPT")
ROWS=$(( LINES_IN_EXCERPT + 10 ))
if [ "$ROWS" -gt 46 ]; then ROWS=46; fi
if [ "$ROWS" -lt 20 ]; then ROWS=20; fi

INNER=$(mktemp)
cat > "$INNER" << EOF
#!/bin/bash
export TERM=xterm-256color
export PATH="\$PATH:/root/.cargo/bin:/root/go/bin"
clear
printf '\033[1;36m~/paid-media-agents\033[0m \$ '
CMD='$CMD'
for ((i=0; i<\${#CMD}; i++)); do
  printf '%s' "\${CMD:\$i:1}"
  sleep 0.018
done
printf '\n'
sleep 0.35
for f in '⠋' '⠙' '⠹' '⠸'; do
  printf '\r\033[2K\033[2m%s Running $SLUG...\033[0m' "\$f"
  sleep 0.12
done
printf '\r\033[2K'
glow -w $((COLS - 2)) "$EXCERPT"
printf '\n\033[2;3m$FOOTER\033[0m\n'
sleep 2.6
EOF
chmod +x "$INNER"

CAST=$(mktemp --suffix=.cast)
asciinema rec "$CAST" --command "$INNER" --overwrite -q --cols "$COLS" --rows "$ROWS"
agg --font-size 15 --cols "$COLS" --rows "$ROWS" --theme monokai "$CAST" "$OUT"
rm -f "$INNER" "$CAST"
echo "wrote $OUT"
