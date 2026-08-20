import xml.etree.ElementTree as ET
from data_models import Package

class TxtPackageReader:
    def read(self, file):
        packages = []
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "==" in line:
                name, version = line.split("==", 1)
                packages.append(Package(name.strip(), version.strip(), "PyPI"))
        return packages


class XMLPackageReader:
    def read(self, file):
        packages = []
        tree = ET.parse(file)
        root = tree.getroot()
        refs = root.findall(".//PackageReference")
        if not refs:
            namespace = {"msbuild": "http://schemas.microsoft.com/developer/msbuild/2003"}
            refs = root.findall(".//msbuild:PackageReference", namespace)
        for pkg_ref in refs:
            name = pkg_ref.get("Include")
            version = pkg_ref.get("Version")
            if name and version:
                packages.append(Package(name, version, "NuGet"))
        return packages