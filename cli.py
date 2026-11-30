import argparse


def main():
    parser = argparse.ArgumentParser(
        prog="parcel", description="Segmentation stats and evaluation for NIfTI images"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--lut", help="Label lookup file (id -> name)")
    common.add_argument("--format", choices=["table", "csv", "json"], default="table")

    stats = sub.add_parser("stats", parents=[common], help="Per-region statistics")
    stats.add_argument("image")
    stats.add_argument("labels")
    stats.add_argument("--ref", help="Region to use as zero reference, e.g. csf")
    stats.set_defaults(func="")

    compare = sub.add_parser(
        "compare", parents=[common], help="Compare prediction with ground truth"
    )
    compare.add_argument("predicted")
    compare.add_argument("truth")
    compare.set_defaults(func="")

    view = sub.add_parser("view", help="Show slices with labels overlaid")
    view.add_argument("image")
    view.add_argument("--labels")
    view.set_defaults(func="")

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
