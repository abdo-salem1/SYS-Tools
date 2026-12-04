import argparse, disk

parser = argparse.ArgumentParser(
    prog="system tools", 
    description="A tool that helps you: "
    "View disk usage and free space" \
    ",analyse logs and failed auth" \
    ",create backups" \
    ",create reports"
)


subParser = parser.add_subparsers(
    dest="command", required=True, help="Avilable commands"
)


diskparser = subParser.add_parser(
    "disk", help="view disk usage and free space"
)


diskparser.add_argument(
    "path", 
    help="provide one or more path(s) for the disk(s) you want to view",
    nargs='+',
    type=str,
)


diskparser.add_argument(
    "-t", "--threshold",
    help="default = 80",
    type=float,
    default=80
)

args = parser.parse_args()


if args.command == "disk":
    disk.Handle_disk_command(args)