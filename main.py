from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Tuple

from backend.solver import solve

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SolveRequest(BaseModel):
    size: int
    regions: Dict[str, List[Tuple[int, int]]]


class SolveResponse(BaseModel):
    status: str
    stack: List[dict]
    solution: List[List[int]]


@app.post("/solve")
def solve_puzzle(request: SolveRequest):
    regions = request.regions
    stack: List[dict] = []
    solution: List[Tuple[int, int]] = []

    solved = solve(regions, stack, solution)

    return SolveResponse(
        status="solved" if solved else "unsolvable",
        stack=stack,
        solution=[list(c) for c in solution]
    )


@app.get("/health")
def health():
    return {"status": "ok"}
