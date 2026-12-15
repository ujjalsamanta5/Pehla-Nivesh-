from pydantic import BaseModel

class Facts(BaseModel):
    monthly_surplus: float = 0
    has_fd: bool = False
    has_gold: bool = False
    goal: str | None = None
    horizon_years: int = 5
    worry_level: int = 3        # 1 (calm) .. 5 (very worried)

class Plan(BaseModel):
    monthly_amount: float
    fund_category: str
    horizon_years: int
    fd_rate: float = 0.07
