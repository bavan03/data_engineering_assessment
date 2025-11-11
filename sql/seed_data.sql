INSERT INTO users(id, first_name, last_name, email, phone, address_line1, city, state, pincode, created_at)
 VALUES(4,'Alice','Johnson','ohn@gmail.com' ,'234567890', '123 Maple St', 'Springfield', 'IL', '62701', now),
(5,'Bob','Smith', 'smith@gmail.com', '0987654321', '456 Oak St', 'Springfield', 'IL', '62702', now);

INSERT INTO employment_info(id, user_id, company_name, designation, start_date, end_date, is_current)
 VALUES(4, 4, 'Initech', 'Software Engineer', '2020-03-01','02-05-2023', false),
(5, 5, 'tcs','Analyst', '2019-07-15', '2022-12-31', false);

INSERT INTO user_bank_info(id, user_id, bank_name, account_number, ifsc, account_type)
 VALUES(4, 4, 'Chase', '1234567890', 'CHASUS33', 'Checking'),
(5, 5, 'Wells Fargo', '0987654321', 'WFBIUS6S', 'Savings');