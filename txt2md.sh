#!/bin/bash
set -euo pipefail

# Logs
LOG_DIR="$HOME/txt2md_logs"
mkdir -p "$LOG_DIR"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
SCRIPT_LOG="$LOG_DIR/txt2md_script_$TIMESTAMP.log"
PYTHON_LOG="$LOG_DIR/txt2md_python_$TIMESTAMP.log"

log_status() {
    echo -e "[$(date +%H:%M:%S)] $1" | tee -a "$SCRIPT_LOG"
}

log_status "txt2md v1.0 starting... Logs: $SCRIPT_LOG, $PYTHON_LOG"

# Micromamba
eval "$(micromamba shell hook --shell bash)"
micromamba activate txt2md || {
    log_status "⚠️  Micromamba txt2md not found, using base"
    micromamba activate base
}

# Here is the change w the absPath:
log_status "Running txt2md.py..."
python3 "$HOME/Documentos/GitHub/Docs-SrAnderson-mio/learn-quarto/dev/Programs/Utils/4extensionsOfFiles/4txts/txt2md.py" "$1" "$2" > "$PYTHON_LOG" 2>&1

log_status "✅ txt2md ready. Logs: $SCRIPT_LOG, $PYTHON_LOG"