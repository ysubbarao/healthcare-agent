# # from mcp.server.fastapi import MCPServer
# from fastapi import FastAPI

# # If MCPServer is a custom class, define it here or import from the correct location.
# class MCPServer:
#     def __init__(self, app):
#         self.app = app

#     def tool(self):
#         def decorator(func):
#             return func
#         return decorator

# app = FastAPI()
# server = MCPServer(app)

# @server.tool()
# def get_appointment_slots(department: str):
#     slots = {
#         "cardiology": ["2025-08-15 10:00", "2025-08-15 14:00"],
#         "orthopedics": ["2025-08-16 09:00", "2025-08-16 13:00"]
#     }
#     return slots.get(department.lower(), [])

# @server.tool()
# def book_appointment(patient_name: str, department: str, time: str):
#     return {"status": "confirmed", "patient": patient_name, "department": department, "time": time}

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=9000)
# mock_mcp_server.py
from fastapi import FastAPI
from datetime import datetime, timedelta

app = FastAPI()

@app.get("/tools/get_appointment_slots")
def get_slots():
    today = datetime.today()
    slots = [
        (today + timedelta(days=i)).strftime("%Y-%m-%d 10:00")
        for i in range(1, 6)
    ]
    return {"slots": slots}

@app.post("/tools/book_appointment")
def book_appointment(date: str = "2025-08-13", doctor: str = "Dr. Smith"):
    return {"status": "success", "date": date, "doctor": doctor}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000)
