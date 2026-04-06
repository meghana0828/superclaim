import os

os.environ["GROQ_API_KEY"] = os.environ.get("GROQ_API_KEY", "your-key-here")

from langchain_groq import ChatGroq
from models import PageClassification, IDDetails, DischargeDetails, BillDetails


llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)


def classify_page(page_text: str, page_num: int) -> PageClassification:
    prompt = f"Look at this page and tell me what type of document it is: {page_text}"
    structured_llm = llm.with_structured_output(PageClassification)
    result = structured_llm.invoke(prompt)
    result.page_number = page_num
    return result


def extract_id_info(pages_text: str) -> IDDetails:
    prompt = f"Find the patient's name, birthday, and ID numbers here: {pages_text}"
    structured_llm = llm.with_structured_output(IDDetails)
    return structured_llm.invoke(prompt)


def extract_discharge_info(pages_text: str) -> DischargeDetails:
    prompt = f"Find the diagnosis, dates, and doctor's name here: {pages_text}"
    structured_llm = llm.with_structured_output(DischargeDetails)
    return structured_llm.invoke(prompt)


def extract_bill_info(pages_text: str) -> BillDetails:
    prompt = f"Find every billed item, its cost, and the total amount here: {pages_text}"
    structured_llm = llm.with_structured_output(BillDetails)
    return structured_llm.invoke(prompt)