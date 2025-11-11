-- Active: 1762759403795@@127.0.0.1@5432@postgres@public
-- Create tables
CREATE TABLE users(
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(15),
    address_line1 VARCHAR(200),
    city VARCHAR(50),
    state VARCHAR(50),
    pincode VARCHAR(10),
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE employment_info(
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    company_name VARCHAR(100),
    designation VARCHAR(100),
    start_date DATE,
    end_date DATE,
    is_current BOOLEAN
);

CREATE TABLE user_bank_info(
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    bank_name VARCHAR(100),
    account_number VARCHAR(20),
    ifsc VARCHAR(20),
    account_type VARCHAR(20)
);