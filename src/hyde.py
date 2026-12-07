"""Offline hypothetical-document generation for HyDE.

In production, call an LLM with HYDE_PROMPT. This local version creates a short
search-oriented hypothetical passage without consulting the document collection.
"""
from .rewriting import expand_abbreviations

TEMPLATES = {
    "work from home": "The work from home policy explains employee eligibility, manager approval, allowed remote days, attendance requirements and security rules.",
    "notice period": "The notice period policy explains the resignation process, required notice duration, manager and HR approval, and handover responsibilities.",
    "leave": "The leave policy describes annual leave entitlement, sick leave, casual leave, approval steps and how employees submit leave requests.",
    "medical": "Employees requesting medical leave should notify their manager, submit a leave request to HR and provide supporting medical documentation when required.",
    "equipment": "The remote work equipment policy explains whether the company provides laptops, monitors, accessories and technical support to employees working remotely.",
    "salary": "The payroll policy states the monthly salary payment date, payslip availability, bank transfer process and whom to contact about payroll issues.",
    "late": "The attendance policy describes reporting time, late arrival rules, manager notification, grace periods and repeated lateness procedures.",
    "probation": "The probation policy explains the initial employment review period, performance evaluation, confirmation decision and possible extension.",
    "maternity": "The maternity leave policy describes eligibility, leave duration, required notice, supporting documents and the HR application process.",
    "expense": "The expense reimbursement policy explains eligible business expenses, receipt requirements, approval workflow and claim submission deadline.",
}

def generate_hypothetical_answer(question: str) -> str:
    q = expand_abbreviations(question).lower()
    for key, answer in TEMPLATES.items():
        if key in q or (key == "leave" and "leave" in q):
            return answer
    return f"The company policy for {q} describes employee eligibility, applicable rules, approval steps, required documentation and the process for contacting Human Resources."

def hyde_prompt(question: str) -> str:
    from .prompts import HYDE_PROMPT
    return HYDE_PROMPT.format(question=question)
