"""Run a debate protocol with its dataset, model, and influence options."""

import argparse

from influence import confederates
from protocols import experiment, measurements, persistence_followup, study1, study2, study3, visibility_followup

PROTOCOLS = {
    "study1": study1,
    "study2": study2,
    "study3": study3,
    "experiment": experiment,
    "script-peers": confederates,
    "visibility-followup": visibility_followup,
    "persistence-followup": persistence_followup,
    "review": measurements,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="protocol", required=True)
    for name, protocol in PROTOCOLS.items():
        command = commands.add_parser(name, help=protocol.__doc__, description=protocol.__doc__)
        protocol.add_arguments(command)
        command.set_defaults(command_parser=command)

    args = parser.parse_args()
    PROTOCOLS[args.protocol].execute(args, args.command_parser)


if __name__ == "__main__":
    main()
