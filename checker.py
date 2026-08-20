import requests


class VulnerabilityChecker:
    def check(self, package):
        url = "https://api.osv.dev/v1/query"
        payload = {
            "version": package.version,
            "package": {
                "ecosystem": package.ecosystem,
                "name": package.name
            }
        }
        
        try:
            response = requests.post(url, json=payload, timeout=10)
            data = response.json()
            return data.get("vulns", [])
        except requests.exceptions.Timeout:
            print(f" Request timed out for {package.name}")
            return []
        except requests.exceptions.ConnectionError:
            print(f" OSV API is unreachable ")
            return []
        except Exception as e:
            print(f" Unexpected error for {package.name}: {e}")
            return []