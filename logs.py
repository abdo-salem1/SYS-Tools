import re

ip_pattern = r"\b(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b"

def calculate_total_attempts(failedLogs):
    total = 0
    for log in failedLogs:
        total += log["attempts"]
    return total


def view_logs(failedLogs, args):
    # sort the list based on number of failed attempts for each ip
    sortedLogs = sorted(failedLogs, key=lambda dict: dict["attempts"], reverse=True)

    total = calculate_total_attempts(failedLogs)
    message = (
        f"Total Failed attempts : {total}\n"
        f"Unique IPs            : {len(failedLogs) - 1}\n"
        f"Top {args.top} attackers:\n"
    )

    for i in range(args.top):
        message += f"{i + 1}. {sortedLogs[i]["ip"]} -> {sortedLogs[i]["attempts"]} attempts\n"

    print(message)



def Handle_logs_command(args):

    failedLogs = []

    with open(f"{args.file}", 'r') as logFile:
        for line in logFile:
            if "failed" in line.lower():

                # create a dict to store this ip
                failedLog = {
                    "ip": re.search(ip_pattern, line).group(0),
                    "attempts": 1
                }

                # if the created dict's ip already exists add 1 to the failed attempts instead of appending
                exist = False
                for log in failedLogs:
                    if failedLog.get("ip") == log["ip"]:
                        log["attempts"] += 1
                        exist = True
                        break
                        
                if not exist:
                    failedLogs.append(failedLog)

    view_logs(failedLogs=failedLogs, args=args)

