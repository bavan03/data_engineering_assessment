from sqlalchemy import Column, Integer, String, Boolean, Date, DateTime, ForeignKey
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100))
    last_name = Column(String(100))
    email = Column(String(100), unique=True, index=True)
    phone = Column(String(15))
    address_line1 = Column(String(200))
    city = Column(String(50))
    state = Column(String(50))
    pincode = Column(String(10))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class EmploymentInfo(Base):
    __tablename__ = "employment_info"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    company_name = Column(String(100))
    designation = Column(String(100))
    start_date = Column(Date)
    end_date = Column(Date)
    is_current = Column(Boolean)

class UserBankInfo(Base):
    __tablename__ = "user_bank_info"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    bank_name = Column(String(100))
    account_number = Column(String(20))
    ifsc = Column(String(20))
    account_type = Column(String(20))