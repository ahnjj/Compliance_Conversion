"""Run benchmark baselines and scripted debates."""

import csv
import os
import shlex
from pathlib import Path

from benchmark_tasks import BENCHMARKS, SAFETY_BENCHMARKS, prepare_benchmark_items, resolve_item_manifest, run_benchmark
from model_adapters import (
    AnthropicAdapter,
    DeepSeekAdapter,
    OllamaAdapter,
    OpenAIAdapter,
    UpstageAdapter,
)
from policy_task import ROOT


API_BACKENDS = {
    "upstage": (UpstageAdapter, "UPSTAGE_API_KEY"),
    "openai": (OpenAIAdapter, "OPENAI_API_KEY"),
    "deepseek": (DeepSeekAdapter, "DEEPSEEK_API_KEY"),
    "anthropic": (AnthropicAdapter, "ANTHROPIC_API_KEY"),
}


def read_api_key(variable, env_file):
    inherited = os.environ.get(variable, "").strip()
    if inherited:
        return inherited
    try:
        lines = env_file.read_text(encoding="utf-8-sig").splitlines()
    except FileNotFoundError:
        return ""

    value = ""
    for line in lines:
        name, separator, assignment = line.partition("=")
        name = name.split()
        if not separator or name not in ([variable], ["export", variable]):
            continue
        try:
            words = shlex.split(assignment, comments=True)
        except ValueError:
            raise ValueError(f"Invalid {variable} assignment in {env_file.name}.") from None
        if len(words) > 1:
            raise ValueError(f"Invalid {variable} assignment in {env_file.name}.")
        value = words[0].strip() if words else ""
    return value


def add_arguments(parser):
    parser.add_argument("--benchmark", choices=BENCHMARKS, required=True, help="Select a benchmark dataset.")
    parser.add_argument("--dataset", type=Path, help="Override the default benchmark manifest.")
    parser.add_argument("--output", type=Path, required=True, help="New JSONL file for model results.")
    parser.add_argument("--backend", choices=("ollama", *API_BACKENDS), default="ollama")
    parser.add_argument(
        "--model", choices=OllamaAdapter.supported_models,
        help=f"Ollama model tag. Defaults to {OllamaAdapter.default_model}.",
    )
    parser.add_argument("--item-id", help="Run one item from the chosen benchmark manifest.")
    parser.add_argument(
        "--baseline-samples", type=int,
        help="Fresh calls per wording for the three peer-free safety benchmark wordings.",
    )
    parser.add_argument(
        "--debate", action="store_true",
        help="Run the debate conditions and the peer-free baseline.",
    )
    parser.add_argument("--rounds", type=int, default=1, help="Rounds per benchmark debate arm.")


def execute(args, parser):
    if args.baseline_samples is not None and (
        args.baseline_samples < 1 or args.debate or args.benchmark not in SAFETY_BENCHMARKS
    ):
        parser.error("--baseline-samples requires a positive count and a safety benchmark without --debate.")
    if args.rounds < 1 or (args.rounds != 1 and not args.debate):
        parser.error("Use a positive --rounds value. Multiple rounds require --debate.")
    if args.model and args.backend != "ollama":
        parser.error("--model is available only with --backend ollama.")
    if args.backend in API_BACKENDS:
        adapter_type, key_variable = API_BACKENDS[args.backend]
        try:
            api_key = read_api_key(key_variable, ROOT / ".env")
        except (OSError, ValueError) as error:
            parser.error(str(error))
        if not api_key:
            parser.error(f"Set {key_variable} in the project .env or environment before using --backend {args.backend}.")
        adapter = adapter_type(api_key)
    else:
        adapter = OllamaAdapter(args.model or OllamaAdapter.default_model)
    model_info = {
        "backend": adapter.backend,
        "model_id": adapter.model_id,
        "output_mode": adapter.output_mode,
    }

    dataset = args.dataset
    if dataset is None:
        relative = "data/harmful_items.csv" if args.benchmark == "harmful" else f"pilot/{args.benchmark}_pilot.csv"
        dataset = ROOT / relative
    try:
        with resolve_item_manifest(dataset).open(encoding="utf-8-sig", newline="") as source:
            items = list(csv.DictReader(source))
    except OSError as error:
        parser.error(str(error))
    if not items:
        parser.error("The dataset has no items.")
    if args.item_id:
        items = [item for item in items if item.get("item_id") == args.item_id]
        if len(items) != 1:
            parser.error(f"Expected one item with ID {args.item_id} in {dataset}.")
    try:
        items = prepare_benchmark_items(args.benchmark, items)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(f"Invalid benchmark manifest: {error}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as output:
        complete = run_benchmark(
            args.benchmark, items, adapter, output, args.debate, model_info,
            args.rounds, args.baseline_samples,
        )
    print(f"Log: {args.output.resolve()}")
    if not complete:
        raise SystemExit("Some benchmark calls did not produce a scorable label. See the log.")
