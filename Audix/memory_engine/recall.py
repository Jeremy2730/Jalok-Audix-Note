from datetime import datetime
from core.paths import MEMORY_PATH, RECALL_CACHE_PATH


class MemoryRecall:
    def __init__(self):
        RECALL_CACHE_PATH.mkdir(parents=True, exist_ok=True)

    def search(self, query, limit=5):
        if not query:
            return []

        query_l = query.lower()
        grouped = {}
        total_hits = 0

        for file in sorted(MEMORY_PATH.glob("*.md"), reverse=True):
            lines = file.read_text(encoding="utf-8").splitlines()
            matches = []

            for i, line in enumerate(lines):
                if query_l in line.lower():
                    matches.append({
                        "line": i + 1,
                        "content": self._highlight(line.strip(), query)
                    })

            if matches:
                grouped[file.name] = matches
                total_hits += len(matches)

            if total_hits >= limit:
                break

        self._save_cache(query, grouped)
        return grouped

    def _highlight(self, text, query):
        return text.replace(query, f"**{query}**")

    def _save_cache(self, query, grouped):
        ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        file = RECALL_CACHE_PATH / f"{ts}_{query}.txt"

        with file.open("w", encoding="utf-8") as f:
            f.write(f"RECALL QUERY: {query}\n\n")
            for day, items in grouped.items():
                f.write(f"== {day} ==\n")
                for r in items:
                    f.write(f"  [L{r['line']}] {r['content']}\n")
                f.write("\n")

    def best(self, query):
        results = self.search(query, limit=10)

        if not results:
            return None

        latest_day = next(iter(results))
        top_hit = results[latest_day][0]

        return {
            "day": latest_day,
            "line": top_hit["line"],
            "content": top_hit["content"]
        }
