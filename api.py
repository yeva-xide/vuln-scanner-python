import io
from datetime import date
from fastapi import FastAPI, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from main import scan_packages
from database import SessionLocal
from models import Scan, ScanResult, Package

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/scan")
def scan(txt_file: UploadFile = None, xml_file: UploadFile = None):
    
    decoded_txt = io.StringIO(txt_file.file.read().decode("utf-8-sig")) if txt_file else None

    summaries = scan_packages(
        txt_file=decoded_txt,
        xml_file=xml_file.file if xml_file else None,
    )

    session = SessionLocal()

    try:
        newscan = Scan(date=date.today())
        session.add(newscan)
        session.flush()  # génère newscan.id sans tout valider

        for s in summaries:
            exist = session.query(Package).filter(
                Package.name == s.package.name,
                Package.version == s.package.version,
                Package.ecosystem == s.package.ecosystem
            ).first()

            if exist:
                package = exist
            else:
                package = Package(
                    name=s.package.name,
                    version=s.package.version,
                    ecosystem=s.package.ecosystem
                )
                session.add(package)
                session.flush()  # génère package.id

            result = ScanResult(
                scan_id=newscan.id,
                package_id=package.id,
                vuln_id=s.vuln_id,
                status=s.status,
                summary=s.summary,
            )
            session.add(result)

        session.commit()  # un seul commit, tout ou rien

    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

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