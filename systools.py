import argparse, disk, logs, backup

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
    type=str,
    required=True
)


logParser.add_argument(
    "-t", "--top",
    help="view top failed auth attempts default: top 3",
    default=3,
    type=int
)


backupParser = subParser.add_parser(
    "backup",
    description="Create backup for your folder if you have more than 3 backups it will automatically delete the oldest one (can be configured)",
)

backupParser.add_argument(
    "-s", "--src",
    help="the directory you want to create a backup of",
    required=True,
    type=str
)

backupParser.add_argument(
    "-d", "--dest",
    help="the destination in where you want to store the backup default is /var/backups",
    default="/var/backups",
    type=str
)

backupParser.add_argument(
    "-k", "--keep",
    help="specify how many old backups you want to keep to delete the older ones default is 3",
    default= 3,
    type=int
)
args = parser.parse_args()


if args.command == "disk":
    disk.Handle_disk_command(args)
elif args.command == "logs":
    logs.Handle_logs_command(args)
elif args.command == "backup":
    backup.Handle_backup_command(args)