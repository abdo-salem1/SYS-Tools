import re

ip_pattern = r"\b(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b"

def calculate_total_attempts(failedLogs):
    total = 0
    for log in failedLogs:
        total += log["attempts"]
    return total

def get_top_attackers(failedLogs, top):
    # sort the list based on number of failed attempts for each ip
    sortedLogs = sorted(failedLogs, key=lambda dict: dict["attempts"], reverse=True)
    topAttackers = []
    if len(sortedLogs) < top:
        top = len(sortedLogs)
        print(f"top value was changed to {len(sortedLogs)} there were not that many attackers")

    for i in range(top):
        topAttackers.append(
            {
                "ip": sortedLogs[i]["ip"],
                "attempts": sortedLogs[i]["attempts"]
            }
        )
    return topAttackers

def view_logs(failedLogs, args):

    total = calculate_total_attempts(failedLogs)
    message = (
        f"Total Failed attempts : {total}\n"
        f"Unique IPs            : {len(failedLogs)}\n"
        f"Top {args.top} attackers:\n"
    )

    topAttackers = get_top_attackers(failedLogs, args.top)
    for i, attacker in enumerate(topAttackers):
        message += f"{i + 1}. {attacker["ip"]} -> {attacker["attempts"]} attempts\n"

    print(message)


def create_report(failedLogs, logconfig):
    reportList =[]
    top = logconfig["top"]

    total = calculate_total_attempts(failedLogs)
    topAttackers = get_top_attackers(failedLogs, top)
    logReport ={
        "failed_attempts": total,
        "unique_ips": len(failedLogs),
        "top": topAttackers
    }
    return logReport


def Handle_logs_command(args, caller, logconfig):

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
    if caller == "__main__":
        view_logs(failedLogs, args)
    elif caller == "report":
        return create_report(failedLogs, logconfig)
    return

