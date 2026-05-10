import argparse
from tabulate import tabulate
from reports.clickbait import clickbait_report


REPORTS = {
    "clickbait": clickbait_report,
}


def main():
    parser = argparse.ArgumentParser(description="YouTube CLI reports")

    parser.add_argument("--report", required=True)
    parser.add_argument("-f", "--files", nargs="+", required=True)

    args = parser.parse_args()

    report_func = REPORTS.get(args.report)

    if not report_func:
        print(f"Неизвестный отчёт: {args.report}")
        exit(1)

    videos = report_func(args.files)

    table_data = [
        [v["title"], v["ctr"], v["retention_rate"]]
        for v in videos
    ]

    print(
        tabulate(
            table_data,
            headers=["title", "ctr", "retention_rate"],
            tablefmt="github"
        )
    )


if __name__ == "__main__":
    main()
