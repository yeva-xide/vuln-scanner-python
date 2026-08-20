import csv
import os

class ReportConsole:
    def report(self, summaries):
        for s in summaries:
            if s.status == "OK":
                print(f"{s.package.name}=={s.package.version}: OK")
            else:
                print(f"{s.package.name}=={s.package.version}: VULNERABLE")
                print(f"  - {s.vuln_id}: {s.summary}")


class ReportCSV:
    def report(self, summaries):

        filename = "report.csv"
        counter = 1
        while os.path.exists(filename):
            filename = f"report({counter}).csv"
            counter += 1

        with open(filename, "w", newline="", encoding="utf-8") as f:
            fieldnames = ["ecosystem", "package", "version", "status", "vuln_id", "summary"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for s in summaries:
                writer.writerow({
                    "ecosystem": s.package.ecosystem,
                    "package": s.package.name,
                    "version": s.package.version,
                    "status": s.status,
                    "vuln_id": s.vuln_id,
                    "summary": s.summary
                })
        print(f"\n Report saved to {filename}")