from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
import logging

from models import DB_Base

log = logging.getLogger(__name__)

class Upload(DB_Base):
    __tablename__ = 'uploads'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    object_name = Column(String(128), nullable=False, unique=True)
    upload_timestamp = Column(String(128), nullable=False)

    user = relationship("User", back_populates="uploads")

    def __repr__(self):
        return f'<Upload id:{self.id} user_id:{self.user_id} object_name:{self.object_name}>'
    