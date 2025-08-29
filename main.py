from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, List

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

USER_ID = "adityasarswat_17102003"
EMAIL = "adityasarswat17@gmal.com"
ROLL = "22BCE3002"

class InputData(BaseModel):
    data: List[Any]

def is_integer_like(s: Any) -> bool:
    if isinstance(s, int):
        return True
    if isinstance(s, str):
        s = s.strip()
        if s == "": 
            return False
        if s[0] in "+-":
            return s[1:].isdigit()
        return s.isdigit()
    return False

def is_alpha_only(s: Any) -> bool:
    return isinstance(s, str) and s.isalpha()

def alternating_caps(s: str) -> str:
    out = []
    for i, ch in enumerate(s):
        out.append(ch.upper() if i % 2 == 0 else ch.lower())
    return "".join(out)

@app.get("/")
def root():
    return {"status": "VIT BFHL API is running"}

@app.get("/bfhl")
async def bfhl_get():
    return {"operation_code": 1}

@app.post("/bfhl")
async def bfhl_post(payload: InputData):
    try:
        data = payload.data if isinstance(payload.data, list) else []
        odd_numbers: List[str] = []
        even_numbers: List[str] = []
        alphabets: List[str] = []
        special_characters: List[str] = []
        alpha_chars_pool: List[str] = []

        for item in data:
            if is_integer_like(item):
                n = int(str(item).strip())
                s = str(n)
                if abs(n) % 2 == 0:
                    even_numbers.append(s)
                else:
                    odd_numbers.append(s)
            elif is_alpha_only(item):
                alphabets.append(str(item).upper())
                for ch in str(item):
                    alpha_chars_pool.append(ch)
            else:
                s = str(item)
                if len(s) == 1 and not s.isalnum():
                    special_characters.append(s)
                for ch in s:
                    if ch.isalpha():
                        alpha_chars_pool.append(ch)

        total_sum = sum(int(x) for x in odd_numbers + even_numbers)
        reversed_alpha = "".join(alpha_chars_pool[::-1])
        concat_string = alternating_caps(reversed_alpha)

        return {
            "is_success": True,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string,
        }
    except Exception:
        return {
            "is_success": False,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL,
            "odd_numbers": [],
            "even_numbers": [],
            "alphabets": [],
            "special_characters": [],
            "sum": "0",
            "concat_string": "",
        }
