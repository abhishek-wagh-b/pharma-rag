from sqlalchemy import Column, String, Text, Date, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
import uuid
from sqlalchemy.dialects.postgresql import UUID

Base = declarative_base()

class QueryLog(Base):
    __tablename__ = "query_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    query = Column(Text)
    retrieved_docs = Column(Text)
    response = Column(Text)
    created_at = Column(TIMESTAMP)