from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    version = Column(String(255), nullable=False)
    ecosystem = Column(String(255), nullable=False)


class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True)
    date = Column(Date, nullable=False)


class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True)
    scan_id = Column(Integer, ForeignKey("scans.id"), nullable=False)
    package_id = Column(Integer, ForeignKey("packages.id"), nullable=False)
    vuln_id = Column(String(255), nullable=True)
    status = Column(String(50), nullable=False)
    summary = Column(String(1000), nullable=True)

    scan = relationship("Scan")
    package = relationship("Package")