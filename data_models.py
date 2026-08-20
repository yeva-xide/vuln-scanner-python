class Package:
    def __init__(self, name, version, ecosystem):
        self.name = name
        self.version = version
        self.ecosystem = ecosystem

    
class PackageSummary:
    def __init__(self, package, status, vuln_id, summary):
        self.package = package
        self.status = status
        self.vuln_id = vuln_id
        self.summary = summary