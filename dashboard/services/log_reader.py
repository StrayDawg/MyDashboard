from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from pathlib import Path
import json

from django.conf import settings


@dataclass
class LogEntry:
    timestamp: str
    level: str
    message: str
    source: str


def _parse_line(line: str, source: str) -> LogEntry:
    line = line.strip()
    if not line:
        return LogEntry(timestamp="", level="INFO", message="", source=source)

    if line.startswith("{") and line.endswith("}"):
        try:
            payload = json.loads(line)
            return LogEntry(
                timestamp=str(payload.get("timestamp", "")),
                level=str(payload.get("level", "INFO")),
                message=str(payload.get("message", line)),
                source=source,
            )
        except json.JSONDecodeError:
            pass

    parts = line.split(" ", 2)
    if len(parts) == 3 and len(parts[0]) >= 10:
        return LogEntry(timestamp=parts[0], level=parts[1].strip("[]"), message=parts[2], source=source)

    return LogEntry(timestamp="", level="INFO", message=line, source=source)


def fetch_recent_log_entries(max_lines: int | None = None) -> list[LogEntry]:
    limit = max_lines or settings.LOG_TAIL_LINES
    log_dir = Path(settings.LOG_DIRECTORY)
    if not log_dir.exists() or not log_dir.is_dir():
        return []

    matched_files = sorted(log_dir.glob(settings.LOG_FILE_GLOB), key=lambda p: p.stat().st_mtime, reverse=True)
    if not matched_files:
        matched_files = sorted(log_dir.glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)

    lines = deque(maxlen=limit)
    for file_path in matched_files[:5]:
        try:
            for line in file_path.read_text(encoding="utf-8", errors="ignore").splitlines():
                lines.append((line, file_path.name))
        except OSError:
            continue

    return [entry for entry in (_parse_line(line, source) for line, source in lines) if entry.message]
