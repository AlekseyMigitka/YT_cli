import csv


def clickbait_report(files: list[str]) -> list[dict]:
    result = []

    for file_name in files:
        try:
            with open(file_name, newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    ctr = float(row["ctr"])
                    retention = float(row["retention_rate"])

                    if ctr > 15 and retention < 40:
                        result.append({
                            "title": row["title"],
                            "ctr": ctr,
                            "retention_rate": retention
                        })

        except FileNotFoundError:
            print(f"Файл {file_name} не найден!")

    result.sort(key=lambda x: x["ctr"], reverse=True)

    return result
