from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI
import requests, os
from dotenv import load_dotenv

load_dotenv()

def get_slots(department):
    r = requests.get("http://localhost:9000/tools/get_appointment_slots", params={"department": department})
    return r.json()

def book(patient, dept, time):
    r = requests.get("http://localhost:9000/tools/book_appointment",
                     params={"patient_name": patient, "department": dept, "time": time})
    return r.json()

tools = [
    Tool(name="GetAppointmentSlots", func=get_slots, description="Fetch available slots"),
    Tool(name="BookAppointment", func=book, description="Book an appointment")
]

llm = OpenAI(temperature=0, openai_api_key=os.getenv("OPENAI_API_KEY"))
agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)
