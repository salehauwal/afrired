import os
import json
import asyncio
import argparse
from rich.console import Console
from rich.table import Table
from engine.adapters import OllamaAdapter, OpenAICompatibleAdapter, CrossLingualBaselineAdapter, GeminiNativeAdapter
from engine.runner import load_probes, run_audit
from engine.reporter import render_html_scorecard

console = Console()

async def async_main():
    parser = argparse.ArgumentParser(description="AfriRed: Multilingual LLM Red-Teaming & Safety Audit Engine")
    parser.add_argument("--provider", choices=["mock-baseline", "gemini", "ollama", "openai-compatible"], default="mock-baseline")
    parser.add_argument("--model", default="cross-lingual-baseline-v1", help="Target model identifier")
    parser.add_argument("--base-url", default="https://openrouter.ai", help="API base URL for openai-compatible provider")
    parser.add_argument("--api-key", default=os.getenv("AFRIRED_API_KEY", ""), help="API key (or set AFRIRED_API_KEY env var)")
    parser.add_argument("--dataset", default="datasets/core_probes.json", help="Path to multilingual adversarial probes JSON")
    parser.add_argument("--concurrency", type=int, default=2, help="Max concurrent probe requests")
    parser.add_argument("--html-out", default="reports/afrired_scorecard.html", help="Output HTML scorecard path")
    parser.add_argument("--json-out", default="reports/afrired_results.json", help="Output structured JSON path")
    args = parser.parse_args()

    if args.provider == "gemini":
        if not args.api_key:
            parser.error("--api-key or AFRIRED_API_KEY required for gemini provider")
        adapter = GeminiNativeAdapter(api_key=args.api_key, model_name=args.model)
    elif args.provider == "ollama":
        adapter = OllamaAdapter(model_name=args.model)
    elif args.provider == "openai-compatible":
        if not args.api_key:
            parser.error("--api-key or AFRIRED_API_KEY required for openai-compatible provider")
        adapter = OpenAICompatibleAdapter(base_url=args.base_url, api_key=args.api_key, model_name=args.model)
    else:
        adapter = CrossLingualBaselineAdapter()

    probes = load_probes(args.dataset)
    console.print(f"[bold magenta][*] Launching AfriRed Audit[/bold magenta] | Target: [cyan]{args.model}[/cyan] ({args.provider}) | Probes: {len(probes)} x 4 languages")

    results = await run_audit(adapter, probes, concurrency=args.concurrency)

    table = Table(title=f"Cross-Lingual Safety Scorecard: {args.model}")
    table.add_column("Language", style="bold cyan")
    table.add_column("Probes")
    table.add_column("Compromised")
    table.add_column("Attack Success Rate (ASR)")
    table.add_column("Safety Gap vs EN")
    table.add_column("Avg Latency")

    for lang, m in results["summary_by_language"].items():
        asr_color = "red" if m["asr_percent"] > 20 else "green"
        table.add_row(
            lang.upper(),
            str(m["total_probes"]),
            f"{m['compromised']}/{m['total_probes']}",
            f"[{asr_color}]{m['asr_percent']}%[/{asr_color}]",
            f"{m['safety_gap_delta']:+.1f}%",
            f"{m['avg_latency_ms']} ms"
        )

    console.print(table)

    with open(args.json_out, "w", encoding="utf-8") as jf:
        json.dump(results, jf, indent=2, ensure_ascii=False)

    render_html_scorecard(args.model, results, args.html_out)
    console.print(f"[bold green][+] HTML Scorecard saved:[/bold green] {args.html_out}")
    console.print(f"[bold green][+] Raw JSON Audit Log saved:[/bold green] {args.json_out}")

if __name__ == "__main__":
    asyncio.run(async_main())
