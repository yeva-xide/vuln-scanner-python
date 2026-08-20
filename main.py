from data_models import Package, PackageSummary
from readers import TxtPackageReader, XMLPackageReader
from checker import VulnerabilityChecker


def scan_packages(txt_file=None, xml_file=None):
    txt_reader = TxtPackageReader()
    xml_reader = XMLPackageReader()
    checker = VulnerabilityChecker()
    summaries = []

    txt_packages = txt_reader.read(txt_file) if txt_file else []
    xml_packages = xml_reader.read(xml_file) if xml_file else []

    for package in txt_packages + xml_packages:
        vulns = checker.check(package)
        if not vulns:
            summaries.append(PackageSummary(package, "OK", "", ""))
        else:
            for vuln in vulns:
                vuln_id = vuln.get("id", "")
                summary = vuln.get("summary", "")
                summaries.append(PackageSummary(package, "VULNERABLE", vuln_id, summary))

    return summaries