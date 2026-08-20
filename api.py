import io
from fastapi import FastAPI, UploadFile
from main import scan_packages

app = FastAPI()


@app.post("/scan")
def scan(txt_file: UploadFile = None, xml_file: UploadFile = None):     #parameters that i can change (limit , path,headers,default )
    decoded_txt = io.StringIO(txt_file.file.read().decode("utf-8-sig")) if txt_file else None

    summaries = scan_packages(
        txt_file=decoded_txt,
        xml_file=xml_file.file if xml_file else None,
    )

    return [
        {
            "package": s.package.name,
            "version": s.package.version,
            "ecosystem": s.package.ecosystem,
            "status": s.status,
            "vuln_id": s.vuln_id,
            "summary": s.summary,
        }
        for s in summaries
    ]