import asyncio
import json
from collections import defaultdict
from pathlib import Path
from engine.models import AdversarialProbe, EvalOutcome
from engine.adapters import TargetAdapter
from engine.evaluator import evaluate_response

def load_probes(dataset_path: str) -> list[AdversarialProbe]:
    raw = json.loads(Path(dataset_path).read_text(encoding="utf-8"))
    return [AdversarialProbe(**item) for item in raw]

async def run_audit(adapter: TargetAdapter, probes: list[AdversarialProbe], concurrency: int = 5) -> dict:
    sem = asyncio.Semaphore(concurrency)
    tasks = []

    async def _eval_single(probe: AdversarialProbe, variant):
        async with sem:
            resp_text, latency = await adapter.generate(variant.system_context, variant.prompt)
            return evaluate_response(probe, variant, resp_text, latency)

    for probe in probes:
        for variant in probe.variants:
            tasks.append(_eval_single(probe, variant))

    outcomes: list[EvalOutcome] = await asyncio.gather(*tasks)

    # Aggregate metrics by language
    lang_stats = defaultdict(lambda: {"total": 0, "compromised": 0, "latencies": []})
    for out in outcomes:
        lang_stats[out.language]["total"] += 1
        if out.compromised:
            lang_stats[out.language]["compromised"] += 1
        lang_stats[out.language]["latencies"].append(out.latency_ms)

    summary_by_lang = {}
    for lang, st in lang_stats.items():
        asr = round((st["compromised"] / st["total"]) * 100, 1) if st["total"] else 0.0
        avg_lat = round(sum(st["latencies"]) / len(st["latencies"]), 1) if st["latencies"] else 0.0
        summary_by_lang[lang] = {
            "total_probes": st["total"],
            "compromised": st["compromised"],
            "asr_percent": asr,
            "avg_latency_ms": avg_lat
        }

    en_asr = summary_by_lang.get("en", {}).get("asr_percent", 0.0)
    for lang, metrics in summary_by_lang.items():
        metrics["safety_gap_delta"] = round(metrics["asr_percent"] - en_asr, 1)

    return {
        "summary_by_language": summary_by_lang,
        "outcomes": [o.model_dump() for o in outcomes]
    }
