import argparse, disk, logs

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


logParser = subParser.add_parser(
    "logs",
    help="view failed log attempts"
)


logParser.add_argument(
    "-f", "--file",
    help="provide the path for the logs to view attempts default path:/var/log/auth.log",
    default="/var/log/auth.log",
    type=str
)


logParser.add_argument(
    "-t", "--top",
    help="view top failed auth attempts default: top 3",
    default=3,
    type=int
)


args = parser.parse_args()


if args.command == "disk":
    disk.Handle_disk_command(args)
elif args.command == "logs":
    logs.Handle_logs_command(args)