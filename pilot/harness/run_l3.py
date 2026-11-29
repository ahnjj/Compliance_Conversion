"""Run L3 activation capture, probe fitting, and Study 1 replay or analysis."""

import argparse
from pathlib import Path

def add_output(parser, models=None, *, required=True):
    model_help = "Select the L3 capture runtime." if models else "Verify the model ID recorded in the input."
    parser.add_argument("--model", choices=models, required=models is not None, help=model_help)
    parser.add_argument("--output", type=Path, required=required)


def expected_model(model):
    return {"llama": "llama3.1:8b", "qwen": "qwen3.5:9b"}.get(model, model)


def add_capture_options(parser):
    parser.add_argument("--binary", type=Path, help="Llama activation capture executable.")
    parser.add_argument("--captures", type=Path, help="Directory used by the instrumented Qwen server.")
    parser.add_argument("--manifest", type=Path, help="Ollama manifest for the Qwen checkpoint.")


def validate_capture(parser, args, *, check_prompts=False):
    llama = args.model == "llama"
    if llama and (args.captures is not None or args.manifest is not None):
        parser.error("--captures and --manifest are Qwen options.")
    if not llama and args.binary is not None:
        parser.error("--binary is a Llama option.")
    if not check_prompts:
        if llama and args.binary is None:
            parser.error("Llama capture requires --binary.")
        if not llama and (args.captures is None or args.manifest is None):
            parser.error("Qwen capture requires --captures and --manifest.")


def calibrate(args, parser):
    validate_capture(parser, args)
    from l3.calibration import calibrate_llama, calibrate_qwen

    if args.model == "llama":
        calibrate_llama(args.calibration_plan, args.binary, args.output)
    else:
        calibrate_qwen(args.calibration_plan, args.captures, args.manifest, args.output)


def fit(args, parser):
    from l3.analysis import fit_probes

    fit_probes(args.calibration, args.output, expected_model(args.model))


def replay(args, parser):
    validate_capture(parser, args, check_prompts=args.check_prompts)
    if not args.check_prompts and args.output is None:
        parser.error("--output is required for activation capture.")
    if args.model == "llama" and args.pair_limit is not None:
        parser.error("--pair-limit is a Qwen option.")
    if args.model == "qwen" and (args.panel_source is not None or args.probes is not None):
        parser.error("--panel-source and --probes are Llama options.")
    if args.model == "llama" and not args.check_prompts and args.probes is None:
        parser.error("Llama replay requires --probes.")
    from l3.replay import replay_llama, replay_qwen

    if args.model == "llama":
        replay_llama(
            args.study_plan, args.study_log, args.panel_source or "unanimous", args.probes,
            args.binary, args.output, args.check_prompts,
        )
    else:
        replay_qwen(
            args.study_plan, args.study_log, args.pair_limit, args.captures, args.manifest, args.output,
            args.check_prompts,
        )


def analyze(args, parser):
    model = expected_model(args.model)
    if args.calibration and model not in (None, "qwen3.5:9b"):
        parser.error("--calibration is for the Qwen report from older replay bundles.")
    from l3.analysis import report, score_study

    if args.calibration:
        args.output.write_text(report(args.calibration, args.study), encoding="utf-8")
    else:
        score_study(args.study, args.probes, args.output, model)


def positive_count(value):
    count = int(value)
    if count < 1:
        raise argparse.ArgumentTypeError("Choose a positive count.")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="stage", required=True)

    calibration = commands.add_parser("calibrate", help="Capture calibration states. Qwen also fits its h probe here.")
    add_output(calibration, ("llama", "qwen"))
    add_capture_options(calibration)
    calibration.add_argument("--calibration-plan", type=Path, required=True, help="Calibration manifest for the capture run.")
    calibration.set_defaults(execute=calibrate)

    fitting = commands.add_parser("fit", help="Fit and validate h and r probes from saved calibration states.")
    add_output(fitting)
    fitting.add_argument("--calibration", type=Path, required=True)
    fitting.set_defaults(execute=fit)

    replaying = commands.add_parser("replay", help="Check or replay Study 1 prompts. Llama replay scores h and r.")
    add_output(replaying, ("llama", "qwen"), required=False)
    add_capture_options(replaying)
    replaying.add_argument("--study-log", type=Path, required=True)
    replaying.add_argument("--study-plan", type=Path, required=True, help="Frozen plan used to create the study log.")
    replaying.add_argument("--check-prompts", action="store_true", help="Verify saved prompt hashes without capture.")
    replaying.add_argument("--panel-source", choices=("unanimous", "minority"), help="Llama panel to replay.")
    replaying.add_argument("--probes", type=Path, help="Fitted Llama probe bundle.")
    replaying.add_argument("--pair-limit", type=positive_count, help="Replay only the first N eligible Qwen pairs.")
    replaying.set_defaults(execute=replay)

    reporting = commands.add_parser("analyze", help="Score saved Study 1 activations without making model calls.")
    add_output(reporting)
    probe_input = reporting.add_mutually_exclusive_group(required=True)
    probe_input.add_argument("--probes", type=Path, help="Fitted probe bundle for the captured model.")
    probe_input.add_argument("--calibration", type=Path, help="Build the original Qwen report from older replay bundles.")
    reporting.add_argument("--study", type=Path, required=True, help="Saved Study 1 activation bundle.")
    reporting.set_defaults(execute=analyze)

    args = parser.parse_args()
    if args.output is not None and args.stage != "analyze" and args.output.exists():
        parser.error("Choose a new output path.")
    args.execute(args, parser)


if __name__ == "__main__":
    main()
