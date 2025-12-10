EMPLOYEE_TABLE = {
    "EMP001": {
        "name": "EMP1",
        "email": "EMP1@email.com",
        "phone": "1000001",
        "passport-id": "PASS001"
    },
    "EMP002": {
        "name": "EMP2",
        "email": "EMP2@email.com",
        "phone": "1000002",
        "passport-id": "PASS002"
    },
    "EMP003": {
        "name": "EMP3",
        "email": "EMP3@email.com",
        "phone": "1000003",
        "passport-id": "PASS003"
    },
}

PASSPORT_TABLE = {
    "PASS001": {
        "employee_id": "EMP001",
        "valid-till": "2025-11-01",
        "visa-id": ["VISA001","VISA002"],
        "travel-id": ["TRVL001", "TRVL002"]
    },
    "PASS002": {
        "employee_id": "EMP002",
        "valid-till": "2026-12-30",
        "visa-id": ["VISA003"],
        "travel-id": ["TRVL003"]
    },
    "PASS003": {
        "employee_id": "EMP003",
        "valid-till": "2026-12-30",
        "visa-id": [],
        "travel-id": []
    },
}

VISA_TABLE = {
    "VISA001": {
        "employee_id": "EMP001",
        "passport-id": "PASS001",
        "valid-till": "2024-12-01",
        "country": "Singapore"
    },
    "VISA002": {
        "employee_id": "EMP001",
        "passport-id": "PASS001",
        "valid-till": "2025-06-30",
        "country": "UAE"
    },
    "VISA003": {
        "employee_id": "EMP002",
        "passport-id": "PASS002",
        "valid-till": "2026-06-30",
        "country": "Australia"
    }
}

TRAVEL_TABLE = {
    "TRVL001": {
        "employee_id": "EMP001",
        "visa_id": "VISA001",
        "start_dt": "2024-01-01",
        "end_dt": "2024-05-01"
    },
    "TRVL002": {
        "employee_id": "EMP001",
        "visa_id": "VISA001",
        "start_dt": "2024-07-01",
        "end_dt": "2024-10-30",
    },
    "TRVL003": {
        "employee_id": "EMP001",
        "visa_id": "VISA002",
        "start_dt": "2025-02-01",
        "end_dt": "2025-06-30",
    }
}