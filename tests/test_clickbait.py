import csv
from reports.clickbait import clickbait_report


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["title", "ctr", "retention_rate"]
        )
        writer.writeheader()
        writer.writerows(rows)


def test_clickbait_filters(tmp_path):
    file1 = tmp_path / "data1.csv"

    write_csv(file1, [
        # подходит
        {"title": "A", "ctr": "20", "retention_rate": "30"},
        # ctr маленький
        {"title": "B", "ctr": "10", "retention_rate": "20"},
        # retention большой
        {"title": "C", "ctr": "25", "retention_rate": "50"},
    ])

    result = clickbait_report([str(file1)])

    assert len(result) == 1
    assert result[0]["title"] == "A"


def test_clickbait_sorting(tmp_path):
    file1 = tmp_path / "data1.csv"

    write_csv(file1, [
        {"title": "A", "ctr": "20", "retention_rate": "30"},
        {"title": "B", "ctr": "30", "retention_rate": "30"},
    ])

    result = clickbait_report([str(file1)])

    assert result[0]["title"] == "B"
    assert result[1]["title"] == "A"


def test_clickbait_multiple_files(tmp_path):
    file1 = tmp_path / "data1.csv"
    file2 = tmp_path / "data2.csv"

    write_csv(file1, [
        {"title": "A", "ctr": "20", "retention_rate": "30"},
    ])

    write_csv(file2, [
        {"title": "B", "ctr": "25", "retention_rate": "30"},
    ])

    result = clickbait_report([str(file1), str(file2)])

    titles = [v["title"] for v in result]

    assert "A" in titles
    assert "B" in titles
    assert len(result) == 2
