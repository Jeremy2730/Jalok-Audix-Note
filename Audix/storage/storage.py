from datetime import datetime
from core.paths import MEMORY_PATH


class Storage:
    def __init__(self):
        MEMORY_PATH.mkdir(parents=True, exist_ok=True)

    def _today_file(self):
        today = datetime.now().strftime("%Y-%m-%d")
        return MEMORY_PATH / f"{today}.md"

    def _ensure_file(self, file_path):
        if not file_path.exists():
            file_path.write_text(
                f"# Memory log — {file_path.stem}\n\n"
                "## Log\n\n"
                "## Retain\n\n",
                encoding="utf-8"
            )

    def log(self, text, source="system"):
        file_path = self._today_file()
        self._ensure_file(file_path)

        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"- [{timestamp}] ({source}) {text}\n"

        content = file_path.read_text(encoding="utf-8")

        log_block, retain_block = content.split("## Retain", 1)
        log_block += entry

        file_path.write_text(
            log_block + "\n## Retain" + retain_block,
            encoding="utf-8"
        )
