from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import models
from database import get_db

app = FastAPI(title="User Management API")

# Pydantic schemas (request/response models)
from pydantic import BaseModel
from datetime import date, datetime
from typing import List, Optional

class EmploymentBase(BaseModel):
    company_name: str
    designation: str
    start_date: date
    end_date: Optional[date] = None 
    is_current: bool

class BankBase(BaseModel):
    bank_name: str
    account_number: str
    ifsc: str
    account_type: str

class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    address_line1: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None

class UserCreate(UserBase):
    employment_info: Optional[List[EmploymentBase]] = []
    bank_info: Optional[List[BankBase]] = []

class UserResponse(UserBase):
    id: int
    created_at: datetime
    employment_info: List[EmploymentBase] = []
    bank_info: List[BankBase] = []
    
    class Config:
        orm_mode = True

# CRUD Operations

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    db_user = models.User(**user.dict(exclude={'employment_info', 'bank_info'}))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Create employment info
    for employment in user.employment_info:
        emp = models.EmploymentInfo(user_id=db_user.id, **employment.dict())
        db.add(emp)
    
    # Create bank info
    for bank in user.bank_info:
        bank_info = models.UserBankInfo(user_id=db_user.id, **bank.dict())
        db.add(bank_info)
    
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users", response_model=List[UserResponse])
def get_users(
    company: Optional[str] = None,
    bank: Optional[str] = None,
    pincode: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.User)
    
    # Apply filters
    if company:
        query = query.join(models.EmploymentInfo).filter(
            models.EmploymentInfo.company_name.ilike(f"%{company}%")
        )
    if bank:
        query = query.join(models.UserBankInfo).filter(
            models.UserBankInfo.bank_name.ilike(f"%{bank}%")
        )
    if pincode:
        query = query.filter(models.User.pincode == pincode)
    
    return query.all()

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Update user fields
    for key, value in user.dict(exclude={'employment_info', 'bank_info'}).items():
        setattr(db_user, key, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}

@app.post("/users/{user_id}/employment")
def add_employment(user_id: int, employment: EmploymentBase, db: Session = Depends(get_db)):
    # Check if user exists
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    emp = models.EmploymentInfo(user_id=user_id, **employment.dict())
    db.add(emp)
    db.commit()
    return {"message": "Employment added successfully"}

@app.post("/users/{user_id}/bank")
def add_bank(user_id: int, bank: BankBase, db: Session = Depends(get_db)):
    # Check if user exists
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    bank_info = models.UserBankInfo(user_id=user_id, **bank.dict())
    db.add(bank_info)
    db.commit()
    return {"message": "Bank info added successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)