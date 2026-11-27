"""Report the completed turn using only the transcript supplied by Codex."""

import json
import mmap
import sys
from pathlib import Path


def read_turn(path, turn_id):
    """Scan from the end, usually reading only the current turn."""
    with path.open("rb") as transcript:
        if not transcript.seek(0, 2):
            return {}, {}
        with mmap.mmap(transcript.fileno(), 0, access=mmap.ACCESS_READ) as data:
            end = data.rfind(b"\n")
            totals, reply = {}, {}
            while end > 0:
                start = data.rfind(b"\n", 0, end) + 1
                row = json.loads(data[start:end])
                end = start - 1
                if row["type"] != "event_msg":
                    continue
                event = row["payload"]
                kind = event["type"]
                if kind == "task_started":
                    if event.get("turn_id") == turn_id:
                        return totals, reply
                    totals, reply = {}, {}
                elif kind == "token_count" and not totals:
                    totals = (event.get("info") or {}).get("total_token_usage") or {}
                elif kind == "item_completed" and not reply:
                    item = event["item"]
                    if item["type"] == "AgentMessage" and item.get("phase") == "final_answer":
                        reply = event
    return {}, {}


def format_stats(totals, reply):
    tokens = reply.get("content_token_count")
    start = reply.get("started_at_ms")
    end = reply.get("completed_at_ms")
    speed = "—"
    if tokens is not None and start is not None and end is not None and end > start:
        speed = f"{tokens * 1000 / (end - start):.1f} tok/s"

    total = totals.get("total_tokens")
    count = f"{total:,} token" if total is not None else "—"
    inputs = totals.get("input_tokens")
    cached = totals.get("cached_input_tokens")
    hit_rate = f"{cached / inputs:.1%}" if inputs and cached is not None else "—"
    return f"本轮输出 {speed} · 会话累计 {count} · 会话缓存命中 {hit_rate}"


def main():
    event = json.load(sys.stdin)
    path = event.get("transcript_path")
    turn = event.get("turn_id")
    if not path or not turn or not Path(path).is_file():
        return
    totals, reply = read_turn(Path(path), turn)
    print(json.dumps({"systemMessage": format_stats(totals, reply)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
