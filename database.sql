CREATE TABLE patients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(10),
    contact VARCHAR(50),
    medical_history TEXT
);

CREATE TABLE records (
    id SERIAL PRIMARY KEY,
    patient_id INT REFERENCES patients(id),
    diagnosis VARCHAR(200),
    prescription TEXT,
    lab_results TEXT,
    doctor_name VARCHAR(100)
);
